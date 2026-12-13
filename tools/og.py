"""Renders one link-preview image per page into assets/og/<page>.png (1200x630), using each page's own <h1>,
and the same card as a looping video, assets/og/<page>.mp4, with the dot matrix moving (tools/og-video.mjs; the
pages list it as og:video, which iMessage plays inline). The video takes about 20 seconds a page, four at a time.
The design (tools/social/social.html?a=page-og) keeps everything in the centre, so a square crop still reads.
Run after tools/pages.py:  python3 tools/og.py   (then bump OG_V in tools/pages.py so caches refresh).
python3 tools/og.py --no-video renders only the still images."""
import concurrent.futures, pathlib, re, subprocess, sys, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SKIP = {"report-results.html"}  # personal, not indexed; it uses the home image
# The illustration under the headline: the shield by default, the web app / API / cloud scan where it fits better.
ART = {"vulnerability-discovery.html": "checks", "report.html": "checks"}
VIDEO = "--no-video" not in sys.argv
out = ROOT / "assets" / "og"
out.mkdir(parents=True, exist_ok=True)
videos = []

ONLY = [a for a in sys.argv[1:] if not a.startswith("--")]  # e.g. compare/foil.html: render just these pages
for page in sorted([*ROOT.glob("*.html"), *ROOT.glob("blog/*.html"), *ROOT.glob("compare/*.html")]):
    if page.name in SKIP or (ONLY and str(page.relative_to(ROOT)) not in ONLY):
        continue
    m = re.search(r"<h1[^>]*>(.*?)</h1>", page.read_text(), re.S)
    h1 = re.sub(r"\s+", " ", m.group(1)).strip() if m else "Safety infrastructure in the agentic era"
    url = (ROOT / "tools/social/social.html").as_uri() + "?a=page-og&h=" + urllib.parse.quote(h1) + (f"&art={ART[page.name]}" if page.name in ART else "")
    rel = page.relative_to(ROOT).with_suffix(".png")
    target = out / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(3):  # headless Chrome is occasionally killed; try again
        r = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--allow-file-access-from-files", "--hide-scrollbars", "--force-device-scale-factor=1",
                            "--window-size=1200,630", "--virtual-time-budget=8000", f"--screenshot={target}", url],
                           stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
        if r.returncode == 0:
            break
    else:
        raise SystemExit(f"could not render {target}")
    print(target.relative_to(ROOT))
    videos.append((url, target.with_suffix(".mp4")))


def video(job):
    url, target = job
    for attempt in range(3):
        target.unlink(missing_ok=True)
        r = subprocess.run(["node", "--no-warnings", "--experimental-websocket", str(ROOT / "tools/og-video.mjs"), url, str(target)],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if r.returncode == 0 and target.exists():
            return target
    raise SystemExit(f"could not render {target}")


if VIDEO:
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        for t in pool.map(video, videos):
            print(t.relative_to(ROOT))
