#!/usr/bin/env bash
# Checks a running site: every page and asset, the redirects, cache and security headers, and that
# nothing outside the site is served. Run from the repo root.
#
#   bash tests/smoke.sh                                   the container (CI, or on the VM)
#   REMOTE=1 bash tests/smoke.sh https://ogbon.com        through Cloudflare (skips the checks
#                                                         that need the origin: www Host, gzip, Server)
#   SMOKE_CURL_ARGS="--doh-url https://1.1.1.1/dns-query"   extra curl args, e.g. to skip stale local DNS
set -uo pipefail
cd "$(dirname "$0")/.."
BASE=${1:-http://127.0.0.1:8092}
REMOTE=${REMOTE:-0}
SMOKE_CURL_ARGS=${SMOKE_CURL_ARGS:-}
fail=0

# expect PATH STATUS [HEADER-REGEX ...] (extra curl args in CURL_ARGS)
expect() {
  local path=$1 status=$2 h got
  shift 2
  h=$(curl -s -o /dev/null -D - $SMOKE_CURL_ARGS "${CURL_ARGS[@]}" "$BASE$path" | tr -d '\r')
  got=$(head -1 <<<"$h" | awk '{print $2}')
  if [ "$got" != "$status" ]; then
    echo "FAIL $path: status ${got:-none}, want $status"; fail=1; return
  fi
  for pat; do
    grep -qiE "$pat" <<<"$h" || { echo "FAIL $path: no header matching /$pat/"; fail=1; return; }
  done
  echo "ok   $path $status"
}
CURL_ARGS=()
PAGE=('^content-type: text/html' '^cache-control: no-cache$')
WEEK='^cache-control: public, max-age=604800$'
SECURITY=('^strict-transport-security: max-age=31536000' '^x-content-type-options: nosniff$'
          '^referrer-policy: strict-origin-when-cross-origin$' '^x-frame-options: SAMEORIGIN$')

for p in / /index.html /vulnerability-discovery /agent-protection /ogbon-os /pricing /privacy /terms /blog /blog/forgotten-subdomains /blog/public-storage-buckets /blog/how-to-block-artex /compare /compare/foil /compare/crowdstrike /incident /about; do
  expect "$p" 200 "${PAGE[@]}" "${SECURITY[@]}"
done
for p in /styles.css?v=1 /script.js?v=1 /sound.js?v=1 /favicon.ico /favicon.svg /apple-touch-icon.png; do
  expect "$p" 200 "$WEEK"
done
while read -r f; do expect "/$f" 200 "$WEEK"; done < <(find assets -type f ! -name '.*' | sort)
# The link-preview videos (og:video) must go out as video/mp4 or iMessage won't play them.
expect /assets/og/index.mp4 200 '^content-type: video/mp4' "$WEEK"
# Through Cloudflare robots.txt gets the zone's Browser Cache TTL (4 h) instead of no-cache.
if [ "$REMOTE" = 0 ]; then
  expect /robots.txt 200 '^content-type: text/plain' '^cache-control: no-cache$'
else
  expect /robots.txt 200 '^content-type: text/plain'
fi
expect /llms.txt 200 '^content-type: text/plain'
expect /llms-full.txt 200 '^content-type: text/plain'
expect /3627f39df03973e833f8d6dbe655a696.txt 200
expect /assets/blog/how-to-block-artex-og.jpg 200 '^content-type: image/jpeg'
expect /sitemap.xml 200 '^content-type: (text|application)/xml' '^cache-control: no-cache$'
expect /site.webmanifest 200 '^content-type: application/manifest\+json' '^cache-control: no-cache$'

# Developer docs (tools/docs.sh): pages, the Markdown copies, the sitemap, and the hashed assets.
for p in /docs /docs/ /docs/quickstart /docs/guides/signup /docs/sdks/node /docs/api-reference/get-a-verdict; do
  expect "$p" 200 "${PAGE[@]}" "${SECURITY[@]}"
done
grep -q 'rel="canonical" href="https://ogbon.com/docs/quickstart"' <(curl -s $SMOKE_CURL_ARGS "$BASE/docs/quickstart") \
  || { echo "FAIL /docs/quickstart: canonical is not https://ogbon.com/docs/quickstart"; fail=1; }
expect /docs/quickstart.md 200 '^content-type: text/markdown' '^cache-control: no-cache$'
expect /docs/sitemap.xml 200 '^content-type: (text|application)/xml' '^cache-control: no-cache$'
expect /docs/llms.txt 200 '^content-type: text/plain'
expect /docs/_mintlify/search-index.json 200 '^content-type: application/json' '^cache-control: no-cache$'
asset=$(find docs/_mintlify/assets -name '*.js' | head -1)
expect "/$asset" 200 '^content-type: application/javascript' '^cache-control: public, max-age=31536000, immutable$'
expect /docs/nope 404 '^content-type: text/html'

for p in vulnerability-discovery agent-protection ogbon-os pricing blog blog/forgotten-subdomains compare compare/foil incident about privacy terms; do
  expect "/$p.html" 301 "^location: (https://[^/]+)?/$p\$"
done
# The free report and its results page moved into sign up on the dashboard.
for p in /report /report.html /report-results /report-results.html; do
  expect "$p" 302 '^location: https://my.ogbon.com/signup$'
done
for p in /team.html /team /careers.html /research.html /research /cover /cover-terms.html /cbn /cctv \
         /newsroom /newsroom/cctv-for-cyberattacks /blog/six-basics-for-cover; do
  expect "$p" 301 '^location: (https://[^/]+)?/$'
done
# The live demo page was removed; its links go to agent protection.
for p in /demo /demo.html; do
  expect "$p" 301 '^location: (https://[^/]+)?/agent-protection$'
done
for p in /pentesting /pentesting.html /attack-surface /active-offense /how-it-works /ogbon-1; do
  expect "$p" 301 '^location: (https://[^/]+)?/vulnerability-discovery$'
done
expect /nope 404 '^content-type: text/html' '^cache-control: no-cache$'
grep -q 'Page not found' <(curl -s $SMOKE_CURL_ARGS "$BASE/nope") || { echo "FAIL /nope: not the 404 page"; fail=1; }
for p in /README.md /deploy.sh /.htaccess /.vercelignore /Dockerfile /nginx.conf /index.launch.html \
         /archive/ /tools/serve.mjs /social/square.png /deploy/compose.yml /tests/smoke.sh /50x.html; do
  expect "$p" 404
done

if [ "$REMOTE" = 0 ]; then
  CURL_ARGS=(-H 'Host: www.ogbon.com')
  expect '/about.html?x=1' 301 '^location: https://ogbon\.com/about\.html\?x=1$'
  CURL_ARGS=(-H 'Accept-Encoding: gzip')
  expect /styles.css 200 '^content-encoding: gzip$'
  CURL_ARGS=()
  expect / 200 '^server: nginx$'
fi

[ $fail = 0 ] && echo "all checks passed" || echo "SOME CHECKS FAILED"
exit $fail
