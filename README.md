# ogbon.com

The website for Ogbon (Ogbon Inc; Ogbon Technology Solutions in Africa): safety infrastructure in the agentic era. Ogbon gives companies continuous intelligence to protect their business from swarm attacks and the malicious AI agents and devices abusing it, with two products: vulnerability discovery (a swarm of AI agents tests apps, APIs and cloud every day, our security team proves each finding and ogbon-1 writes the fix) and agent protection (detects and blocks malicious AI agents, bots and tampered devices at signup, login, payment and the API).

Copy rules: plain words, no em dashes, no lone word on a last line, security-industry terms (vulnerabilities, remediation, attack surface), and never publish prices. Amounts are set in US dollars with `money()` in `tools/pages.py`; `script.js` shows them in the visitor's currency: GBP in the UK, NGN in Nigeria, USD elsewhere (GBP converted with `RATES`; naira amounts are set separately with `money(..., ngn=...)`, since Nigerian plans keep their own limits).

- `tools/pages.py` · writes every HTML page (home, vulnerability discovery, agent protection, free security report, incident, about, blog and its posts, privacy, terms, 404) from one place, so the head, nav and footer stay the same: `python3 tools/pages.py`. Legal text is in `tools/legal.py`; blog posts are in `tools/posts.py`. Edit these, not the HTML.
- `styles.css` · all styling; `script.js` · small interactions
- `assets/` · logo, icons, glyphs, share image (`og.png`) and partner logos (`partners/`)
- `favicon.ico` / `favicon.svg` / `apple-touch-icon.png`, `site.webmanifest`, `robots.txt`, `sitemap.xml`
- `tools/pixels.mjs` · regenerates the logo, icons and glyphs from pixel bitmaps: `node tools/pixels.mjs`
- `tools/pixel.py` · draws every icon (`assets/icons.svg`) and illustration (`tools/partials/art/`) on a pixel grid, in the same style as the wordmark, plus the two header icons and the art in `tools/social/social.html`: `python3 tools/pixel.py && python3 tools/pages.py`. Edit the drawings there, not the generated SVGs.
- `tools/og.py` · renders one link-preview image per page into `assets/og/` from each page's `<h1>`, with everything centred so square crops (Slack, iMessage) still read: `python3 tools/pages.py && python3 tools/og.py`, then bump `OG_V`. `tools/og.sh` renders the wider `assets/og.png` kept for old links.
- `tools/serve.mjs` · local preview: `node tools/serve.mjs 4196`
- `tools/social/` · source and renderer for the `social/` images (profile pictures, banners, posts)

Update `lastmod` in `sitemap.xml` when content changes.

## Deploy

Push to `main` and it goes live. Work on `dev` (the default branch), then fast-forward or PR `dev` → `main`.

- CI (`.github/workflows/ci.yml`) builds the nginx image (`Dockerfile`, `nginx.conf`), runs it and checks every page, asset, redirect and header (`tests/smoke.sh`), then pushes `ghcr.io/ogbonhq/ogbon-website:<branch>` and `:sha-<short>` (public package).
- The GCP VM `ogbon-web` (europe-west8-c, e2-small) pulls `:main` at boot and every 5 minutes (`deploy/ogbon-web-update.sh`, systemd timer `ogbon-web-update.timer`) and swaps nginx without dropping requests. So a push to `main` is live about 5-8 minutes later. To deploy at once: `gcloud compute ssh ogbon-web --zone europe-west8-c --command "sudo systemctl start ogbon-web-update"`.
- No open ports: Cloudflare (DNS, TLS, cache) reaches nginx on `127.0.0.1:8092` through the cloudflared tunnel `ogbon-web` (ogbon.com, www.ogbon.com). Everything on the VM is in `deploy/` (`compose.yml`, the updater, `install.sh` for a new VM).
- Only the site files are in the image; `tools/`, `social/`, this README and the deploy scripts are not served (the `Dockerfile` lists what is).
- To check a deploy: `REMOTE=1 bash tests/smoke.sh https://ogbon.com` (Git Bash).

Caching (`nginx.conf`, same rules the old `.htaccess` had): pages (`.html .xml .txt .webmanifest`) revalidate on every visit; everything else, including `styles.css` and `script.js`, is cached in browsers for 7 days, so `index.html` links them as `styles.css?v=…` and `script.js?v=…`. Bump that version whenever either file changes, or returning visitors see old styles on the new page. www redirects to the bare domain. Removed pages redirect: the old security product pages (`/pentesting`, `/attack-surface`, `/active-offense`, `/how-it-works`, `/ogbon-1`) to `/vulnerability-discovery`; insurance, CBN, CCTV, newsroom, team, careers, compare and research to home. `/pricing` is live again (Free, Pro and Enterprise).

Rollback: to an older version, revert the commit on `main` (CI redeploys), or pin an image on the VM: `echo OGBON_WEB_IMAGE=ghcr.io/ogbonhq/ogbon-website:sha-<short> | sudo tee /etc/ogbon-web/update.env` then `sudo systemctl start ogbon-web-update` (delete the file to follow `main` again). To the old host, in Cloudflare DNS for ogbon.com set `ogbon.com` back to an A record `199.188.201.77` (proxied) and `www` to a CNAME to `ogbon.com` (proxied); the Namecheap hosting plan is kept for mail.

Emergency fallback only: `./deploy.sh` still uploads the site to the old Namecheap hosting over FTPS (login from `~/.netrc`; `./deploy.sh upload index.html` uploads only the files you name, `./deploy.sh list` shows the remote folder). It is not live unless DNS is rolled back as above. `.htaccess` is for that host only.
