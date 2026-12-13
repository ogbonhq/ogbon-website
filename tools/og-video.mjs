// Renders the animated link preview: the page's share card (tools/social/social.html?a=page-og) with the dot
// matrix streaks moving down, as a seamless 6 second loop in H.264 MP4 (what iMessage plays inline from og:video).
// Rendered at 2x (2400x1260) so the 2px dots line up with the video's colour blocks and keep their blue.
//   node --experimental-websocket tools/og-video.mjs "<social.html URL>" assets/og/index.mp4
// tools/og.py runs this for every page after it renders the still image.
import { spawn, execFileSync } from "node:child_process";
import { mkdtempSync, writeFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const [url, out] = process.argv.slice(2);
if (!url || !out) { console.error("usage: og-video.mjs <url> <out.mp4>"); process.exit(1); }
const CHROME = process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const W = 1200, H = 630, FPS = 30, SECONDS = 6, FRAMES = FPS * SECONDS;

const profile = mkdtempSync(join(tmpdir(), "og-video-chrome-"));
const frames = mkdtempSync(join(tmpdir(), "og-video-frames-"));
const chrome = spawn(CHROME, ["--headless=new", "--disable-gpu", "--allow-file-access-from-files", "--hide-scrollbars",
  "--remote-debugging-port=0", `--user-data-dir=${profile}`, `--window-size=${W},${H}`, url], { stdio: ["ignore", "ignore", "pipe"] });

// Chrome's helper processes keep writing to the profile for a moment after it exits; a leftover temp profile is harmless.
const done = (code) => {
  rmSync(frames, { recursive: true, force: true });
  chrome.once("exit", () => setTimeout(() => {
    try { rmSync(profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 }); } catch {}
    process.exit(code);
  }, 500));
  chrome.kill();
};
setTimeout(() => { console.error("timed out"); done(1); }, 120000);

// Chrome prints "DevTools listening on ws://127.0.0.1:<port>/..." once it is up; the page target is listed on that port.
const port = await new Promise((resolve) => {
  let buf = "";
  chrome.stderr.on("data", (d) => { buf += d; const m = buf.match(/ws:\/\/127\.0\.0\.1:(\d+)\//); if (m) resolve(m[1]); });
});
let target;
for (let i = 0; i < 50 && !target; i++) {
  const list = await fetch(`http://127.0.0.1:${port}/json`).then((r) => r.json()).catch(() => []);
  target = list.find((t) => t.type === "page");
  if (!target) await new Promise((r) => setTimeout(r, 100));
}
const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise((r) => ws.addEventListener("open", r, { once: true }));
let id = 0;
const waiting = new Map();
ws.addEventListener("message", (e) => { const m = JSON.parse(e.data); if (waiting.has(m.id)) { waiting.get(m.id)(m); waiting.delete(m.id); } });
const send = (method, params = {}) => new Promise((resolve, reject) => {
  const n = ++id;
  waiting.set(n, (m) => (m.error ? reject(new Error(`${method}: ${m.error.message}`)) : resolve(m.result)));
  ws.send(JSON.stringify({ id: n, method, params }));
});
const evaluate = async (expression) => (await send("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true })).result.value;

await send("Emulation.setDeviceMetricsOverride", { width: W, height: H, deviceScaleFactor: 2, mobile: false });
// Wait for the page script and every font (Duplicate Sans from disk, DM Sans and DM Mono from Google Fonts).
for (let i = 0; i < 100; i++) {
  if (await evaluate(`typeof ogFrame === "function" && document.readyState === "complete"`)) break;
  await new Promise((r) => setTimeout(r, 100));
}
await evaluate(`document.fonts.ready.then(() => new Promise((r) => setTimeout(r, 300))).then(() => true)`);

for (let f = 0; f < FRAMES; f++) {
  await evaluate(`ogFrame(${f / FRAMES}); new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)))`);
  const { data } = await send("Page.captureScreenshot", { format: "png", clip: { x: 0, y: 0, width: W, height: H, scale: 1 } });
  writeFileSync(join(frames, `f${String(f).padStart(4, "0")}.png`), Buffer.from(data, "base64"));
}

// H.264 in yuv420p with the index at the front (faststart), no audio track: plays inline in iMessage and Safari.
execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-framerate", String(FPS), "-i", join(frames, "f%04d.png"),
  "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", "26", "-pix_fmt", "yuv420p",
  "-movflags", "+faststart", "-an", out]);
console.log(out);
done(0);
