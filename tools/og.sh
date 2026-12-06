#!/bin/sh
# Renders the ogbon.com share image (assets/og.png, 1200x630) from the social image source,
# tools/social/social.html?a=site-og, with headless Chrome. Bump OG_V in tools/pages.py after.
set -e
cd "$(dirname "$0")/.."
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
"$CHROME" --headless=new --disable-gpu --allow-file-access-from-files --hide-scrollbars --force-device-scale-factor=1 \
  --window-size=1200,630 --virtual-time-budget=8000 \
  --screenshot="$PWD/assets/og.png" "file://$PWD/tools/social/social.html?a=site-og"
