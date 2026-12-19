"""Writes the site's HTML pages from one place, so the head, nav and footer stay the same on
every page. Run from the repo root: python3 tools/pages.py
Placeholders the team still has to fill in are written as [like this] and shown highlighted."""
import urllib.parse
import html
import json
import sys
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import legal  # noqa: E402
import pixel  # noqa: E402
CSS_V = "20261219-1"
JS_V = "20261216-1"
OG_V = "21"
SITE = "https://ogbon.com"
PROTECT_CDN = "https://cdn.ogbon.com/protect.js"
# Live Ogbon Agent Protection public key (ogb_pub_live_...) from https://my.ogbon.com/agent/keys.
PROTECT_PUBLIC_KEY = "ogb_pub_live_Z56YekcFoG9CxE3c"
TAGLINE = "Safety infrastructure in the agentic era."

LOGO = (ROOT / "tools/partials/logo.svg").read_text().strip()
SOCIAL = (ROOT / "tools/partials/social.html").read_text().strip()


def art(name, size=""):
    """A line illustration for a card, from tools/partials/art."""
    cls = "card-art" + (f" card-art-{size}" if size else "")
    return f'<div class="{cls}">' + (ROOT / f"tools/partials/art/{name}.svg").read_text().strip() + "</div>"


def tbd(text):
    """Highlights every [placeholder] in a string of HTML."""
    return re.sub(r"\[([^\]]+)\]", r'<mark class="tbd">[\1]</mark>', text)


def icon(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="/assets/icons.svg?v={CSS_V}#{name}"/></svg>'


def region(africa, other):
    """Text that differs by visitor region: Africa sees the first, everyone else the second.
    The <html data-region> attribute (set from the visitor's country, see script.js) picks one with CSS."""
    return f'<span class="r-africa">{africa}</span><span class="r-global">{other}</span>'


def short_usd(v):
    for div, suf in ((1e9, "bn"), (1e6, "m"), (1e3, "k")):
        if v >= div:
            return f"${v / div:g}{suf}"
    return f"${v:g}"


def money(usd, full=False, ngn=None):
    """An amount set in US dollars, shown in US dollars to every visitor. script.js can still show pounds or
    naira (ngn is the separate naira amount) if pickCurrency is switched back."""
    text = f"${usd:,.0f}" if full else short_usd(usd)
    fmt = ' data-fmt="full"' if full else ""
    naira = f' data-ngn="{ngn:g}"' if ngn else ""
    return f'<span class="money" data-usd="{usd:g}"{naira}{fmt}>{text}</span>'


# Links are absolute so the 404 page works at any depth.
NAV = [("menu", "Products"), ("/pricing", "Pricing"), ("/docs", "Docs")]
# The Products menu in the top bar, a full-width panel in columns like Stripe's: each link's name with one line under it.
# The last column sits on a grey ground. Small screens list only the columns marked for the menu panel.
PRODUCTS = [
    ("/vulnerability-discovery", "Vulnerability discovery", "Find and prove the vulnerabilities in your apps, APIs and cloud"),
    ("/agent-protection", "Agent protection", "Block AI agents and bots at signup, login and payment"),
    ("/ogbon-os", "Ogbon OS", "Stop phishing, malware and leaked keys on team laptops"),
]
MENU_COLUMNS = [
    ("Products", True, PRODUCTS),
    ("Stop an attack", False, [
        ("/blog/stop-fake-signups", "Fake signups", "Throwaway emails, device farms and bulk accounts"),
        ("/blog/stop-credential-stuffing", "Credential stuffing", "Logins with passwords from other leaks"),
        ("/blog/how-to-block-malicious-ai-agents", "Malicious AI agents", "Agents that abuse your product at scale"),
        ("/blog/stop-otp-and-promo-code-guessing", "Code guessing", "One-time passwords, promo and gift codes"),
        ("/blog/forgotten-subdomains", "Forgotten subdomains", "Old sites attackers find before you do"),
    ]),
    ("Company", True, [
        ("/about", "About", "Who we are and why we built Ogbon"),
        ("/blog", "Blog", "Guides to the attacks we see most"),
        ("/compare", "Compare", "Ogbon next to other security companies"),
    ]),
]
MENU_SIDE = [
    ("/docs", "Developer docs", "SDKs, API reference and guides", ""),
    ("/incident", "Under attack?", "24/7 emergency help from our responders", "dd-alert"),
]
FOOTER = [
    ("Products", [("/vulnerability-discovery", "Vulnerability discovery"), ("/agent-protection", "Agent protection"), ("/ogbon-os", "Ogbon OS"),
                  ("/pricing", "Pricing"), ("/docs", "Developer docs"), ("https://my.ogbon.com/signup", "Free security report"), ("/incident", "Under attack?")]),
    ("Company", [("/about", "About"), ("/blog", "Blog"), ("mailto:secure@ogbon.com", "Contact")]),
    ("Legal", [("/privacy", "Privacy"), ("/terms", "Terms"), ("#cookies", "Cookie settings")]),
]
import compare as CMP
import posts as P  # noqa: E402
import faqs as FAQS  # noqa: E402
FOOTER.insert(2, ("Compare", [(f"/compare/{c['slug']}", f"Ogbon vs {c.get('short', c['name'])}") for c in CMP.COMPANIES] + [("/compare", "All comparisons")]))
LEGAL_SERVICES = (
    "Ogbon's testing and detection help you find weaknesses and block abuse, but no security service can find every "
    "weakness or stop every attack. Findings and verdicts reflect what we could see at the time of each check, and are "
    "not a guarantee. We only run active tests on systems whose owner has verified them with us."
)
def nav(current):
    here = "/" + current.removesuffix(".html")

    def cur(href):
        return ' aria-current="page"' if href == here else ""

    def item(href, name, desc, cls=""):
        c = f' class="{cls}"' if cls else ""
        return f'                <a href="{href}"{c}{cur(href)}><b>{name}</b><span>{desc}</span></a>'

    def products(label):
        cols = "\n".join(
            f'''              <div class="dd-group"{"" if mobile else ' data-desktop-only'}>
                <p class="dd-head">{head}</p>
{chr(10).join(item(*i) for i in items)}
              </div>''' for head, mobile, items in MENU_COLUMNS)
        side = "\n".join(item(*i) for i in MENU_SIDE)
        active = " is-current" if here in {p[0] for p in PRODUCTS} else ""
        return f"""          <div class="nav-dd nav-dd-mega{active}">
            <button class="nav-dd-btn" type="button" aria-expanded="false" aria-controls="nav-products">{label}{pixel.NAV_ICONS["chevron"]}</button>
            <div class="nav-dd-menu" id="nav-products">
            <div class="dd-mega">
            <div class="dd-cols">
{cols}
            </div>
            <div class="dd-side" data-desktop-only>
              <p class="dd-head">Get started</p>
              <a class="dd-feature" href="https://my.ogbon.com/signup" target="_blank" rel="noopener"><b>Free security report</b><span>See what attackers can find on your domain, with no card needed.</span><em>Get your report {icon("arrow")}</em></a>
{side}
            </div>
            </div>
            </div>
          </div>"""

    links = "\n".join(products(label) if href == "menu" else f'          <a href="{href}"{cur(href)}>{label}</a>' for href, label in NAV)
    inc = ' aria-current="page"' if current == "incident.html" else ""
    return f"""  <header class="nav" id="nav">
    <div class="nav-inner">
      <a class="nav-logo" href="/" aria-label="Ogbon home">{LOGO}</a>
      <nav class="nav-links" aria-label="Primary">
{links}
          <a class="nav-incident" href="/incident"{inc}>{pixel.NAV_ICONS["alert"]}Under attack?</a>
      </nav>
      <div class="nav-actions">
        <a class="nav-login" href="https://my.ogbon.com/login" target="_blank" rel="noopener" data-key="l" aria-keyshortcuts="L">Login<kbd aria-hidden="true">L</kbd></a>
        <a class="nav-signup" href="https://my.ogbon.com/signup" target="_blank" rel="noopener" data-key="s" aria-keyshortcuts="S">Sign up<kbd aria-hidden="true">S</kbd></a>
        <button class="nav-menu" type="button" aria-expanded="false" aria-controls="nav-panel" aria-label="Menu"><span></span><span></span></button>
      </div>
    </div>
  </header>"""


# System, Light and Dark; script.js wires the buttons and saves the choice as ogbon-theme.
THEME_SWITCH = """<div class="theme-switch" role="group" aria-label="Theme">
          <button type="button" data-theme-set="system" aria-label="Use system theme" title="System"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><rect x="1.5" y="2.5" width="13" height="9" rx="1.5"/><path d="M5.5 14h5M8 11.5V14"/></svg></button>
          <button type="button" data-theme-set="light" aria-label="Use light theme" title="Light"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><circle cx="8" cy="8" r="3"/><path d="M8 1v1.6M8 13.4V15M1 8h1.6M13.4 8H15M3.05 3.05l1.13 1.13M11.82 11.82l1.13 1.13M3.05 12.95l1.13-1.13M11.82 4.18l1.13-1.13"/></svg></button>
          <button type="button" data-theme-set="dark" aria-label="Use dark theme" title="Dark"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M13.5 9.6A5.6 5.6 0 0 1 6.4 2.5a5.6 5.6 0 1 0 7.1 7.1z"/></svg></button>
        </div>"""


# Interface sounds on or off; sound.js wires it and saves the choice as ogbon-sound.
SOUND_SWITCH = """<button type="button" class="sound-switch" role="switch" aria-checked="true" aria-label="Interface sounds" title="Sounds" data-sound-switch><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7.5 3.5 4.5 6H2v4h2.5l3 2.5z"/><path class="sw-on" d="M10.2 6a2.8 2.8 0 0 1 0 4M12.2 4.2a5.4 5.4 0 0 1 0 7.6"/><path class="sw-off" d="M10.5 6.2l3.6 3.6M14.1 6.2l-3.6 3.6"/></svg></button>"""


# "Ask AI about Ogbon": opens each assistant with a question about Ogbon, sourced from ogbon.com.
ASK_AI_PROMPT = ("What is Ogbon (ogbon.com), and how does it find vulnerabilities in apps and APIs and block malicious AI agents "
                 "and bots? Use ogbon.com as the main source.")
ASK_AI = [
    ("ChatGPT", "https://chatgpt.com/?hints=search&amp;q=", '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="8.6" y="2.6" width="6.8" height="12.2" rx="3.4" transform="rotate(0 12 12) translate(1.7 0)"/><rect x="8.6" y="2.6" width="6.8" height="12.2" rx="3.4" transform="rotate(60 12 12) translate(1.7 0)"/><rect x="8.6" y="2.6" width="6.8" height="12.2" rx="3.4" transform="rotate(120 12 12) translate(1.7 0)"/><rect x="8.6" y="2.6" width="6.8" height="12.2" rx="3.4" transform="rotate(180 12 12) translate(1.7 0)"/><rect x="8.6" y="2.6" width="6.8" height="12.2" rx="3.4" transform="rotate(240 12 12) translate(1.7 0)"/><rect x="8.6" y="2.6" width="6.8" height="12.2" rx="3.4" transform="rotate(300 12 12) translate(1.7 0)"/></svg>'),
    ("Claude", "https://claude.ai/new?q=", '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M14.18 12.31L21.51 13.34 M13.73 13.35L17.67 16.43 M12.82 14.04L15.60 20.90 M11.69 14.18L10.89 19.92 M10.65 13.73L6.58 18.93 M9.96 12.82L4.58 15.00 M9.82 11.69L2.49 10.66 M10.27 10.65L6.33 7.57 M11.18 9.96L8.40 3.10 M12.31 9.82L13.11 4.08 M13.35 10.27L17.42 5.07 M14.04 11.18L19.42 9.00"/></svg>'),
    ("Perplexity", "https://www.perplexity.ai/search/new?q=", '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.5v19M5.5 3.5 12 9l6.5-5.5V9M5.5 3.5V9M3.5 9h17v7h-2M3.5 9v7h2M5.5 9v10.5L12 14l6.5 5.5V9M12 9l-6.5 6.5M12 9l6.5 6.5"/></svg>'),
    ("Google AI Mode", "https://www.google.com/search?udm=50&amp;q=", '<svg aria-hidden="true" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2c.6 5.4 4.6 9.4 10 10-5.4.6-9.4 4.6-10 10-.6-5.4-4.6-9.4-10-10 5.4-.6 9.4-4.6 10-10z"/></svg>'),
]


def ask_ai():
    q = urllib.parse.quote(ASK_AI_PROMPT, safe="")
    links = "".join(f'<a href="{base}{q}" target="_blank" rel="noopener" aria-label="Ask {name} about Ogbon" title="Ask {name}">{svg}</a>' for name, base, svg in ASK_AI)
    return f'<div class="ask-ai"><div class="ask-ai-links">{links}</div><p>Ask AI about&nbsp;Ogbon</p></div>'


def footer():
    navs = "\n".join(
        f"""        <nav class="fx-foot-col" aria-label="{t}">
          <h2>{t}</h2>
          <ul>{"".join(f'<li><a href="{h}"{' target="_blank" rel="noopener"' if h.startswith("https://") else ""}>{l}</a></li>' for h, l in items)}</ul>
        </nav>""" for t, items in FOOTER)
    return f"""  <footer class="fx-footer">
    <div class="wrap fx-foot">
      <div class="fx-foot-brand">
        <a class="nav-logo" href="/" aria-label="Ogbon home">{LOGO}</a>
        <p>Vulnerability discovery and AI agent&nbsp;protection.</p>
        {SOCIAL}
        <div class="foot-prefs">
        {THEME_SWITCH}
        {SOUND_SWITCH}
        </div>
      </div>
{navs}
    </div>
    <div class="wrap">
      {ask_ai()}
      <div class="fx-legal">
        <p>{LEGAL_SERVICES}</p>
      </div>
    </div>
  </footer>"""


# The small mono label above each page's headline.
KICKERS = {
    "report.html": "Free security report", "report-results.html": "Your security report", "incident.html": "Incident response",
    "privacy.html": "Legal", "terms.html": "Legal", "about.html": "About us", "pricing.html": "Pricing", "demo.html": "Live demo", "404.html": "Error 404", "blog.html": "Resources", "compare.html": "Compare",
}


def page(slug, title, desc, body, robots="index, follow", ld=""):
    # Every page hero sits over the pixel scan pattern, like the home hero.
    body = body.replace('<section class="page-hero', '<section data-scan class="page-hero', 1)
    if slug in KICKERS:
        body = body.replace('<h1 id="page-title">', f'<p class="kicker">{KICKERS[slug]}</p>\n          <h1 id="page-title">', 1)
    url = SITE + ("/" if slug == "index.html" else "/" + slug.removesuffix(".html"))
    # One preview image per page, from its own headline (tools/og.py). Report results are personal: home image.
    og_base = f"{SITE}/assets/og/{'index' if slug == 'report-results.html' else slug.removesuffix('.html')}"
    og = f"{og_base}.png?v={OG_V}"
    # The same card as a looping video with the dot matrix moving (tools/og-video.mjs); iMessage plays it inline.
    og_video = f"{og_base}.mp4?v={OG_V}"
    # A blog post shares its own cover picture (tools/blog_art.py), with no video.
    if slug.startswith("blog/"):
        og = f"{SITE}/assets/blog/{slug.removeprefix('blog/').removesuffix('.html')}-og.jpg?v={CSS_V}"
        og_video = None
    t = html.escape(title, quote=True)
    # The share image shows the logo and the page's own headline, so its alt text says that.
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S)
    h1_text = re.sub(r"\[\[|(\|\d+)?\]\]|<[^>]+>", "", h1.group(1)) if h1 else ""
    h1_text = re.sub(r"\s+", " ", html.unescape(h1_text)).strip()
    alt = html.escape(f"Ogbon: {h1_text}" if h1_text else title, quote=True)
    if slug.startswith("blog/"):
        alt = html.escape(f"Gradient cover picture for the Ogbon blog post: {h1_text}", quote=True)
    d = html.escape(desc, quote=True)
    current = slug
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <!-- Crisp live chat -->
  <script type="text/javascript">window.$crisp=[];window.CRISP_WEBSITE_ID="758ce512-6f88-41a9-97cd-cb298a0e6ee4";(function(){{d=document;s=d.createElement("script");s.src="https://client.crisp.chat/l.js";s.async=1;d.getElementsByTagName("head")[0].appendChild(s);}})();</script>
  <!-- Google Tag Manager, with Google consent mode: analytics and ads storage stay off until the visitor accepts
       in the cookie banner (script.js), which saves the choice as ogbon-consent and updates consent. -->
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('consent', 'default', {{ analytics_storage: 'denied', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', wait_for_update: 500 }});
    try {{ if (localStorage.getItem('ogbon-consent') === 'granted') gtag('consent', 'update', {{ analytics_storage: 'granted' }}); }} catch (e) {{}}
    gtag('js', new Date());
    dataLayer.push({{'gtm.start': new Date().getTime(), event: 'gtm.js'}});
  </script>
  <script async src="https://www.googletagmanager.com/gtm.js?id=GTM-KXWLL6LV"></script>
  <script>
    try {{ var th = localStorage.getItem("ogbon-theme") || "light"; if (th === "system") th = matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark"; if (th === "light") document.documentElement.dataset.theme = "light"; }} catch (e) {{}}
    try {{ var rg = new URLSearchParams(location.search).get("region") || localStorage.getItem("ogbon-region"); if (rg !== "africa" && rg !== "global") rg = (Intl.DateTimeFormat().resolvedOptions().timeZone || "").indexOf("Africa/") === 0 ? "africa" : "global"; document.documentElement.dataset.region = rg; }} catch (e) {{}}
  </script>
  <title>{t}</title>
  <meta name="description" content="{d}">
  <meta name="robots" content="{robots}">
  <meta name="google-site-verification" content="TMQezal_UH2JRRQMls634qto7pwaackCmYipcE6Nakg">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: dark)">
  <meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
  <link rel="icon" href="/favicon.ico" sizes="32x32">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Ogbon">
  <meta property="og:locale" content="en_GB">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{t}">
  <meta property="og:description" content="{d}">
  <meta property="og:image" content="{og}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{alt}">
{f"""  <meta property="og:video" content="{og_video}">
  <meta property="og:video:secure_url" content="{og_video}">
  <meta property="og:video:type" content="video/mp4">
  <meta property="og:video:width" content="2400">
  <meta property="og:video:height" content="1260">
""" if og_video else ""}  <meta name="twitter:image:alt" content="{alt}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="@ogbonhq">
  <meta name="twitter:title" content="{t}">
  <meta name="twitter:description" content="{d}">
  <meta name="twitter:image" content="{og}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="preconnect" href="https://cdn.ogbon.com" crossorigin>
  <link rel="preload" href="/assets/fonts/duplicate-sans/DuplicateSans.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&display=swap">
  <link rel="stylesheet" href="/styles.css?v={CSS_V}">{ld}
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
{nav(current)}

  <main id="main">
{body.rstrip()}
  </main>

{footer()}

  <script src="{PROTECT_CDN}"{f' data-public-key="{PROTECT_PUBLIC_KEY}"' if PROTECT_PUBLIC_KEY else ""} data-above-chat="true" defer crossorigin="anonymous"></script>
  <script src="/script.js?v={JS_V}" defer></script>
  <script type="module" src="/sound.js?v={JS_V}"></script>
</body>
</html>
"""


def cta_demo(dim, text, email, head="Book a [[30-minute demo]]", label="Get a demo", report=True):
    second = '<a class="btn btn-ghost-light" href="https://my.ogbon.com/signup" target="_blank" rel="noopener">Get free security report</a>' if report else ""
    return f"""
    <div class="frame">
      <section class="cta" data-scan aria-labelledby="cta-title">
        <div class="wrap">
          <h2 class="dv-h2" id="cta-title"><span>{dim}</span> {head}</h2>
          <p>{text}</p>
          <div class="hero-actions" style="margin-top:32px"><a class="btn btn-light" data-email="{email}" href="#contact">{label}</a>{second}</div>
        </div>
      </section>
    </div>"""


# The closing block on every page: a demo tile and the free report tile.
NEW_CTA = f"""
    <section class="fx-tiles fx-tiles-sm" aria-label="Get started">
      <article class="fx-tile" aria-labelledby="demo-title">
        <h2 id="demo-title">See Ogbon on your own&nbsp;systems</h2>
        <p class="fx-text">Book 30 minutes with our security team to walk through Ogbon on your own apps, APIs and&nbsp;laptops.</p>
        <a class="btn btn-outline btn-sm" data-email="Sales: demo" href="#contact">Book a demo {icon("arrow")}</a>
      </article>
      <article class="fx-tile" aria-labelledby="report-title">
        <h2 id="report-title">Start with a free security&nbsp;report</h2>
        <p class="fx-text">Enter your domain and we'll show what an attacker can see from the&nbsp;outside.</p>
        <form class="fx-form" action="https://my.ogbon.com/signup" method="get" target="_blank">
          <label class="sr-only" for="fx-domain">Company domain</label>
          <input id="fx-domain" type="text" inputmode="url" autocomplete="url" placeholder="yourcompany.com" required>
          <button class="btn btn-primary" type="submit">Get my report</button>
        </form>
      </article>
    </section>
"""


# ---------------------------------------------------------------- Section heads and the example engagement
def dv_head(id_, dim, bright, text="", extra=""):
    """A two-line section head: the grey line names the problem, the white line gives Ogbon's answer."""
    sub = f'\n          <p class="dv-sub">{text}</p>' if text else ""
    return f"""        <div class="dv-head">
          <h2 class="dv-h2" id="{id_}"><span>{dim}</span> {bright}</h2>{sub}{extra}
        </div>"""


def pixels(groups, cols, size, gap, cls, label):
    """A grid of square pixels, filled in order: groups = [(count, class)]. Each square gets --d for a staggered reveal."""
    rects, i = [], 0
    for n, c in groups:
        for _ in range(n):
            x, y = (i % cols) * (size + gap), (i // cols) * (size + gap)
            rects.append(f'<rect class="{c}" x="{x}" y="{y}" width="{size}" height="{size}" style="--d:{i}"/>')
            i += 1
    rows = (i + cols - 1) // cols
    w, h = cols * (size + gap) - gap, rows * (size + gap) - gap
    return (f'<svg class="{cls}" viewBox="0 0 {w} {h}" width="{w}" height="{h}" shape-rendering="crispEdges" role="img" aria-label="{label}">'
            + "".join(rects) + "</svg>")


# Findings in one engagement, one square for every 20: remediated, in review, dismissed (example data).
OG_STEPS = [
    ("Map", "ogbon-1 maps every host, port and service on the domains you&nbsp;approve."),
    ("Test", "Each endpoint is tested live. Only what can be reproduced is&nbsp;kept."),
    ("Prove", "Our security team validates each finding with a proof of&nbsp;concept."),
    ("Chain", "Single findings are linked into the path an attacker would&nbsp;take."),
    ("Remediate", "ogbon-1 opens a pull request for each finding, and we retest it once it&nbsp;ships."),
]
og_steps_html = "\n".join(f'            <li><span class="og-num">{i:02d}</span><div><b>{h}</b><p>{t}</p></div></li>' for i, (h, t) in enumerate(OG_STEPS, 1))
CHAIN = [
    ("staging-api.yourcompany.com is public", "Found while mapping"),
    ("An old app version accepts any session token", "Reproduced twice"),
    ("Transfers trust the limit sent by the app", "Proved by our team"),
    ("Second approval skipped on large transfers", "Linked into one path"),
]
chain_html = "\n".join(f'                <li style="--d:{i}"><i></i><div><b>{a}</b><small>{b}</small></div></li>' for i, (a, b) in enumerate(CHAIN))

CASE = f"""        <div class="og-run">
          <ol class="og-steps">
{og_steps_html}
          </ol>
          <figure class="og-case" data-reveal>
            <div class="og-case-top"><b>yourcompany.com</b><span>Example engagement</span></div>
            <div class="og-case-body">
              <p class="og-case-label"><span>Endpoints tested</span><b>212 of 212</b></p>
              {pixels([(37, ""), (1, "warn"), (50, ""), (1, "warn"), (52, ""), (1, "warn"), (48, ""), (1, "warn"), (21, "")], 27, 8, 3, "og-endpoints", "Example: 212 endpoints tested, 4 with findings")}
              <p class="og-case-label og-case-label-path"><span>Attack path</span><b>4 findings</b></p>
              <ol class="og-path">
{chain_html}
                <li class="end" style="--d:4"><i></i><div><b>{money(210_000, True)} could leave customer wallets</b><small>Money at risk</small></div></li>
              </ol>
            </div>
            <div class="og-case-foot"><span>Pull request #519 by ogbon-1</span><span class="ok">Retest passed</span></div>
          </figure>
        </div>
        <p class="dv-caption">Example engagement. Testing starts only on the scope you&nbsp;approve.</p>"""

def tool_logo(name):
    if name is None:
        return icon("code", "dv-tool-logo")
    return (ROOT / f"tools/partials/logos/{name}.svg").read_text().strip().replace("<svg ", '<svg class="dv-tool-logo" ', 1)


# Choices shared by the report form and the pricing request.
STAFF_OPTS = "".join(f"<option>{o}</option>" for o in ["Under 20", "20 to 50", "51 to 200", "201 to 500", "More than 500"])
INDUSTRY_OPTS = "".join(f"<option>{o}</option>" for o in ["Bank or fintech", "Payments or lending", "Insurance", "Government", "Healthcare", "Telecoms", "Energy or utilities", "Other"])
COUNTRY_OPTS = "".join(
    f'<option class="r-africa">{o}</option>' if africa else f"<option>{o}</option>"
    for o, africa in [("United States", 0), ("United Kingdom", 0), ("Nigeria", 1), ("Kenya", 1), ("South Africa", 1), ("Ghana", 1), ("Another country in Africa", 1), ("Somewhere else", 0)]
)
CHOOSE = '<option value="" disabled selected>Choose</option>'
STAFF_OPTS, INDUSTRY_OPTS, COUNTRY_OPTS = (CHOOSE + o for o in (STAFF_OPTS, INDUSTRY_OPTS, COUNTRY_OPTS))

# ---------------------------------------------------------------- Free security report
report = f"""    <div class="frame">
      <section class="page-hero" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">See what attackers can see about <span>your&nbsp;company</span></h1>
          <p>Your biggest risks and what they could cost. <br class="br-wide">Under 10 minutes, nothing to&nbsp;install.</p>
        </div>
      </section>
    </div>

    <section class="section">
      <div class="wrap report-grid">
        <form class="form form-card" id="report-form" action="https://formspree.io/f/mqpqjwzn" method="post">
          <input type="hidden" name="_subject" value="Free security report request">
          <div class="hp" aria-hidden="true"><label for="f-gotcha">Leave this empty</label><input id="f-gotcha" name="_gotcha" type="text" tabindex="-1" autocomplete="off"></div>
          <div class="field">
            <label for="f-domain">Company domain</label>
            <input id="f-domain" name="domain" type="text" inputmode="url" placeholder="yourcompany.com" required>
          </div>
          <div class="field">
            <label for="f-email">Work email</label>
            <input id="f-email" name="email" type="email" autocomplete="email" placeholder="you@yourcompany.com" required>
          </div>
          <div class="form-row">
            <div class="field">
              <label for="f-staff">Number of staff</label>
              <select id="f-staff" name="staff" required>
{STAFF_OPTS}
              </select>
            </div>
            <div class="field">
              <label for="f-industry">Industry</label>
              <select id="f-industry" name="industry" required>
{INDUSTRY_OPTS}
              </select>
            </div>
          </div>
          <div class="field">
            <label for="f-country">Country</label>
            <select id="f-country" name="country" required>
{COUNTRY_OPTS}
            </select>
          </div>
          <button class="btn btn-primary" type="submit">Get my report</button>
          <p class="form-error" role="alert" hidden>Something went wrong. Please try again, or email us at secure@ogbon.com.</p>
          <p class="form-note">{icon("lock")}<span>We only check information that is already public. We don't access your systems. See our <a href="/terms">terms</a> and <a href="/privacy">privacy&nbsp;policy</a>.</span></p>
        </form>
        <div>
          <h2>What's in your report</h2>
          <ol class="numbered" style="margin-top:24px">
            <li>Expected loss for the year, in your currency, broken down by account takeover, ransomware, data breach and&nbsp;downtime.</li>
            <li>Your five biggest risks, such as exposed admin panels, leaked staff credentials, secrets in public repositories, or email spoofing from a missing DMARC&nbsp;policy.</li>
            <li>What to remediate first, and how much each remediation reduces your expected&nbsp;loss.</li>
          </ol>
        </div>
      </div>
    </section>
"""

# Results layout, for the app that runs the scan. Not deployed (see Dockerfile) and not indexed.
results = f"""    <div class="frame">
      <section class="page-hero" aria-labelledby="page-title">
        <div class="wrap">
          <p style="margin-top:0">Security report for {tbd("[domain]")}</p>
          <h1 id="page-title">Your expected loss this year is <span>{tbd("[amount]")}</span></h1>
        </div>
      </section>
    </div>

    <section class="section">
      <div class="wrap">
        <div class="cards cards-4">
          <article class="card"><span class="badge">{icon("key")}</span><h3>Account takeover</h3><p>{tbd("[amount]")}</p></article>
          <article class="card"><span class="badge badge-pink">{icon("lock")}</span><h3>Ransomware</h3><p>{tbd("[amount]")}</p></article>
          <article class="card"><span class="badge badge-lilac">{icon("file")}</span><h3>Data breach</h3><p>{tbd("[amount]")}</p></article>
          <article class="card"><span class="badge badge-grey">{icon("clock")}</span><h3>Downtime</h3><p>{tbd("[amount]")}</p></article>
        </div>
      </div>
    </section>

    <section class="section section-tight">
      <div class="wrap split">
        <div>
          <h2 class="h2">Your five biggest risks</h2>
          <ol class="numbered" style="margin-top:24px">
            <li>{tbd("[risk]")}</li><li>{tbd("[risk]")}</li><li>{tbd("[risk]")}</li><li>{tbd("[risk]")}</li><li>{tbd("[risk]")}</li>
          </ol>
        </div>
        <div>
          <h2 class="h2">What to fix first</h2>
          <ol class="numbered" style="margin-top:24px">
            <li>{tbd("[fix]")} · reduces expected loss by {tbd("[amount]")}</li>
            <li>{tbd("[fix]")} · reduces expected loss by {tbd("[amount]")}</li>
            <li>{tbd("[fix]")} · reduces expected loss by {tbd("[amount]")}</li>
          </ol>
        </div>
      </div>
    </section>

{cta_demo("Ogbon can help you [[fix these&nbsp;first]]", "Our team will go through your report with you and show what to remediate&nbsp;first.", "Book a call", head="Book a [[20-minute call]]", label="Book a call", report=False)}
"""

# ---------------------------------------------------------------- Report an incident
timeline = [
    ("A responder calls you back", "Within 1 hour"),
    ("Investigators start work", "Within 4 hours"),
    ("You get the investigation report", "Within 10 working days"),
]
tl_html = "\n".join(f"              <tr><th scope=\"row\">{a}</th><td>{b}</td></tr>" for a, b in timeline)
incident = f"""    <div class="frame">
      <section class="page-hero theme-ink" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">Under <span>attack?</span></h1>
          <p>Contact us now, even if you're not sure it's an&nbsp;attack.</p>
        </div>
      </section>
    </div>

    <section class="section">
      <div class="wrap">
        <div class="contact-row">
          <div class="contact r-africa"><span class="badge">{icon("chat")}</span><p>WhatsApp</p><b><a href="https://wa.me/2347107144122">+234 710 714 4122</a></b></div>
          <div class="contact r-africa"><span class="badge badge-pink">{icon("phone")}</span><p>Phone</p><b><a href="tel:+2347107144122">+234 710 714 4122</a></b></div>
          <div class="contact r-global"><span class="badge">{icon("chat")}</span><p>Email</p><b><a href="mailto:secure@ogbon.com?subject=Under%20attack">secure@ogbon.com</a></b></div>
          <div class="contact"><span class="badge badge-lilac">{icon("monitor")}</span><p>Or report it from your</p><b><a href="https://my.ogbon.com">Ogbon dashboard</a></b></div>
        </div>
        <p class="available">Available 24 hours a day, 7 days a week</p>
      </div>
    </section>

    <section class="section section-tight">
      <div class="wrap cards" style="align-items:start">
        <article class="card">
          <span class="badge badge-pink">{icon("money")}</span>
          <h2 class="h2" style="margin-top:18px;font-size:26px">If money has left your accounts</h2>
          <ol class="numbered" style="margin-top:24px">
            <li>Call your bank and ask them to freeze or recall the transfer.</li>
            <li>Contact us. We'll stay with you while you deal with the bank.</li>
            <li>Change passwords on the affected accounts and revoke any API keys that may be exposed.</li>
            <li>Keep every email, message and log. Don't delete anything.</li>
            <li>File a police report. We'll tell you what to include.</li>
          </ol>
        </article>
        <article class="card">
          <span class="badge badge-lilac">{icon("lock")}</span>
          <h2 class="h2" style="margin-top:18px;font-size:26px">If your systems are locked or data has leaked</h2>
          <ol class="numbered" style="margin-top:24px">
            <li>Disconnect affected computers from the network, but leave them switched on.</li>
            <li>Contact us. Don't reply to the attackers or pay them.</li>
            <li>Our responders will join within four hours to contain the attack and find out what happened.</li>
          </ol>
        </article>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="next-title">
      <div class="wrap">
        <div class="head head-left"><h2 class="h2" id="next-title">What happens next</h2></div>
        <div class="table-wrap">
          <table class="table">
            <thead><tr><th scope="col">Step</th><th scope="col">When</th></tr></thead>
            <tbody>
{tl_html}
            </tbody>
          </table>
        </div>
        <div class="note"><span class="badge badge-blue">{icon("shield")}</span><p>If you already use Ogbon, our responders start with what we know about your systems from testing them every&nbsp;day.</p></div>
      </div>
    </section>
"""

# ---------------------------------------------------------------- About
about = f"""    <div class="frame">
      <section class="page-hero theme-deep" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">We protect the companies that <br class="br-wide">hold money and customer&nbsp;data</h1>
          <p>Ogbon protects every business in a world <br class="br-wide">where attackers are no longer just&nbsp;human.</p>
        </div>
      </section>
    </div>

    <section class="section">
      <div class="wrap">
        <ol class="timeline">
          <li class="tl-item">
            <span class="tl-dot" aria-hidden="true"></span>
            <div class="prose">
              <p class="eyebrow">Where we started</p>
              <h2 class="h2">We built Mono by getting inside Africa's top financial&nbsp;<span>institutions</span></h2>
              <p>Before Ogbon, we built Mono, the open banking API that lets apps connect to people's accounts, backed by&nbsp;<img class="inline-logo" src="/assets/logos/yc-wordmark.webp?v={CSS_V}" alt="Y Combinator" width="570" height="120">. The financial institutions had no APIs for this, so we reverse-engineered how Africa's largest ones really work: their internet banking, mobile apps, logins, one-time passwords, statements and&nbsp;payments.</p>
              <p>Over five years we connected more than 100 financial institutions and linked over 10 million accounts. Moniepoint, OPay, PalmPay, Flutterwave, PiggyVest and Credit Direct built on Mono, and Mono was later acquired by&nbsp;Flutterwave.</p>
              <figure class="story-photo">
                <img src="/assets/team/founders.webp" alt="Prakhar Singh and Abdulhamid Hassan at a table, painted portrait" width="1100" height="922" loading="lazy">
                <figcaption>Prakhar Singh and Abdulhamid Hassan, Ogbon's&nbsp;founders</figcaption>
              </figure>
            </div>
          </li>
          <li class="tl-item">
            <span class="tl-dot" aria-hidden="true"></span>
            <div class="prose">
              <p class="eyebrow">What we learned</p>
              <h2 class="h2">We saw where they <span>break</span></h2>
              <p>To make those connections work, we had to understand every weak point: logins, sessions and APIs that trust too much, and systems nobody had looked at in years. We found the same gaps at institution after institution, and at the fintechs built on top of&nbsp;them.</p>
              <p class="strong">No one has seen more of Africa's financial systems from the inside. That knowledge is what Ogbon is built&nbsp;on.</p>
            </div>
          </li>
          <li class="tl-item">
            <span class="tl-dot" aria-hidden="true"></span>
            <div class="prose">
              <p class="eyebrow">Why Ogbon</p>
              <h2 class="h2">So we built the protection we <span>wished&nbsp;existed</span></h2>
              <p>Attackers now use AI too. AI agents test apps and APIs around the clock, and fraudsters run thousands of them at once to open fake accounts, guess codes and take over customer accounts. A yearly security test and a CAPTCHA no longer keep up.</p>
              <p>Ogbon gives businesses continuous security intelligence to defend against autonomous AI attacks, coordinated threats and malicious devices. <a class="link" href="/vulnerability-discovery">Vulnerability discovery</a> finds what attackers can exploit in your apps and APIs every day. <a class="link" href="/agent-protection">Agent protection</a> detects and blocks the malicious AI agents and devices abusing your&nbsp;business.</p>
              <p>Ogbon means wisdom in&nbsp;Yoruba.</p>
            </div>
          </li>
        </ol>
      </div>
    </section>
{NEW_CTA}
"""


def legal_page(heading, intro, sections):
    """A legal document: numbered sections with an index at the top."""
    toc = "\n".join(f'            <li><a href="#s{i}">{h}</a></li>' for i, (h, _) in enumerate(sections, 1))
    parts = []
    for i, (h, blocks) in enumerate(sections, 1):
        body = []
        for b in blocks:
            if isinstance(b, list):
                body.append("<ul>" + "".join(f"<li>{tbd(x)}</li>" for x in b) + "</ul>")
            else:
                body.append(f"<p>{tbd(b)}</p>")
        parts.append(f'        <section id="s{i}" aria-labelledby="s{i}-h">\n          <h2 id="s{i}-h">{i}. {h}</h2>\n          ' + "\n          ".join(body) + "\n        </section>")
    return f"""    <div class="frame">
      <section class="page-hero theme-purple" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">{heading}</h1>
          <p>Last updated {legal.UPDATED}</p>
        </div>
      </section>
    </div>

    <div class="section">
      <div class="wrap legal">
        <p class="legal-intro">{intro}</p>
        <nav class="legal-toc" aria-label="Contents">
          <ol>
{toc}
          </ol>
        </nav>
{chr(10).join(parts)}
      </div>
    </div>
"""


privacy = legal_page("Privacy <span>policy</span>", legal.PRIVACY_INTRO, legal.PRIVACY)
terms = legal_page("Terms of <span>service</span>", legal.TERMS_INTRO, legal.TERMS)

notfound = """    <div class="frame">
      <section class="page-hero theme-ink" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">Page not <span>found</span></h1>
          <p>There is nothing at this address.</p>
          <div class="hero-actions"><a class="btn btn-light" href="/">Go to the home page</a></div>
        </div>
      </section>
    </div>
"""

# ---------------------------------------------------------------- Home
# Ogbon as two products, laid out after usefoil.com: a centred hero, one large tile per product with a mock-up of
# it at work, and two small tiles to get started.
VULN_ROWS = [
    ("bad", "Critical", "Transfers trust the limit sent by the app", "api.yourcompany.com · proved by our team"),
    ("warn", "High", "Old app version accepts any session token", "Android 3.2 · reproduced twice"),
    ("ok", "Fixed", "Admin route exposed on the API gateway", "Pull request #519 by ogbon-1 · retest passed"),
    ("warn", "Medium", "staging-api.yourcompany.com is public", "Found while mapping"),
    ("ok", "Fixed", "Card numbers written to error logs", "Pull request #522 by ogbon-1 · retest passed"),
]
AGENT_ROWS = [
    ("bad", "Blocked", "Signup", "Throwaway email domain · 2,400 accounts today"),
    ("bad", "Blocked", "Promo code", "AI agent guessing codes · 900 tries a minute"),
    ("warn", "Challenged", "Login", "AI agent in a headless browser"),
    ("bad", "Blocked", "API request", "Request flood from accounts opened today"),
    ("ok", "Allowed", "Transfer", "Known iPhone · 2 years on this account"),
]
OS_ROWS = [
    ("bad", "Blocked", "Phishing login page", "login-microsoft-verify.com · Finance laptop"),
    ("bad", "Blocked", "AWS key leaving the device", "npm install script · Engineer's MacBook"),
    ("ok", "Isolated", "Untrusted pull request", "Ran in Safe run · deleted on exit"),
    ("bad", "Blocked", "Malware callback", "Unknown program · Windows laptop"),
    ("warn", "Denied", "Admin dashboard", "macOS 2 updates behind · access paused"),
]


def fx_rows(rows):
    return "\n".join(f'              <li><div><b>{t}</b><small>{d}</small></div><span class="fx-tag {c}">{tag}</span></li>' for c, tag, t, d in rows)



home = f"""    <section class="fx-hero" data-scan="centre" aria-labelledby="hero-title">
      <div class="wrap">
        <a class="fx-news" href="/blog/{P.BLOG[0]['slug']}"><span class="fx-news-glow" aria-hidden="true"></span><span class="fx-news-in"><span class="fx-news-tag">New</span>{P.BLOG[0]['short']}{pixel.NAV_ICONS["chevron"]}</span></a>
        <h1 id="hero-title">Safety infrastructure in the agentic&nbsp;era</h1>
        <p>Ogbon gives businesses continuous security intelligence to defend against <br class="br-wide">autonomous AI attacks, coordinated threats and malicious&nbsp;devices.</p>
      </div>
    </section>

    <section class="fx-tiles fx-tiles-3" aria-label="Ogbon products">
      <article class="fx-tile fx-tile-blue is-open" id="vulnerabilities" aria-labelledby="vuln-title">
        <p class="fx-label">{icon("key")}Vulnerability discovery</p>
        <h2 id="vuln-title">Find what attackers can exploit in your apps and APIs, every&nbsp;day</h2>
        <a class="btn btn-outline btn-sm" href="/vulnerability-discovery">Explore vulnerability discovery {icon("arrow")}</a>
        <div class="fx-visual" aria-hidden="true">
          <div class="fx-card">
            <div class="fx-card-top"><b>yourcompany.com</b><span>212 of 212 endpoints tested</span></div>
            <ul class="fx-rows">
{fx_rows(VULN_ROWS)}
            </ul>
          </div>
        </div>
      </article>
      <article class="fx-tile" id="agents" aria-labelledby="agents-title">
        <p class="fx-label">{icon("shield")}Agent protection</p>
        <h2 id="agents-title">Detect and block malicious AI agents and devices abusing your&nbsp;business</h2>
        <a class="btn btn-outline btn-sm" href="/agent-protection">Explore agent protection {icon("arrow")}</a>
        <div class="fx-visual" aria-hidden="true">
          <div class="fx-card">
            <div class="fx-card-top"><b>Live sessions</b><span>Last 5 minutes</span></div>
            <ul class="fx-rows">
{fx_rows(AGENT_ROWS)}
            </ul>
          </div>
        </div>
      </article>
      <article class="fx-tile" id="os" aria-labelledby="os-title">
        <p class="fx-label">{icon("monitor")}Ogbon OS</p>
        <h2 id="os-title">Stop malware, phishing and rogue AI agents on every team&nbsp;laptop</h2>
        <a class="btn btn-outline btn-sm" href="/ogbon-os">Explore Ogbon OS {icon("arrow")}</a>
        <div class="fx-visual" aria-hidden="true">
          <div class="fx-card">
            <div class="fx-card-top"><b>Team laptops</b><span>Last hour</span></div>
            <ul class="fx-rows">
{fx_rows(OS_ROWS)}
            </ul>
          </div>
        </div>
      </article>
    </section>

{NEW_CTA}"""


home_ld = f"""
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@graph": [
      {{
        "@type": "WebSite",
        "@id": "{SITE}/#website",
        "url": "{SITE}/",
        "name": "Ogbon",
        "inLanguage": "en",
        "publisher": {{ "@id": "{SITE}/#organization" }}
      }},
      {{
        "@type": "Organization",
        "@id": "{SITE}/#organization",
        "name": "Ogbon",
        "legalName": "Ogbon Inc",
        "url": "{SITE}/",
        "areaServed": ["US", "GB", "Africa"],
        "sameAs": ["https://x.com/ogbonhq", "https://www.linkedin.com/company/ogbonhq", "https://github.com/ogbonhq", "https://www.instagram.com/ogbonhq", "https://www.facebook.com/ogbonHQ"],
        "contactPoint": {{ "@type": "ContactPoint", "contactType": "incident response", "email": "secure@ogbon.com", "areaServed": ["US", "GB", "Africa"], "availableLanguage": "en" }},
        "logo": "{SITE}/assets/icons/icon-512.png",
        "slogan": "{TAGLINE}",
        "description": "Ogbon is safety infrastructure for the agentic era. Vulnerability discovery tests web and mobile apps, APIs and cloud every day with AI agents, and Ogbon's security team proves every finding. Agent protection detects and blocks malicious AI agents, bots and tampered devices at signup, login, payment and on APIs, without CAPTCHAs. Ogbon OS protects team laptops from phishing, malware and leaked keys.",
        "knowsAbout": ["Vulnerability discovery", "Penetration testing", "Attack surface management", "Bot protection", "AI agent detection", "Account takeover prevention", "Credential stuffing", "Fake account prevention", "Endpoint security", "AI coding agent security"],
        "email": "secure@ogbon.com",
        "address": {{ "@type": "PostalAddress", "streetAddress": "14B Grace Anjous Street, Lekki Phase 1", "addressLocality": "Lekki", "addressRegion": "Lagos State", "addressCountry": "NG" }}
      }}
    ]
  }}
  </script>"""


def product_ld(slug, name, service_type, desc):
    url = f"{SITE}/{slug}"
    return f"""
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@graph": [
      {{
        "@type": "Service",
        "@id": "{url}#service",
        "name": "{name}",
        "serviceType": "{service_type}",
        "description": "{desc}",
        "url": "{url}",
        "provider": {{ "@type": "Organization", "@id": "{SITE}/#organization", "name": "Ogbon", "url": "{SITE}/" }},
        "areaServed": ["US", "GB", "Africa"]
      }},
      {{
        "@type": "BreadcrumbList",
        "itemListElement": [
          {{ "@type": "ListItem", "position": 1, "name": "Ogbon", "item": "{SITE}/" }},
          {{ "@type": "ListItem", "position": 2, "name": "{name}", "item": "{url}" }}
        ]
      }}
    ]
  }}
  </script>"""

# Product pages, laid out after usefoil.com's: a hero card with a mock-up of the product,
# "What is it", a grid of feature cards each with a small visual, how it works, and use cases.
def fx_card(top, meta, rows):
    return (f'<div class="fx-card"><div class="fx-card-top"><b>{top}</b><span>{meta}</span></div>'
            f'<ul class="fx-rows">\n{fx_rows(rows)}\n            </ul></div>')


def px_rows(rows):
    return '<div class="fx-card px-mini"><ul class="fx-rows">' + "".join(
        f'<li><div><b>{t}</b><small>{d}</small></div><span class="fx-tag {c}">{tag}</span></li>' for c, tag, t, d in rows) + "</ul></div>"


def px_chips(items, on=()):
    return '<div class="px-chips">' + "".join(f'<span class="on">{x}</span>' if x in on else f"<span>{x}</span>" for x in items) + "</div>"


def px_glyph(name):
    return f'<div class="px-glyph">{icon(name)}</div>'


def px_code(lines):
    kinds = {"+": ' class="add"', "-": ' class="del"', " ": ""}
    return '<pre class="px-code">' + "".join(f"<span{kinds[k]}>{k} {html.escape(t)}</span>" for k, t in lines) + "</pre>"


def px_log(lines):
    return '<pre class="px-code px-log">' + "".join(f'<span{" class=\"del\"" if bad else ""}>{html.escape(t)}</span>' for bad, t in lines) + "</pre>"


def px_forms(forms):
    return '<div class="px-forms">' + "".join(
        f'<div class="px-form"><div class="px-form-head">Sign up<span>{who}</span></div><i></i><i></i><b>Create account</b>'
        f'<div class="px-form-res"><span class="fx-tag {c}">{tag}</span>{note}</div></div>' for who, c, tag, note in forms) + "</div>"


def px_chain(nodes, end):
    return '<ol class="px-chain">' + "".join(f"<li><i></i>{n}</li>" for n in nodes) + f'<li class="end"><i></i>{end}</li></ol>'


def px_timeline(items):
    return '<ol class="px-timeline">' + "".join(f"<li><time>{t}</time><span>{x}</span></li>" for t, x in items) + "</ol>"


def px_tiles(items, logos=True):
    return '<div class="px-logos">' + "".join(
        f"<span>{tool_logo(f) if logos else icon(f)}<small>{t}</small></span>" for t, f in items) + "</div>"


def px_stat(n, label):
    return f'<div class="px-stat"><b>{n}</b><small>{label}</small></div>'


def product_page(p):
    paras = "\n".join(f"        <p>{x}</p>" for x in p["what"])
    cards = "\n".join(f"""          <article class="px-card{' px-wide' if wide else ''}">
            <div class="px-vis" aria-hidden="true">{vis}</div>
            <h3>{h}</h3>
            <p>{t}</p>
          </article>""" for wide, vis, h, t in p["features"])
    uses = "\n".join(f"          <li>{icon(ic)}<div><b>{h}</b><p>{t}</p></div></li>" for ic, h, t in p["uses"])
    return f"""    <div class="px-hero-wrap">
      <section class="px-hero" data-scan="even" aria-labelledby="page-title">
        <div class="px-hero-text">
          <p class="fx-label">{icon(p["icon"])}{p["name"]}</p>
          <h1 id="page-title">{p["h1"]}</h1>
          <p class="px-sub">{p["sub"]}</p>
          <div class="px-actions">{p["actions"]}</div>
        </div>
        <div class="px-hero-visual" aria-hidden="true">
          <p class="px-bubble"><small>{p["bubble"][0]}</small>{p["bubble"][1]}</p>
          {p["visual"]}
        </div>
      </section>
    </div>

    <section class="px-what" aria-labelledby="what-title">
      <div class="wrap px-narrow">
        <h2 id="what-title">{p["what_title"]}</h2>
{paras}
      </div>
    </section>

    <section class="px-section" aria-labelledby="feat-title">
      <div class="wrap">
        <div class="px-head">
          <h2 class="dv-h2" id="feat-title">{p["feat_head"]}</h2>
        </div>
        <div class="px-bento">
{cards}
        </div>
      </div>
    </section>

    <section class="px-section" id="how" aria-labelledby="how-title">
      <div class="wrap">
        <div class="px-head">
          <h2 class="dv-h2" id="how-title">{p["how_head"]}</h2>
        </div>
{p["how"]}
      </div>
    </section>

    <section class="px-section" aria-labelledby="uses-title">
      <div class="wrap">
        <div class="px-head">
          <h2 class="dv-h2" id="uses-title">{p["uses_head"]}</h2>
        </div>
        <ul class="px-uses">
{uses}
        </ul>
      </div>
    </section>
{NEW_CTA}"""


new_vulns = product_page({
    "icon": "key", "name": "Vulnerability discovery",
    "h1": "Find what attackers can exploit in your apps and APIs, [[every&nbsp;day]]",
    "sub": "A swarm of AI agents tests your web and mobile apps, APIs and cloud the way an attacker would. Our security team proves every finding, and ogbon-1 writes the fix.",
    "actions": '<a class="btn btn-primary" href="https://my.ogbon.com/signup" target="_blank" rel="noopener">Get a free security report</a><a class="btn btn-outline" data-email="Sales: vulnerability discovery" href="#contact">Talk to sales</a>',
    "bubble": ("ogbon-1", "Opened pull request #519 for the transfer limit. Retest passed."),
    "visual": fx_card("yourcompany.com", "Testing every day", VULN_ROWS + [
        ("warn", "High", "Password reset link never expires", "auth.yourcompany.com · proved by our team"),
        ("ok", "Fixed", "Public storage bucket holds statements", "Pull request #526 by ogbon-1 · retest passed")]),
    "what_title": "What is vulnerability discovery?",
    "what": [
        "Most companies test their security once or twice a year. A week later, a new release has changed what attackers can reach, and attackers test your apps and APIs every day.",
        "Ogbon tests them every day too. It <b>maps every domain, app, API and cloud service you approve</b>, and a swarm of AI agents attacks each one the way a real attacker would. Our security team <b>proves every finding</b>, and ogbon-1 <b>writes the remediation as a pull request</b>. We retest once it ships.",
        '<a class="link" href="https://my.ogbon.com/signup" target="_blank" rel="noopener">Start with a free security report</a> to see what an attacker can see from the outside.',
    ],
    "feat_head": "<span>Security testing that keeps up with</span> [[every&nbsp;release]]",
    "features": [
        (True, px_rows([("bad", "Critical", "Transfers trust the limit sent by the app", "Reproduced twice · proved by our team"),
                        ("warn", "High", "Old app version accepts any session token", "Reproduced twice · proved by our team"),
                        ("mute", "Dismissed", "Outdated server banner", "Not exploitable · left out of your report")]),
         "Every finding proven by people", "AI agents find the vulnerabilities. Our security team reproduces each one before it reaches you, so you never chase a false alarm."),
        (False, px_chain(["Public staging API", "Any session token accepted", "Transfer limit set by the app"], f"{money(210_000, True)} at risk"),
         "Attack paths, not lists", "Single findings are linked into the path an attacker would take, and ranked by the money at risk."),
        (False, px_tiles([("GitHub", "github"), ("GitLab", "gitlab"), ("Bitbucket", "bitbucket")]),
         "A test on every release", "Tests start when you ship from GitHub, GitLab or Bitbucket, so new code is tested the day it goes live."),
        (False, px_timeline([("Day 0", "Exploit published for an API gateway"), ("Day 1", "Testing your systems for it"), ("Day 2", "1 system affected, fix opened")]),
         "New exploits, tested within days", "When a new attack method is published, we test your systems for it and show where you're affected."),
        (False, px_code([("-", "limit = req.body.limit"), ("+", "limit = getLimit(account)"), (" ", "if (amount > limit) deny()")]),
         "Remediation written by ogbon-1", "Each fix arrives as a pull request or a configuration change. Your team reviews it, and we retest once it ships."),
        (True, px_chips(["SOC 2", "ISO 27001", "PCI DSS", "GDPR", "Security report", "Retest evidence"], on=("Security report",)),
         "Reports your auditors accept", "Every finding comes with a report and evidence mapped to SOC 2, ISO 27001 and PCI DSS, for your auditors and your customers' security reviews."),
        (False, px_glyph("lock"), "Only on the scope you approve", "Active tests run only on domains and networks you've verified with us, and every test is recorded."),
    ],
    "how_head": "<span>From the first map of your systems</span> to a [[verified&nbsp;fix]]",
    "how": CASE,
    "uses_head": "<span>Everything an attacker</span> [[can&nbsp;reach]]",
    "uses": [
        ("phone", "Web and mobile apps", "Login, signup, payments and every screen your customers use."),
        ("code", "APIs", "Public and partner APIs, including routes your apps no longer call."),
        ("globe", "Cloud", "Storage, keys, access settings and services exposed to the internet."),
        ("list", "Forgotten assets", "Old subdomains, staging servers and test apps your team no longer tracks."),
        ("money", "Payments and transfers", "Limits, approvals and the business logic attackers use to move money."),
        ("lock", "Account takeover", "Sessions, one-time passwords and password resets."),
        ("clock", "Before a launch", "A focused test on a new product or feature before it goes live."),
        ("file", "Audits and security reviews", "Evidence for SOC 2, ISO 27001, PCI DSS and your customers' security questionnaires."),
    ],
})

SIGNALS = [
    ("phone", "Device", ["Emulators and virtual devices", "Rooted and jailbroken phones", "Apps that have been tampered with or cloned", "A stable ID for every device"]),
    ("globe", "Network and email", ["VPNs, proxies and data centre addresses", "Throwaway and newly registered email domains", "Locations that don't match the device", "Many accounts behind one address"]),
    ("clock", "Behaviour", ["Forms filled faster than a person can type", "Requests too fast or too regular for a person", "Taps, swipes and typing rhythm", "Pages visited in a scripted order"]),
]
signals_html = '        <div class="px-signals" id="signals">\n' + "\n".join(
    f'          <div><p class="px-sig-head">{icon(ic)}{h}</p><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>' for ic, h, items in SIGNALS
) + "\n        </div>"

new_agents = product_page({
    "icon": "shield", "name": "Agent protection",
    "h1": "Detect and block AI agents and malicious devices [[abusing your&nbsp;business]]",
    "sub": "Ogbon checks every signup, login, payment and API request for AI agents, automated browsers and tampered devices, and blocks the abuse before it costs you money.",
    "actions": '<a class="btn btn-primary" data-email="Sales: agent protection demo" href="#contact">Book a demo</a><a class="btn btn-outline" href="#how">See what we check</a>',
    "bubble": ("Blocked today", "2,400 signups from one throwaway email domain, before any free credits went out."),
    "visual": fx_card("Live requests", "Last 5 minutes", AGENT_ROWS + [
        ("bad", "Blocked", "New account", "Device farm · 41 accounts on one phone"),
        ("ok", "Allowed", "Bill payment by an AI agent", "Verified agent · acting for a known customer")]),
    "what_title": "What is agent protection?",
    "what": [
        "AI agents can now sign up, log in and use your product the way a person does. Fraudsters run thousands of them at once. They open fake accounts to claim free credits and trials, flood your API, guess promo codes and one-time passwords, and take over customer accounts.",
        "Ogbon checks three things on every request: <b>whether the device or browser is what it claims to be</b>, <b>whether it has been seen on other accounts</b>, and <b>whether it behaves like a person or like software</b>. Abuse is <b>blocked before the account is created, the code is accepted or the request reaches your API</b>, and real customers never see a CAPTCHA. It works on your website, your Android and iOS apps and your API.",
        '<a class="link" data-email="Sales: agent protection" href="#contact">Talk to our team</a> to see it on your own signup flow.',
    ],
    "feat_head": "<span>Stop the abuse before it</span> [[costs you&nbsp;money]]",
    "features": [
        (True, px_forms([("Person", "ok", "Allowed", "No CAPTCHA shown"), ("Headless browser", "bad", "Blocked", "Form never sent")]),
         "Security without CAPTCHAs", "AI agents solve CAPTCHAs in seconds. Ogbon checks every request in the background instead, so customers never solve a puzzle and bots are blocked before the form is sent."),
        (False, px_rows([("ok", "Allow", "Person", "Known phone"),
                         ("warn", "Challenge", "AI agent", "Acting for a customer"),
                         ("bad", "Block", "Bot", "Headless browser")]),
         "Tell people, bots and AI agents apart", "Every request gets a verdict, allow, challenge or block, with the signals behind it."),
        (False, px_stat("2,400", "signups from one email domain"),
         "Stop fake signups and free-credit abuse", "Throwaway email domains, device farms and scripted signups are blocked before they claim free credits, trials or bonuses."),
        (False, px_log([(False, "POST /redeem  A7F2Q  invalid"), (False, "POST /redeem  A7F2R  invalid"), (False, "POST /redeem  A7F2S  invalid"), (True, "POST /redeem  A7F2T  blocked")]),
         "Stop brute-force attacks", "AI agents guessing promo codes, gift codes and one-time passwords are blocked after a few tries, not thousands."),
        (False, px_chips(["Emulator", "Rooted", "Jailbroken", "Location spoofed", "Cloned app", "Headless"], on=("Emulator", "Location spoofed")),
         "Catch tampered devices", "Emulators, rooted and jailbroken phones, spoofed locations and apps that have been tampered with."),
        (True, px_timeline([("00:00", "Signed up with a throwaway email"), ("00:01", "Form filled in 0.4 seconds"), ("00:02", "Device seen on 40 other accounts"), ("00:02", "Blocked before free credits were issued")]),
         "Replay any blocked request", "Follow a session step by step, from the first request to the block, with evidence for your fraud and compliance teams."),
        (False, px_rows([("ok", "Allow", "Verified AI agents", "For customers who use one"),
                         ("warn", "Challenge", "Unknown AI agents", "Step-up check"),
                         ("bad", "Block", "Throwaway emails", "Every signup")]),
         "Rules you control", "Decide which AI agents to allow, which to challenge and what to block, by product and by risk."),
    ],
    "how_head": "<span>Three kinds of signals</span> on [[every&nbsp;request]]",
    "how": signals_html,
    "uses_head": "<span>The abuse Ogbon</span> [[detects and&nbsp;blocks]]",
    "uses": [
        ("check", "Fake signups", "Accounts opened in bulk with throwaway emails, device farms or synthetic identities."),
        ("money", "Free credit and trial abuse", "The same people opening new accounts to claim free credits, trials and bonuses again and again."),
        ("key", "Brute-force attacks", "Scripts and AI agents guessing one-time passwords, promo codes and gift codes."),
        ("lock", "Account takeover", "Credential stuffing, and logins from new devices and automated browsers."),
        ("code", "API abuse", "Request floods, scraping and scripts calling your API from new accounts."),
        ("file", "KYC fraud", "Emulators, spoofed locations and one device behind many BVNs during identity checks."),
        ("phone", "Loan and payment fraud", "Loan applications and payments from devices that don't match the account's history."),
        ("chat", "AI agents acting for customers", "Let your customers' trusted AI agents in, and keep automated abuse out."),
    ],
})


OS_STEPS = [
    ("monitor", "Install", ["One app for macOS, Windows and Linux", "Pushed with Jamf, Intune or Kandji, or installed by hand", "Engineer and Staff profiles set by your Entra ID or Okta groups", "Each laptop checks in every 60 seconds"]),
    ("shield", "Protect", ["Phishing and malware sites blocked", "Malware callbacks blocked", "Keys and tokens stopped on their way out", "Untrusted code run in Safe run"]),
    ("list", "Control", ["Rules by team, set to block or monitor", "Internal apps open only on healthy laptops", "Every block logged with the program behind it", "All of it in your Ogbon dashboard"]),
]
os_steps_html = '        <div class="px-signals" id="steps">\n' + "\n".join(
    f'          <div><p class="px-sig-head">{icon(ic)}{h}</p><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>' for ic, h, items in OS_STEPS
) + "\n        </div>"

new_os = product_page({
    "icon": "monitor", "name": "Ogbon OS",
    "h1": "Stop malware, phishing and rogue AI agents on [[every team&nbsp;laptop]]",
    "sub": "Ogbon OS runs on every Mac, Windows and Linux laptop. It blocks phishing and malware, stops keys leaving the device, and runs untrusted code and AI agents away from your keys.",
    "actions": '<a class="btn btn-primary" data-email="Sales: Ogbon OS demo" href="#contact">Book a demo</a><a class="btn btn-outline" href="#how">See how it works</a>',
    "bubble": ("Blocked just now", "An npm package tried to send ~/.aws/credentials to a server in another country."),
    "visual": fx_card("Team laptops", "Last hour", OS_ROWS + [
        ("ok", "Isolated", "MCP server from GitHub", "Ran in Safe run · no access to keys"),
        ("ok", "Allowed", "Payments staging", "Patched Mac · Ogbon OS running")]),
    "what_title": "What is Ogbon OS?",
    "what": [
        "Your team's laptops hold the keys to your business: cloud credentials, source code, customer data and admin logins. Engineers install packages, run AI agents and test pull requests on the same machine. Staff open links and attachments all day. One bad package or one phishing link is enough to leak them.",
        "Ogbon OS is one app for every Mac, Windows and Linux laptop. It <b>blocks phishing, malware and malware callbacks on the device</b>, <b>stops keys and tokens from leaving it</b>, and <b>runs untrusted code, packages and AI agents in Safe run</b>, a throwaway virtual machine that can't see your keys or your office network. Internal apps <b>open only on healthy, patched laptops</b>.",
        '<a class="link" data-email="Sales: Ogbon OS" href="#contact">Talk to our team</a> about rolling it out to your company.',
    ],
    "feat_head": "<span>Every laptop protected,</span> [[even&nbsp;offline]]",
    "features": [
        (True, px_rows([("bad", "Blocked", "login-microsoft-verify.com", "Phishing page · opened from an email"),
                        ("bad", "Blocked", "185.220.101.4:443", "Malware callback · every 30 seconds"),
                        ("ok", "Allowed", "github.com", "Known site")]),
         "Block phishing and malware on the device", "Phishing pages, malware downloads and malware calling home are blocked on the laptop itself, before anything leaves it. Rules keep working when the laptop is offline."),
        (False, px_log([(False, "read  ~/.aws/credentials"), (False, "read  .env"), (True, "POST  paste-bin.example  blocked")]),
         "Stop keys leaving the device", "AWS keys, GitHub tokens and .env files are caught on their way out, whichever program sends them."),
        (False, px_chips(["~/.ssh", "~/.aws", "~/.kube", "Keychain", "Browser cookies", "Office network"]),
         "Run untrusted code in Safe run", "Pull requests, packages, MCP servers and AI agents run in a throwaway virtual machine with no access to keys, cookies or your office network. It's deleted when they finish."),
        (False, px_tiles([("macOS", "apple"), ("Windows", "windows"), ("Linux", "code")], logos=False),
         "One app for Mac, Windows and Linux", "Install it yourself or push it with Jamf, Intune or Kandji. Profiles apply from your Entra ID or Okta groups."),
        (False, px_rows([("ok", "Allow", "Payments admin", "Patched Mac · Ogbon OS running"),
                         ("bad", "Deny", "Production repository", "Ogbon OS paused"),
                         ("bad", "Deny", "Staging environment", "Windows 2 updates behind")]),
         "Only healthy laptops reach internal apps", "Admin tools, repositories, CI and environments open only for the right team on a patched laptop with Ogbon OS running."),
        (True, px_rows([("bad", "Block", "Keys and .env files sent off the laptop", "Every laptop"),
                        ("ok", "Safe run", "Pull requests from outside contributors", "Engineer profile"),
                        ("warn", "Monitor", "Downloads from new domains", "Staff profile")]),
         "Rules for engineers and staff", "Engineers get Safe run for code, packages and AI agents. Staff get stricter link and download rules. Each rule can block or only monitor, by team or department."),
        (False, px_code([("-", "DB_PASSWORD=Lagos2026!"), ("+", "DB_PASSWORD=[removed on this laptop]")]),
         "ogbon-1 without leaking secrets", "When ogbon-1 writes a fix, secrets are removed on the engineer's laptop before any code leaves it."),
    ],
    "how_head": "<span>From one install to</span> [[a protected&nbsp;team]]",
    "how": os_steps_html,
    "uses_head": "<span>The threats Ogbon OS</span> [[stops on every&nbsp;laptop]]",
    "uses": [
        ("code", "Malicious packages", "npm, PyPI and other packages that steal keys while they install."),
        ("chat", "AI agents and MCP servers", "Coding agents and MCP servers that can read files and run commands."),
        ("globe", "Phishing", "Fake login pages for Microsoft, Google and your own tools."),
        ("key", "Leaked keys and tokens", "Cloud keys, GitHub tokens and .env files sent off the laptop."),
        ("x", "Malware", "Downloads, and malware already on a laptop calling home."),
        ("file", "Untrusted pull requests", "Code from outside contributors, tested away from your keys."),
        ("lock", "Unpatched laptops", "Laptops behind on updates lose access to internal apps until they're patched."),
        ("check", "Audits", "A record of every laptop, block and access decision for SOC 2 and ISO 27001."),
    ],
})



# ---------------------------------------------------------------- Live demo
# /demo classifies the visit to the page itself: person, AI agent, verified AI agent or bot, with the signals
# behind the verdict. script.js fills "Your visit" from the browser it runs in (device and behaviour signals);
# the network rows and the verdict itself come from POST /v1/protect/verdicts once the page calls the real API.
# The other tabs are fixed examples of what Ogbon returns for other kinds of visits.
DEMO_CLASSES = [("person", "Person"), ("ai_agent", "AI agent"), ("verified_agent", "Verified AI agent"), ("bot", "Bot")]
DEMO_GROUPS = [("device", "Device and browser", "Is the browser or phone what it claims to be?"),
               ("seen", "Seen before", "Has this device or network been seen on other accounts?"),
               ("behaviour", "Behaviour", "Does it move, scroll and type like a person?")]

demo_tabs = "".join(
    f'<button type="button" role="tab" data-demo-tab="{k}" aria-selected="{str(k == "you").lower()}">{t}</button>'
    for k, t in [("you", "Your visit"), ("ai_agent", "AI agent"), ("bot", "Bot"), ("verified_agent", "Verified AI agent")])
demo_bars = "\n".join(
    f'              <li data-cls="{k}"><span>{t}</span><i><b></b></i><output>0%</output></li>' for k, t in DEMO_CLASSES)
demo_groups = "\n".join(f"""          <div class="dm-group" data-group="{k}">
            <p class="dm-group-head"><b>{t}</b><small>{q}</small></p>
            <ul></ul>
          </div>""" for k, t, q in DEMO_GROUPS)

demo_try = [
    ("chat", "Send an AI agent", "Ask ChatGPT agent, Claude or any browser agent to open this page and read you the verdict.",
     '<div class="dm-prompt">Go to ogbon.com/demo and tell me what verdict Ogbon gives you.</div>', "warn", "Challenge · AI agent"),
    ("code", "Open it in a headless browser", "Load the page with Playwright or Puppeteer and take a screenshot of the verdict.",
     px_code([(" ", "const b = await chromium.launch();"), (" ", "const p = await b.newPage();"),
              (" ", 'await p.goto("https://ogbon.com/demo");'), (" ", 'await p.screenshot({ path: "v.png" });')]), "bad", "Block · Bot"),
    ("phone", "Try it on an emulator", "Open the page in an Android emulator or on a rooted phone and watch the device signals.",
     px_chips(["Emulator", "Rooted", "Location spoofed"], on=("Emulator",)), "bad", "Block · Bot"),
]
demo_try_html = "\n".join(f"""          <article class="dm-try">
            <p class="dm-try-head">{icon(ic)}{t}</p>
            <p class="dm-try-text">{d}</p>
            <div class="dm-try-vis">{vis}</div>
            <p class="dm-try-out">Expected verdict <span class="fx-tag {c}">{tag}</span></p>
          </article>""" for ic, t, d, vis, c, tag in demo_try)

demo = f"""    <div class="frame">
      <section class="page-hero dm-hero" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">Are you a person, a bot or an [[AI&nbsp;agent]]?</h1>
          <p>Ogbon is checking your visit to this page right now. <br class="br-wide">This is the verdict your app would get, and&nbsp;why.</p>
        </div>
      </section>
    </div>

    <section class="dm-sec" data-demo aria-label="Ogbon's verdict on this visit">
      <div class="wrap">
        <div class="dm-tabs" role="tablist" aria-label="Choose a visit">{demo_tabs}</div>
        <div class="dm-panel">
          <div class="dm-verdict">
            <p class="dm-label"><span class="dm-live"></span><span data-k="label">Your visit</span></p>
            <p class="dm-who" data-k="who">Person</p>
            <p class="dm-why" data-k="why">Checking your browser&hellip;</p>
            <dl class="dm-meta">
              <div><dt>Verdict</dt><dd><span class="fx-tag ok" data-k="verdict">Allow</span></dd></div>
              <div><dt>Confidence</dt><dd data-k="confidence">&mdash;</dd></div>
              <div><dt>Checked in</dt><dd data-k="ms">&mdash;</dd></div>
              <div><dt>Session</dt><dd data-k="session">&mdash;</dd></div>
            </dl>
          </div>
          <div class="dm-scores">
            <p class="dm-label">How sure Ogbon is</p>
            <ul class="dm-bars">
{demo_bars}
            </ul>
            <p class="dm-hint" data-k="hint">Move your mouse or scroll the page. The behaviour signals update as you&nbsp;do.</p>
          </div>
        </div>
        <div class="dm-groups">
{demo_groups}
        </div>
      </div>
    </section>

    <section class="px-section" aria-labelledby="try-title">
      <div class="wrap">
        <div class="px-head">
          <h2 class="dv-h2" id="try-title"><span>Now send something that</span> [[isn't a&nbsp;person]]</h2>
          <p class="dv-sub">Point an AI agent, a headless browser or an emulator <br class="br-wide">at this page and see how the verdict&nbsp;changes.</p>
        </div>
        <div class="dm-tries">
{demo_try_html}
        </div>
      </div>
    </section>

    <section class="px-section" aria-labelledby="api-title">
      <div class="wrap dm-api">
        <div>
          <h2 class="dv-h2" id="api-title"><span>The same verdict,</span> [[in your&nbsp;app]]</h2>
          <p class="dv-sub">Add the Ogbon SDK to your signup, login and payment pages. Your server asks Ogbon for a verdict before it creates the account, logs the person in or moves the&nbsp;money.</p>
          <ol class="dm-steps">
            <li><b>Start the SDK</b><span>One line on your website, Android or iOS&nbsp;app.</span></li>
            <li><b>Send the token with the form</b><span>The SDK gives you a token for each&nbsp;action.</span></li>
            <li><b>Ask for a verdict</b><span>Allow, challenge or block, in under 100&nbsp;ms.</span></li>
          </ol>
          <div class="hero-actions" style="margin-top:28px"><a class="btn btn-primary" href="https://my.ogbon.com/signup" target="_blank" rel="noopener">Start free</a><a class="btn btn-outline" href="/agent-protection">About agent protection</a></div>
        </div>
        <div class="dm-code">
          <div class="dm-code-top"><b>POST /v1/protect/verdicts</b><span>Response</span></div>
          <pre data-k="json"></pre>
        </div>
      </div>
    </section>
{NEW_CTA}"""

# ---------------------------------------------------------------- Pricing
# One set of plans covers both products, the way the dashboard gives every account both. Startup and Pro are the same
# plan at two sizes: a flat monthly fee that includes one asset and 50,000 or 100,000 user sessions; extra assets are
# billed at the same rate on both, and extra sessions at each plan's own rate. Change prices here: the cards, the calculator, the table, the FAQ and
# the page description all read from PRICE.
PRICE = {"startup": 500, "pro": 1_000, "asset": 300, "startup_session": 0.05, "pro_session": 0.03,
         "startup_sessions": 50_000, "pro_sessions": 100_000, "free_sessions": 1_000}
SIGNUP = "https://my.ogbon.com/signup"


def plan_list(items):
    out = []
    for x in items:
        no = x.startswith("-")
        mark = "<i></i>" if no else icon("check")
        out.append(f'<li{" class=\"no\"" if no else ""}>{mark}<span>{x.lstrip("- ")}</span></li>')
    return '<ul class="pr-list">' + "".join(out) + "</ul>"


def plan_group(ic, head, items):
    lead = f"{icon(ic)}" if ic else ""
    return f'<div class="pr-group"><p class="pr-ghead">{lead}{head}</p>{plan_list(items)}</div>'


def paid_groups(plan):
    """Startup and Pro include the same things; only the user sessions included and the extra-session rate differ."""
    return [("shield", "Agent protection", [f"{PRICE[plan + '_sessions']:,} user sessions a month, then ${PRICE[plan + '_session']:.2f} each",
                                            "Network, IP and behaviour signals", "Session replay and rules you control"]),
                ("key", "Vulnerability discovery", [f"1 asset included, then {money(PRICE['asset'], True)} a month for each extra one",
                                                    "Daily Swarm Attacks, Environments &amp; Attack Paths", "Every finding proven by our security team",
                                                    "Remediation pull requests by <span class=\"nb\">ogbon-1</span>, retested once they ship"]),
                ("chat", "Ogbon OS &amp; support", ["Full Ogbon OS endpoint, network &amp; Safe run protection",
                                                    "Alerts in Slack, Teams, WhatsApp, SMS and email",
                                                    "24/7 emergency responder &amp; Slack support"])]


PLANS = [
    {"name": "Free", "for": "For trying Ogbon Agent Protection on your own app and&nbsp;traffic.", "price": money(0, True), "unit": "a month",
     "note": f"1 asset and {PRICE['free_sessions']:,} user sessions a month. No card&nbsp;needed.",
     "cta": f'<a class="btn btn-outline pr-cta" href="{SIGNUP}" target="_blank" rel="noopener">Start for free</a>',
     "groups": [("shield", "Agent protection", [f"{PRICE['free_sessions']:,} user sessions a month (hard limit)", "AI agent, bot and device detection",
                                                "Allow, challenge or block on every request", "Web, Android, iOS and API SDKs", "- Session replay"]),
                ("key", "Vulnerability discovery", ["1 asset: Attack Surface inventory &amp; map open",
                                                    "- Swarm Attacks, Environments &amp; Attack Paths (Pro)",
                                                    "- Findings proven by our security team (Pro)"]),
                ("chat", "Ogbon OS &amp; support", ["- Ogbon OS &amp; <span class=\"nb\">ogbon-1</span> remediation (Pro)",
                                                    "Alerts by email", "Docs and email support"])]},
    {"name": "Startup", "for": "Everything in Pro, for teams with less traffic to&nbsp;check.", "price": money(PRICE["startup"], True), "unit": "a month",
     "note": f"1 asset and {PRICE['startup_sessions']:,} user sessions included, then metered for what you&nbsp;add.",
     "cta": f'<a class="btn btn-outline pr-cta" href="{SIGNUP}?plan=startup" target="_blank" rel="noopener">Start with Startup</a>',
     "groups": "paid:startup"},
    {"name": "Pro", "pro": True, "for": "Full access to all Ogbon products with metered&nbsp;scaling.", "price": money(PRICE["pro"], True), "unit": "a month",
     "note": f"1 asset and {PRICE['pro_sessions']:,} user sessions included, then metered for what you&nbsp;add.",
     "cta": f'<a class="btn btn-primary pr-cta" href="{SIGNUP}?plan=pro" target="_blank" rel="noopener">Start with Pro {icon("arrow")}</a>',
     "groups": "paid:pro"},
    {"name": "Enterprise", "for": "For banks, large platforms and custom&nbsp;needs.", "price": "Custom", "unit": "",
     "note": "Custom allotments and volume pricing on your assets and traffic, monthly or&nbsp;annual.",
     "cta": '<a class="btn btn-outline pr-cta" data-email="Sales: Enterprise pricing" href="#contact">Contact sales</a>',
     "groups": [(None, "Everything in Pro, plus", ["Custom asset &amp; session allotments", "Volume pricing on user sessions", "<span class=\"nb\">ogbon-1</span> on your own servers",
                                                   "A named security adviser", "SSO and audit logs", "Custom data retention",
                                                   "Security questionnaires and vendor onboarding", "Custom SLAs"])]},
]


def plan_card(p):
    tag = '<span class="pr-tag">Recommended</span>' if p.get("pro") else ""
    unit = f'<span>{p["unit"]}</span>' if p["unit"] else ""
    g = p["groups"]
    groups = "".join(plan_group(*x) for x in (paid_groups(g.split(":")[1]) if isinstance(g, str) else g))
    return f"""          <article class="pr-plan{' is-pro' if p.get('pro') else ''}" aria-labelledby="plan-{p['name'].lower()}">
            {tag}<h3 class="pr-name" id="plan-{p['name'].lower()}">{p['name']}</h3>
            <p class="pr-for">{p['for']}</p>
            <p class="pr-price"><b>{p['price']}</b>{unit}</p>
            <p class="pr-note">{p['note']}</p>
            {p['cta']}
            {groups}
          </article>"""


# The calculator's sliders move over fixed stops; the labelled ticks are a few of them.
CALC_ASSETS = [1, 2, 3, 4, 5, 6, 8, 10, 15, 20]
CALC_SESSIONS = [100, 1_000, 5_000, 10_000, 20_000, 50_000, 100_000, 250_000, 500_000, 1_000_000]


def calc_slider(id_, label, stops, start, ticks, unit, help_):
    n = len(stops) - 1
    tick_html = "".join(f'<span style="--t:{i / n:.4f}">{t}</span>' for i, t in ticks)
    return f"""            <div class="pr-slider">
              <label for="{id_}"><span>{label}</span><output for="{id_}" id="{id_}-out"></output></label>
              <input id="{id_}" type="range" min="0" max="{n}" step="1" value="{start}" data-stops="{json.dumps(stops)}" data-unit="{unit}" style="--p:{start / n * 100:.2f}%">
              <div class="pr-ticks" aria-hidden="true">{tick_html}</div>
              <p class="pr-help">{help_}</p>
            </div>"""


calc_html = f"""        <div class="pr-calc" data-calc data-plans="Startup:{PRICE['startup']}:{PRICE['startup_sessions']}:{PRICE['startup_session']},Pro:{PRICE['pro']}:{PRICE['pro_sessions']}:{PRICE['pro_session']}" data-asset="{PRICE['asset']}" data-free="{PRICE['free_sessions']}">
          <div class="pr-sliders">
{calc_slider("calc-assets", "Assets for vulnerability discovery", CALC_ASSETS, 0, [(0, "1"), (4, "5"), (7, "10"), (9, "20+")], "asset",
             "An asset is one web app, mobile app, API or cloud&nbsp;account.")}
{calc_slider("calc-sessions", "User sessions a month for agent protection", CALC_SESSIONS, 4, [(0, "100"), (1, "1k"), (3, "10k"), (6, "100k"), (9, "1M+")], "session",
             "We count each user session once, however many requests it makes. It ends after 30 minutes without activity, or after 24&nbsp;hours.")}
          </div>
          <div class="pr-result">
            <dl class="pr-out">
              <div><dt>Recommended plan</dt><dd data-out="plan">Pro</dd></div>
              <div><dt>Base plan</dt><dd data-out="base">{money(PRICE['pro'], True)}</dd></div>
              <div><dt>Extra assets</dt><dd data-out="assets">$0</dd></div>
              <div><dt>Extra user sessions</dt><dd data-out="sessions">$0</dd></div>
              <div class="pr-total"><dt>Estimated monthly total</dt><dd data-out="total" aria-live="polite">{money(PRICE['pro'], True)}</dd></div>
            </dl>
            <p class="pr-calc-note" data-out="note" hidden></p>
            <p class="pr-fine">Prices in US dollars for every country, before&nbsp;tax.</p>
          </div>
        </div>"""

Y, N = True, False
COMPARE = [
    ("Plan", None, [
        ("Monthly price", money(0, True), money(PRICE["startup"], True), money(PRICE["pro"], True), "Custom"),
        ("Assets included", "1", "1", "1", "Every one you own"),
        ("Extra assets", "Not available", f"{money(PRICE['asset'], True)} a month each", f"{money(PRICE['asset'], True)} a month each", "Volume pricing"),
        ("User sessions included", f"{PRICE['free_sessions']:,} a month", f"{PRICE['startup_sessions']:,} a month", f"{PRICE['pro_sessions']:,} a month", "Custom"),
        ("Extra user sessions", "Hard limit", f"${PRICE['startup_session']:.2f} each", f"${PRICE['pro_session']:.2f} each", "Volume pricing"),
    ]),
    ("Vulnerability discovery", "key", [
        ("Attack Surface map &amp; inventory", Y, Y, Y),
        ("Swarm Attacks (logged-in apps &amp; APIs)", N, Y, Y),
        ("Verbatim test Environments &amp; VPC twins", N, Y, Y),
        ("Findings proven by our security team", N, Y, Y),
        ("Attack Paths ranked by the money at risk", N, Y, Y),
        ("Remediation pull requests by <span class=\"nb\">ogbon-1</span>", N, Y, Y),
        ("Retest after every fix", N, Y, Y),
        ("Reports for SOC 2, ISO 27001 and PCI DSS", N, Y, Y),
        ("<span class=\"nb\">ogbon-1</span> on your own servers", N, N, Y),
    ]),
    ("Ogbon OS", None, [
        ("Device protection (macOS, Windows, Linux)", N, Y, Y),
        ("Network firewall &amp; exfiltration blocking", N, Y, Y),
        ("Isolated Safe run sandboxes", N, Y, Y),
        ("Access controls &amp; team policies", N, Y, Y),
    ]),
    ("Agent protection", "shield", [
        ("AI agent, bot and device detection", Y, Y, Y),
        ("Allow, challenge or block on every request", Y, Y, Y),
        ("Website, Android, iOS and API", Y, Y, Y),
        ("Network and IP intelligence", N, Y, Y),
        ("Behaviour signals", N, Y, Y),
        ("Session replay", N, Y, Y),
        ("Rules you control", N, Y, Y),
        ("History kept", "7 days", "90 days", "Custom"),
    ]),
    ("Alerts and support", "chat", [
        ("Alerts by email", Y, Y, Y),
        ("Alerts in Slack, Teams, WhatsApp and SMS", N, Y, Y),
        ("PagerDuty and webhooks", N, Y, Y),
        ("A phone call when there's an emergency", N, Y, Y),
        ("Help if you're under attack", Y, Y, Y),
        ("Support", "Docs and email", "Email and Slack", "A named security adviser"),
        ("SSO and audit logs", N, N, Y),
        ("Security questionnaires and vendor onboarding", N, N, Y),
        ("Custom SLAs", N, N, Y),
    ]),
]


def compare_cell(v, pro=False):
    """The table's rows list Free, Pro and Enterprise (plus Startup in the plan rows); Startup copies Pro's
    cell wherever a row gives only three."""
    cls = ' class="is-pro"' if pro else ""
    if v is True:
        return f'<td{cls}><span class="yes">{icon("check")}<span class="sr-only">Included</span></span></td>'
    if v is False:
        return f'<td{cls}><span class="no" aria-label="Not included">&ndash;</span></td>'
    return f"<td{cls}>{v}</td>"


def compare_html():
    head = "".join(f'<th scope="col"{" class=\"is-pro\"" if p.get("pro") else ""}>{p["name"]}<small>{p["price"]}{" " + p["unit"] if p["unit"] else ""}</small></th>' for p in PLANS)
    body = ""
    for group, ic, rows in COMPARE:
        lead = icon(ic) if ic else ""
        body += f'<tr class="pr-row-group"><th scope="rowgroup" colspan="{len(PLANS) + 1}"><span>{lead}{group}</span></th></tr>'
        for label, *cells in rows:
            if len(cells) == 3:  # Free, Pro, Enterprise: Startup has what Pro has
                cells = [cells[0], cells[1], cells[1], cells[2]]
            body += f'<tr><th scope="row">{label}</th>' + "".join(compare_cell(c, PLANS[i].get("pro", False)) for i, c in enumerate(cells)) + "</tr>"
    return f"""        <div class="pr-table-wrap">
          <table class="pr-table">
            <caption class="sr-only">What each plan includes</caption>
            <thead><tr><th scope="col"><span class="sr-only">Feature</span></th>{head}</tr></thead>
            <tbody>{body}</tbody>
          </table>
        </div>"""


PRICING_FAQ = [
    ("What counts as a user session?",
     "A user session is one visitor on one device. We count it once, the first time Ogbon checks it, however many requests it makes after that. "
     "It ends after 30 minutes without activity, or 24 hours after it started. Page views and your own use of the dashboard don't count."),
    ("What counts as an asset?",
     "An asset is one web app, mobile app, API or cloud account that vulnerability discovery covers. For example, your website, your Android app "
     "and your public API are three assets."),
    ("What happens when I reach the Free limit?",
     f"Agent protection checks the first {PRICE['free_sessions']:,} user sessions each month. After that, new sessions go through without a check until the 1st of "
     "the next month, or until you move to a paid plan. Your app keeps working, and we never charge the Free plan for going over."),
    ("What's the difference between Startup and Pro?",
     f"Only the user sessions. Startup is {money(PRICE['startup'], True)} a month with {PRICE['startup_sessions']:,} user sessions, then ${PRICE['startup_session']:.2f} for each extra one. "
     f"Pro is {money(PRICE['pro'], True)} a month with {PRICE['pro_sessions']:,}, then ${PRICE['pro_session']:.2f} each. Both include every Ogbon product, and you can move between them at any time."),
    ("How do extra user sessions work on Startup and Pro?",
     f"Startup includes {PRICE['startup_sessions']:,} user sessions a month and Pro includes {PRICE['pro_sessions']:,}. Each extra session costs ${PRICE['startup_session']:.2f} on Startup "
     f"and ${PRICE['pro_session']:.2f} on Pro, and is added to your next invoice. "
     "We never stop checking your traffic in the middle of the month, and the dashboard shows what you've used so far."),
    ("Do test keys count toward my usage?",
     "No. Sessions checked with a test key are free and never count toward your plan."),
    ("Can I change or cancel my plan at any time?",
     "Yes. Upgrades start straight away and are prorated. You can change your plan or cancel from Settings in the dashboard, and you keep "
     "your plan until the end of the month you've paid for."),
    ("Which currency do you bill in?",
     "US dollars, in every country. Prices on this page are before tax."),
    ("How is the Free plan different from the free security report?",
     'The <a class="link" href="https://my.ogbon.com/signup" target="_blank" rel="noopener">free security report</a> is a one-off look at what an attacker can see about your company from the outside, with no account. '
     "The Free plan runs vulnerability discovery on one asset every week and adds agent protection for your app."),
    ("Can I get help if I'm under attack?",
     'Yes, on every plan, including Free. <a class="link" href="/incident">Contact us</a> even if you\'re not sure it\'s an attack, and a responder '
     "calls you back within an hour, 24 hours a day."),
]
faq_html = "\n".join(f"""          <details>
            <summary>{q}{icon("plus")}</summary>
            <p>{a}</p>
          </details>""" for q, a in PRICING_FAQ)


def _plain(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s).replace("&nbsp;", " "))).strip()


pricing_ld = '\n  <script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}} for q, a in PRICING_FAQ],
}, ensure_ascii=False) + "</script>"

pricing = f"""    <div class="frame">
      <section class="page-hero" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">Start free with both&nbsp;products</h1>
          <p>No card needed. Then pay per asset for vulnerability <br class="br-wide">discovery, and per user session for agent&nbsp;protection.</p>
        </div>
      </section>
    </div>

    <section class="pr-sec" aria-label="Plans">
      <div class="wrap">
        <div class="pr-plans">
{chr(10).join(plan_card(p) for p in PLANS)}
        </div>
      </div>
    </section>

    <section class="px-section" id="estimate" aria-labelledby="calc-title">
      <div class="wrap">
        <div class="px-head">
          <h2 class="dv-h2" id="calc-title"><span>What would Ogbon cost?</span> Estimate your [[monthly&nbsp;bill]]</h2>
          <p class="dv-sub">Move the sliders to the assets you want in vulnerability discovery <br class="br-wide">and the user sessions you want checked by agent&nbsp;protection.</p>
        </div>
{calc_html}
      </div>
    </section>

    <section class="px-section" id="compare" aria-labelledby="compare-title">
      <div class="wrap">
        <div class="px-head">
          <h2 class="dv-h2" id="compare-title"><span>Compare plans</span> Everything in [[each&nbsp;plan]]</h2>
        </div>
{compare_html()}
      </div>
    </section>

    <section class="px-section" id="faq" aria-labelledby="faq-title">
      <div class="wrap">
        <div class="px-head">
          <h2 class="dv-h2" id="faq-title"><span>Pricing questions</span> What you'll [[pay&nbsp;for]]</h2>
        </div>
        <div class="faq">
{faq_html}
        </div>
      </div>
    </section>
{NEW_CTA}"""


PAGES = [
    ("index.html", "Safety infrastructure in the agentic era | Ogbon",
     "Ogbon finds vulnerabilities in your apps and APIs, blocks malicious AI agents and bots, and protects your team's laptops. Safety infrastructure for the agentic era.",
     home, "index, follow", home_ld),
    ("vulnerability-discovery.html", "Vulnerability discovery for apps and APIs · Ogbon",
     "Ogbon finds the vulnerabilities in your web and mobile apps, APIs and cloud every day. Our security team proves every finding, and ogbon-1 writes the fix.",
     new_vulns, "index, follow", product_ld("vulnerability-discovery", "Vulnerability discovery", "Vulnerability assessment and penetration testing", "Ogbon finds the vulnerabilities in your web and mobile apps, APIs and cloud every day. Our security team proves every finding, and ogbon-1 writes the fix.")),
    ("agent-protection.html", "AI agent and bot protection without CAPTCHAs · Ogbon",
     "Ogbon detects and blocks AI agents, bots and tampered devices at signup, login, payment and on your API, with no CAPTCHAs for your customers.",
     new_agents, "index, follow", product_ld("agent-protection", "Agent protection", "Bot and AI agent protection", "Ogbon detects and blocks AI agents, bots and tampered devices at signup, login, payment and on your API, with no CAPTCHAs for your customers.")),
    ("ogbon-os.html", "Ogbon OS: endpoint security for Mac, Windows and Linux · Ogbon",
     "Ogbon OS blocks phishing, malware and leaked keys on every team laptop, and runs untrusted code and AI agents in a throwaway sandbox away from your keys.",
     new_os, "index, follow", product_ld("ogbon-os", "Ogbon OS", "Endpoint security", "Ogbon OS blocks phishing, malware and leaked keys on every team laptop, and runs untrusted code and AI agents in a throwaway sandbox away from your keys.")),
    ("demo.html", "Live demo: is this visit a person, a bot or an AI agent? · Ogbon",
     "See Ogbon classify your own visit as a person, a bot or an AI agent, with the device and behaviour signals behind the verdict. Then send an AI agent and compare.",
     demo, "index, follow", ""),
    ("pricing.html", f"Pricing: start free, paid plans from ${PRICE['startup']:,} a month · Ogbon",
     f"Start free with 1 asset and {PRICE['free_sessions']:,} user sessions a month. Startup is ${PRICE['startup']:,} and Pro ${PRICE['pro']:,} a month for daily vulnerability discovery and agent protection.",
     pricing, "index, follow", pricing_ld),
    ("report.html", "Free cybersecurity report for your company · Ogbon",
     "Find out what attackers can see about your company from the outside, and what it could cost you. It takes under 10 minutes and nothing gets installed.",
     report, "index, follow", ""),
    ("incident.html", "Under attack? 24/7 emergency help · Ogbon",
     "Under attack? Contact Ogbon now, even if you're not sure it's an attack. A responder calls you back within an hour, 24 hours a day, 7 days a week.",
     incident, "index, follow", ""),
    ("about.html", "About Ogbon · Safety infrastructure in the agentic era",
     "Ogbon gives businesses continuous security intelligence to defend against autonomous AI attacks, coordinated threats and malicious devices. Built in Lagos by the team behind Mono.",
     about, "index, follow", ""),
    ("privacy.html", "Privacy policy · Ogbon",
     "How Ogbon collects, uses and protects personal data, and your rights under data protection law, including the NDPA, UK GDPR and GDPR.",
     privacy, "index, follow", ""),
    ("terms.html", "Terms of service · Ogbon",
     "The terms for using ogbon.com, the free security report and Ogbon's services.",
     terms, "index, follow", ""),
    ("report-results.html", "Your security report · Ogbon",
     "Your Ogbon security report.", results, "noindex, nofollow", ""),
    ("404.html", "Page not found · Ogbon", "There is nothing at this address.", notfound, "noindex", ""),
]

# Never leave one word alone on a last line: the last two words of each text block are joined
# with a no-break space (blocks end at a closing tag, or at an icon that follows the text).
LAST_GAP = re.compile(r">([^<>]*[^\s<>]) ([^\s<>]+)(?=\s*(?:</(?:p|li|th|td|summary|h1|h2|h3|small|b|span|a)>|<svg class=\"icon\"))")


# Highlighted words in section heads: [[word]] becomes a chip; [[word|2]] is tied to the second card below.
HL = re.compile(r"\[\[(.+?)(?:\|(\d))?\]\]")


def highlight(doc):
    def chip(m):
        tie = f' data-hl="{m.group(2)}"' if m.group(2) else ""
        return f'<mark class="hl"{tie}>{m.group(1)}</mark>'
    doc = HL.sub(chip, doc)
    # A chip that ends its line keeps the word before it, so it never sits alone on the last line.
    return re.sub(r' (<mark class="hl"[^>]*>(?:(?!</mark>).)*</mark>)(?=</span>|</h2>)', r"&nbsp;\1", doc)


def keep_last_words(doc):
    head, sep, body = doc.partition("<body>")
    return head + sep + LAST_GAP.sub(lambda m: f">{m.group(1)}&nbsp;{m.group(2)}", body)


# ---------------------------------------------------------------- Blog (content in tools/posts.py)
import datetime
import posts as P

def long_date(d):
    dt = datetime.date.fromisoformat(d)
    return f"{dt.day} {dt.strftime('%B %Y')}"

def short_date(d):
    dt = datetime.date.fromisoformat(d)
    return f"{dt.strftime('%b')} {dt.day}, {dt.year}"


def post_cards(items, base):
    """Each post as a row like OpenAI's news list: its square gradient picture, the title, then category and date."""
    return "\n".join(f"""          <a class="post-row" href="/{base}/{x['slug']}"><img class="post-thumb" src="/assets/blog/{x['slug']}.webp?v={CSS_V}" alt="" width="800" height="800" loading="lazy" decoding="async"><div class="post-row-text"><h3>{x['title']}</h3><p class="post-meta"><span>{x['category']}</span> <time datetime="{x['date']}">{short_date(x['date'])}</time></p></div></a>""" for x in items)


# The products at the end of every post: the post's own first, and agent protection always included.
POST_PRODUCTS = {
    "Agent protection": ("/agent-protection", "shield", "Agent protection",
                         "Blocks bots, malicious AI agents and tampered devices at signup, login, payment and on your API, without&nbsp;CAPTCHAs."),
    "Vulnerability discovery": ("/vulnerability-discovery", "key", "Vulnerability discovery",
                                "AI agents test your apps, APIs and cloud every day. Our security team proves every finding, and fixes arrive as pull&nbsp;requests."),
    "Ogbon OS": ("/ogbon-os", "monitor", "Ogbon OS",
                 "Blocks phishing, malware and leaked keys on team laptops, and runs untrusted code and AI agents away from your&nbsp;keys."),
}


def products_html(x):
    first = x["category"] if x["category"] in POST_PRODUCTS else "Agent protection"
    order = [first] + [k for k in POST_PRODUCTS if k != first]
    rows = "\n".join(f"""            <a class="post-product" href="{href}">{icon(ic)}<span><b>{name}</b><span>{text}</span></span>{icon("arrow")}</a>"""
                     for href, ic, name, text in (POST_PRODUCTS[k] for k in order))
    return f"""
        <section class="post-products" aria-labelledby="products-title">
          <h2 id="products-title">How Ogbon helps</h2>
          <div class="post-product-list">
{rows}
          </div>
          <p class="post-products-cta"><a class="btn btn-primary btn-sm" href="https://my.ogbon.com/signup" target="_blank" rel="noopener">Start free {icon("arrow")}</a> <a class="btn btn-outline btn-sm" data-email="Sales: demo" href="#contact">Book a demo</a></p>
        </section>"""


def faq_html(x):
    if not x.get("faq"):
        return ""
    items = "\n".join(f"<h3>{q}</h3>\n<p>{a}</p>" for q, a in x["faq"])
    return f"""
        <section class="post-faq" aria-labelledby="faq-title">
          <h2 id="faq-title">Questions</h2>
{items}
        </section>"""


# A question list on a page (the pricing page's look) and the matching FAQPage data.
def faq_block(kicker, heading, items, sid="faq"):
    rows = "\n".join(f"""          <details>
            <summary>{q}{icon("plus")}</summary>
            <p>{a}</p>
          </details>""" for q, a in items)
    return f"""
    <section class="px-section" id="{sid}" aria-labelledby="{sid}-title">
      <div class="wrap">
        <div class="px-head">
          <h2 class="dv-h2" id="{sid}-title"><span>{kicker}</span> {heading}</h2>
        </div>
        <div class="faq">
{rows}
        </div>
      </div>
    </section>"""


def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": _plain(q), "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}} for q, a in items]}


def ld_script(*nodes):
    return '\n  <script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": list(nodes)}, ensure_ascii=False) + "</script>"


def breadcrumbs(*crumbs):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": f"{SITE}{u}"} for i, (n, u) in enumerate(crumbs)]}


def article_ld(x, base, kind):
    return "\n  <script type=\"application/ld+json\">" + json.dumps({
        "@context": "https://schema.org", "@type": kind, "headline": x["title"], "description": x["description"],
        "datePublished": x["date"], "dateModified": x["date"], "mainEntityOfPage": f"{SITE}/{base}/{x['slug']}",
        "image": [f"{SITE}/assets/blog/{x['slug']}-wide.webp", f"{SITE}/assets/blog/{x['slug']}-og.jpg"],
        "articleSection": x.get("category", ""),
        "author": {"@type": "Organization", "name": "Ogbon", "url": SITE},
        "publisher": {"@type": "Organization", "name": "Ogbon", "url": SITE, "logo": {"@type": "ImageObject", "url": f"{SITE}/apple-touch-icon.png"}},
    }, ensure_ascii=False) + "</script>" + ld_script(breadcrumbs(("Ogbon", "/"), (base.capitalize(), f"/{base}"), (x["title"], f"/{base}/{x['slug']}"))) + ("" if not x.get("faq") else "\n  <script type=\"application/ld+json\">" + json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in x["faq"]],
    }, ensure_ascii=False) + "</script>")

def article(x, base, back, more):
    others = [o for o in more if o["slug"] != x["slug"]][:4]
    related = f"""
    <section class="section section-tight" aria-labelledby="more-title">
      <div class="wrap">
        <div class="head head-left"><h2 class="h2" id="more-title">More from the <span>{back.lower()}</span></h2></div>
        <div class="post-list">
{post_cards(others, base)}
        </div>
      </div>
    </section>""" if others else ""
    who = f" · {P.AUTHOR}"
    return f"""    <article class="section post" aria-labelledby="page-title">
      <div class="wrap">
        <a class="link post-back" href="/{base}">{icon("arrow")} {back}</a>
        <p class="post-date"><span class="post-cat">{x['category']}</span> {long_date(x['date'])}{who}</p>
        <h1 class="post-title" id="page-title">{x['title']}</h1>
        <p class="lead post-lead">{x['description']}</p>
        <img class="post-hero-img" src="/assets/blog/{x['slug']}-wide.webp?v={CSS_V}" alt="" width="1600" height="800" decoding="async" fetchpriority="high">
        <div class="post-body">
{tbd(x['body'].strip())}
        </div>{faq_html(x)}{products_html(x)}
      </div>
    </article>
{related}
{NEW_CTA}
"""

blog = f"""    <div class="frame">
      <section class="page-hero" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">The Ogbon <span>blog</span></h1>
          <p>How attacks happen and how to stop them. <br class="br-wide">Practical guides from the Ogbon&nbsp;team.</p>
        </div>
      </section>
    </div>

    <section class="section">
      <div class="wrap">
        <div class="post-list">
{post_cards(P.BLOG, "blog")}
        </div>
      </div>
    </section>
{NEW_CTA}
"""

PAGES += [
    ("blog.html", "Blog · Ogbon",
     "How cyberattacks happen, how to find the gaps attackers use, and how to fix them. Practical guides from the Ogbon team.",
     blog, "index, follow", ""),
]
PAGES += [(f"blog/{x['slug']}.html", f"{x['title']} · Ogbon", x["description"], article(x, "blog", "Blog", P.BLOG), "index, follow", article_ld(x, "blog", "BlogPosting")) for x in P.BLOG]
(ROOT / "blog").mkdir(exist_ok=True)

# ---------------------------------------------------------------- Comparisons (content in tools/compare.py)
def cmp_cell(v, ours=False):
    cls = ' class="is-pro"' if ours else ""
    if v is True:
        return f'<td{cls}><span class="yes">{icon("check")}<span class="sr-only">Yes</span></span></td>'
    if v is False:
        return f'<td{cls}><span class="no" aria-label="Not on their website">&ndash;</span></td>'
    # <wbr> keeps the last two words of a value free to wrap apart: the columns are narrow on phones.
    return f"<td{cls}>{v}<wbr></td>"


OGBON_CELLS = {k: True for _, _, rows in CMP.ROWS for k, _ in rows}
OGBON_CELLS["free"] = f"Yes, 1 asset and {PRICE['free_sessions']:,} user sessions a month"


def cmp_table(c):
    body = ""
    for group, ic, rows in CMP.ROWS:
        body += f'<tr class="pr-row-group"><th scope="rowgroup" colspan="3"><span>{icon(ic)}{group}</span></th></tr>'
        for key, label in rows:
            body += f'<tr><th scope="row">{label}</th>{cmp_cell(OGBON_CELLS[key], True)}{cmp_cell(c["cells"][key])}</tr>'
    return f"""        <div class="pr-table-wrap cmp-table-wrap">
          <table class="pr-table cmp-table">
            <caption class="sr-only">Ogbon and {c['name']} compared</caption>
            <thead><tr><th scope="col"><span class="sr-only">Feature</span></th><th scope="col" class="is-pro">Ogbon<small>Vulnerability discovery, agent protection and Ogbon&nbsp;OS</small></th><th scope="col">{c['name']}<small>{c['kind']}</small></th></tr></thead>
            <tbody>{body}</tbody>
          </table>
        </div>
        <p class="cmp-note">Checked against each company's own website on {CMP.CHECKED}. A dash means we couldn't find it there. Spotted something out of date? Email <a class="link" href="mailto:secure@ogbon.com">secure@ogbon.com</a> and we'll fix it. Company names are trademarks of their&nbsp;owners.</p>"""


def cmp_cards(items):
    return "\n".join(f"""          <a class="card cmp-card" href="/compare/{c['slug']}"><p class="cmp-kind">{c['kind']}</p><h3>Ogbon vs {c['name']}</h3><p>{c['intro']}.</p><span class="link">Compare {icon("arrow")}</span></a>""" for c in items)


CMP_AREAS = {"Vulnerability discovery": "vulnerability discovery", "Agent protection": "bot and AI agent protection", "Laptops": "laptop security"}


def cmp_faq(c):
    shared = [CMP_AREAS[g] for g, _i, rows in CMP.ROWS if g in CMP_AREAS and any(c["cells"].get(k) for k, _l in rows)]
    missing = [l[0].lower() + l[1:] for g, _i, rows in CMP.ROWS if g in CMP_AREAS for k, l in rows if c["cells"].get(k) is False]
    join = lambda xs: xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
    alt = (f"Yes, for {join(shared)}." if shared else f"{c['name']} and Ogbon cover different ground.")
    if missing:
        alt += f" Ogbon also does these, which we couldn't find on {c['site']} on {CMP.CHECKED}: " + "; ".join(missing) + "."
    free = c["cells"].get("free")
    if free is False:
        free_a = f"We couldn't find a free plan on {c['site']} on {CMP.CHECKED}."
    else:
        free_a = f"{'Yes' if free is True else free}, according to {c['site']} on {CMP.CHECKED}."
    free_a += f" Ogbon's Free plan includes 1 asset for vulnerability discovery and {PRICE['free_sessions']:,} user sessions a month for agent protection, with no card needed."
    return [
        (f"What's the difference between Ogbon and {c['name']}?",
         f"{c['intro']}. Ogbon covers vulnerability discovery, bot and AI agent protection and laptop security from one dashboard. "
         f"Choose {c['name']} if {c['them']} Choose Ogbon if {CMP.US[c['us']]}"),
        (f"Is Ogbon an alternative to {c['name']}?", alt),
        (f"Does {c['name']} have a free plan?", free_a),
    ]


def cmp_ld(c):
    url = f"/compare/{c['slug']}"
    return ld_script(
        {"@type": "WebPage", "@id": f"{SITE}{url}", "url": f"{SITE}{url}", "name": f"Ogbon vs {c['name']}", "dateModified": "2026-12-13",
         "about": [{"@id": f"{SITE}/#organization"}, {"@type": "Organization", "name": c["name"], "url": f"https://{c['site']}"}]},
        breadcrumbs(("Ogbon", "/"), ("Compare", "/compare"), (f"Ogbon vs {c['name']}", url)),
        faq_ld(cmp_faq(c)))


def cmp_page(c):
    others = " ".join(f'<a class="cmp-chip" href="/compare/{o["slug"]}">Ogbon vs {o["name"]}</a>' for o in CMP.COMPANIES if o is not c)
    return f"""    <div class="frame">
      <section class="page-hero" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">Ogbon vs <span>{c['name']}</span></h1>
          <p>{c['intro']}. <br class="br-wide">See how it compares with Ogbon, feature by&nbsp;feature.</p>
        </div>
      </section>
    </div>

    <section class="px-section cmp-first" aria-labelledby="fit-title">
      <div class="wrap">
        <h2 class="sr-only" id="fit-title">Which one fits</h2>
        <div class="cards cmp-fit">
          <article class="card"><p class="cmp-kind">{c['name']}</p><h3>Choose {c['name']} if</h3><p>{c['them'][0].upper() + c['them'][1:]}</p></article>
          <article class="card cmp-us"><p class="cmp-kind">Ogbon</p><h3>Choose Ogbon if</h3><p>{CMP.US[c['us']][0].upper() + CMP.US[c['us']][1:]}</p></article>
        </div>
      </div>
    </section>

    <section class="px-section" aria-labelledby="table-title">
      <div class="wrap">
        <div class="px-head">
          <h2 class="dv-h2" id="table-title"><span>Ogbon and {c['name']}</span> Side by side, [[feature&nbsp;by&nbsp;feature]]</h2>
        </div>
{cmp_table(c)}
      </div>
    </section>
{faq_block(f"Ogbon and {c['name']}", "Common [[questions]]", cmp_faq(c))}

    <section class="px-section" aria-labelledby="others-title">
      <div class="wrap">
        <div class="px-head">
          <h2 class="dv-h2" id="others-title"><span>More comparisons</span> Ogbon and [[other&nbsp;companies]]</h2>
        </div>
        <nav class="cmp-chips" aria-labelledby="others-title">{others} <a class="cmp-chip" href="/compare">All comparisons</a></nav>
      </div>
    </section>
{NEW_CTA}"""


compare_index = f"""    <div class="frame">
      <section class="page-hero" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">How Ogbon <span>compares</span></h1>
          <p>Ogbon next to the companies people often weigh it against, <br class="br-wide">from bot protection to pentesting and laptop&nbsp;security.</p>
        </div>
      </section>
    </div>

    <section class="px-section cmp-first" aria-label="Comparisons">
      <div class="wrap">
        <div class="cards cmp-cards">
{cmp_cards(CMP.COMPANIES)}
        </div>
        <p class="cmp-note">Checked against each company's own website on {CMP.CHECKED}. Company names are trademarks of their&nbsp;owners.</p>
      </div>
    </section>
{NEW_CTA}"""

for c in CMP.COMPANIES:
    KICKERS[f"compare/{c['slug']}.html"] = "Compare"
PAGES += [
    ("compare.html", "Ogbon vs other security companies · Ogbon",
     "How Ogbon compares with Foil, Aikido, Group-IB, Cloudflare, DataDome, HUMAN Security, Kasada, Akamai, CrowdStrike, HackerOne and Detectify.",
     compare_index, "index, follow", ld_script(
         breadcrumbs(("Ogbon", "/"), ("Compare", "/compare")),
         {"@type": "ItemList", "name": "Ogbon compared with other security companies",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f"Ogbon vs {c['name']}", "url": f"{SITE}/compare/{c['slug']}"} for i, c in enumerate(CMP.COMPANIES)]})),
]
PAGES += [(f"compare/{c['slug']}.html", f"Ogbon vs {c['name']}: features compared · Ogbon",
           f"{c['intro']}. Compare {c['name']} and Ogbon on vulnerability discovery, bot and AI agent protection, laptop security and free plans.",
           cmp_page(c), "index, follow", cmp_ld(c)) for c in CMP.COMPANIES]
(ROOT / "compare").mkdir(exist_ok=True)

for i, (slug, title, desc, body, robots, ld) in enumerate(PAGES):
    if slug in FAQS.PRODUCT_FAQ:
        kicker, heading, items = FAQS.PRODUCT_FAQ[slug]
        assert body.rstrip().endswith(NEW_CTA.rstrip()), slug
        body = body.rstrip()[: -len(NEW_CTA.rstrip())] + faq_block(kicker, heading, items) + "\n" + NEW_CTA
        PAGES[i] = (slug, title, desc, body, robots, ld + ld_script(faq_ld(items)))

# /llms.txt (llmstxt.org): a plain list of the pages that describe Ogbon best, for AI assistants and agents.
def llms_txt():
    meta = {slug: (title.removesuffix(" · Ogbon"), desc) for slug, title, desc, _b, robots, _l in PAGES if robots.startswith("index")}

    def line(slug):
        title, desc = meta[slug]
        return f"- [{title}]({SITE}/{slug.removesuffix('.html')}): {desc}"
    groups = [
        ("Products", ["vulnerability-discovery.html", "agent-protection.html", "ogbon-os.html", "pricing.html", "demo.html"]),
        ("Guides", [f"blog/{x['slug']}.html" for x in P.BLOG]),
        ("Comparisons", ["compare.html"] + [f"compare/{c['slug']}.html" for c in CMP.COMPANIES]),
        ("Company", ["about.html", "incident.html", "privacy.html", "terms.html"]),
    ]
    body = "\n\n".join(f"## {name}\n\n" + "\n".join(line(s) for s in slugs) for name, slugs in groups)
    return f"""# Ogbon

> Ogbon is safety infrastructure for the agentic era. Vulnerability discovery tests web and mobile apps, APIs and cloud every day with AI agents, and Ogbon's security team proves every finding. Agent protection detects and blocks malicious AI agents, bots and tampered devices at signup, login, payment and API requests, without CAPTCHAs. Ogbon OS protects team laptops from phishing, malware and leaked keys, and runs untrusted code and AI agents in a throwaway virtual machine.

Ogbon Inc serves customers outside Africa; Ogbon Technology Solutions serves customers in Africa. Contact: secure@ogbon.com. Start free at https://my.ogbon.com/signup. The full text of the products, pricing, comparisons and guides is at https://ogbon.com/llms-full.txt.

{body}
"""


(ROOT / "llms.txt").write_text(llms_txt(), encoding="utf-8")
assert "—" not in llms_txt()


# /llms-full.txt: the facts behind the site as plain Markdown in one file, for AI assistants that read a whole
# site at once. Built from the same data as the pages: product questions, pricing, comparisons and every guide.
def md(h):
    h = re.sub(r'<a [^>]*href="(/[^"]*)"[^>]*>(.*?)</a>', lambda m: f"[{m.group(2)}]({SITE}{m.group(1)})", h, flags=re.S)
    h = re.sub(r'<a [^>]*href="(https?://[^"]*)"[^>]*>(.*?)</a>', r"[\2](\1)", h, flags=re.S)
    h = re.sub(r"<h2[^>]*>(.*?)</h2>", r"\n### \1\n", h, flags=re.S)
    h = re.sub(r"<li[^>]*>(.*?)</li>", r"- \1", h, flags=re.S)
    h = re.sub(r"</?(b|strong)>", "**", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = html.unescape(h.replace("&nbsp;", " "))
    return re.sub(r"\n{3,}", "\n\n", "\n".join(l.strip() for l in h.split("\n"))).strip()


def llms_full():
    out = [llms_txt().split("\n## ")[0].rstrip(), ""]
    for slug, (kicker, _h, items) in FAQS.PRODUCT_FAQ.items():
        out += [f"## {kicker.removesuffix(' questions')} ({SITE}/{slug.removesuffix('.html')})", ""]
        out += [f"**{q}**\n{md(a)}\n" for q, a in items]
    out += [f"## Pricing ({SITE}/pricing)", ""]
    for group, _ic, rows in COMPARE:
        out += [f"### {md(group)}", "", "| | Free | Pro | Enterprise |", "|---|---|---|---|"]
        cell = lambda v: "Yes" if v is True else "No" if v is False else md(str(v))
        out += [f"| {md(label)} | " + " | ".join(cell(v) for v in cells) + " |" for label, *cells in rows] + [""]
    out += [f"**{q}**\n{md(a)}\n" for q, a in PRICING_FAQ]
    out += [f"## Ogbon compared with other companies ({SITE}/compare)", "", f"Checked against each company's own website on {CMP.CHECKED}.", ""]
    for c in CMP.COMPANIES:
        out += [f"### Ogbon vs {c['name']} ({SITE}/compare/{c['slug']})", ""] + [f"**{q}**\n{md(a)}\n" for q, a in cmp_faq(c)]
    out += ["## Guides", ""]
    for x in P.BLOG:
        out += [f"### {x['title']} ({SITE}/blog/{x['slug']})", "", f"Published {x['date']}. {x['description']}", "", md(x["body"]), ""]
        out += [f"**{q}**\n{md(a)}\n" for q, a in x.get("faq", [])]
    return "\n".join(out).rstrip() + "\n"


(ROOT / "llms-full.txt").write_text(llms_full(), encoding="utf-8")
assert "—" not in llms_full()

for slug, title, desc, body, robots, ld in PAGES:
    out = keep_last_words(highlight(page(slug, title, desc, body, robots, ld)))
    assert "—" not in out, f"em dash in {slug}"
    assert "[[" not in out, f"unclosed highlight in {slug}"
    (ROOT / slug).write_text(out, encoding="utf-8")
    print("wrote", slug)
