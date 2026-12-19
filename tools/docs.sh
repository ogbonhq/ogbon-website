#!/bin/sh
# Rebuilds docs/, the developer docs served at ogbon.com/docs, from the Mintlify source in the
# ogbonhq/docs repo. The export is a static site, so nginx serves it like the rest of ogbon.com.
#
#   tools/docs.sh                       export from ../ogbon-sdks/docs (or DOCS_SRC) into docs/
#   DOCS_SRC=~/code/docs tools/docs.sh  export from another checkout
#
# Then commit docs/ and push main. Change the docs in ogbonhq/docs first, never in docs/ here.
set -eu
cd "$(dirname "$0")/.."

SRC=${DOCS_SRC:-$HOME/ogbon-sdks/docs}
MINT_VERSION=4.3.166
[ -f "$SRC/docs.json" ] || { echo "No docs.json in $SRC. Set DOCS_SRC to a checkout of ogbonhq/docs." >&2; exit 1; }

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

(cd "$SRC" && npx --yes "mint@$MINT_VERSION" export --base-path /docs --output "$TMP/docs.zip")
mkdir "$TMP/out"
unzip -q "$TMP/docs.zip" -d "$TMP/out"
# The export ships a local server and its readme. ogbon.com serves the files with nginx instead.
rm -f "$TMP/out/serve.js" "$TMP/out/Start Docs.command" "$TMP/out/Start Docs.bat" "$TMP/out/README.md" "$TMP/out/.gitignore"

# The export has no domain: point canonical and og:url at ogbon.com, write the sitemap the pages link
# to, and the Markdown copy of each page that AI agents and the Copy page button ask for.
python3 - "$TMP/out" "$SRC" <<'PY'
import datetime, os, pathlib, re, sys
ICON_V = "20261215"  # change when the favicons change
out, src = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
site = "https://ogbon.com"
pages = []
for html in sorted(out.rglob("index.html")):
    text = html.read_text()
    text = text.replace("https://local./docs", f"{site}/docs")
    # Version the favicon URLs: Cloudflare caches them for 7 days, so a new icon needs a new URL.
    text = re.sub(r'href="(/docs/favicons/[^"?]+)"', rf'href="\1?v={ICON_V}"', text)
    html.write_text(text)
    rel = html.parent.relative_to(out).as_posix()
    if rel == "index":  # the same page as /docs
        continue
    pages.append("" if rel == "." else rel)
llms = out / "llms.txt"
llms.write_text(llms.read_text().replace("](/docs/", f"]({site}/docs/"))
today = datetime.date.today().isoformat()
urls = "".join(f"  <url>\n    <loc>{site}/docs{'/' + p if p else ''}</loc>\n    <lastmod>{today}</lastmod>\n  </url>\n" for p in pages)
(out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
for mdx in src.rglob("*.mdx"):
    rel = mdx.relative_to(src)
    if rel.parts[0] in ("node_modules", "snippets") or rel.parts[0].startswith("."):
        continue
    target = out / rel.with_suffix(".md")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(mdx.read_text())
print(f"{len(pages)} pages in the sitemap")
PY

rm -rf docs
mv "$TMP/out" docs
echo "docs/: $(find docs -type f | wc -l | tr -d ' ') files, $(du -sh docs | cut -f1)"
echo "From $(cd "$SRC" && git log -1 --format='ogbonhq/docs %h %s' 2>/dev/null || echo "$SRC")"
