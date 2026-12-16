// Interface sounds for ogbon.com, made live in the browser by cuelume (Web Audio, no audio files,
// nothing sent anywhere; MIT, vendored in /assets/vendor). On each press the control is tagged with
// the cue its role calls for, just before cuelume's own listeners read it. data-no-sound keeps a
// control silent. The footer switch turns sounds off and saves the choice as ogbon-sound.
import { bind, play, setEnabled, setVolume, unlock } from "/assets/vendor/cuelume-0.2.10/index.js";

const KEY = "ogbon-sound";
const CUES = ["tap", "select", "toggle", "open", "close", "navigate"];
const AUTO = "data-cue-auto";

// First match wins: [selector, cue, emphasis]. A cue of null means silent.
const RULES = [
  ["[data-no-sound], input:not([type=checkbox]):not([type=radio]), textarea, select, [contenteditable]", null],
  ['[role="switch"], input[type="checkbox"], input[type="radio"]', "toggle"],
  ['[role="tab"], [role="option"], .theme-switch button, [aria-pressed]', "select"],
  ['[aria-label="Close"], [aria-label^="Close "], details[open] > summary, [aria-expanded="true"]', "close", "subtle"],
  ['summary, [aria-expanded="false"], [aria-haspopup]', "open", "subtle"],
  ['.btn, button, [role="button"]', "tap"],
  ["a[href]", "tap", "subtle"],
];
const TARGET = RULES.map(([s]) => s).join(", ");

const isOn = () => { try { return localStorage.getItem(KEY) !== "off"; } catch (e) { return true; } };

function tag(el) {
  for (const c of CUES) if (el.hasAttribute(`data-cuelume-${c}`)) {
    if (!el.hasAttribute(AUTO)) return; // set by hand in the markup: leave it
    el.removeAttribute(`data-cuelume-${c}`);
  }
  el.removeAttribute("data-cuelume-emphasis");
  if (el.disabled || el.getAttribute("aria-disabled") === "true") return;
  const rule = RULES.find(([s]) => el.matches(s));
  if (!rule || !rule[1]) return;
  el.setAttribute(`data-cuelume-${rule[1]}`, "");
  if (rule[2]) el.setAttribute("data-cuelume-emphasis", rule[2]);
  el.setAttribute(AUTO, "");
}

const onPress = (e) => {
  const el = e.target instanceof Element ? e.target.closest(TARGET) : null;
  if (el) tag(el);
};

setVolume(0.6);
setEnabled(isOn());
// Window capture runs before cuelume's listeners on the document, so the tag is in place when it looks.
["pointerdown", "keydown", "click"].forEach((type) => window.addEventListener(type, onPress, { capture: true }));
bind();

const switches = document.querySelectorAll("[data-sound-switch]");
const show = (on) => switches.forEach((b) => b.setAttribute("aria-checked", String(on)));
show(isOn());
switches.forEach((b) => b.addEventListener("click", () => {
  const on = !isOn();
  try { localStorage.setItem(KEY, on ? "on" : "off"); } catch (e) { /* private mode: this page only */ }
  setEnabled(on);
  show(on);
  if (on) unlock().then(() => play("toggle"));
}));
