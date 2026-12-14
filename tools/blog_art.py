"""Renders each blog post's gradient picture from its colors and seed in tools/posts.py, with headless Chrome
(tools/blog-art.html), into assets/blog/<slug>.webp (square, for the lists) and assets/blog/<slug>-wide.webp
(for the top of the post) and assets/blog/<slug>-og.jpg (the share card). Run after adding a post:  python3 tools/blog_art.py [slug ...]"""
import concurrent.futures, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import posts  # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
# -og is the share card (og:image) for the post: same picture at 1200x630, as JPEG since not every app reads WebP.
SIZES = {"": (800, 800), "-wide": (1600, 800), "-og": (1200, 630)}
out = ROOT / "assets" / "blog"
out.mkdir(parents=True, exist_ok=True)
only = set(sys.argv[1:])


def render(job):
    x, suffix, (w, h) = job
    url = (ROOT / "tools/blog-art.html").as_uri() + f"?w={w}&h={h}&s={x['seed']}&c={','.join(x['colors'])}"
    with tempfile.TemporaryDirectory() as tmp:
        png = pathlib.Path(tmp) / "a.png"
        for _ in range(3):  # headless Chrome is occasionally killed; try again
            r = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--allow-file-access-from-files", "--hide-scrollbars",
                                "--force-device-scale-factor=1", f"--window-size={w},{h}", "--virtual-time-budget=4000",
                                f"--screenshot={png}", url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if r.returncode == 0 and png.exists():
                break
        else:
            raise SystemExit(f"could not render {x['slug']}{suffix}")
        if suffix == "-og":
            target = out / f"{x['slug']}{suffix}.jpg"
            subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "86", str(png), "--out", str(target)],
                           check=True, stdout=subprocess.DEVNULL)
        else:
            target = out / f"{x['slug']}{suffix}.webp"
            subprocess.run(["cwebp", "-quiet", "-q", "82", str(png), "-o", str(target)], check=True)
    return target.relative_to(ROOT)


jobs = [(x, s, size) for x in posts.BLOG if not only or x["slug"] in only for s, size in SIZES.items()]
with concurrent.futures.ThreadPoolExecutor(4) as pool:
    for done in pool.map(render, jobs):
        print(done)
