"""Writes the site's HTML pages from one place, so the head, nav and footer stay the same on
every page. Run from the repo root: python3 tools/pages.py
Placeholders the team still has to fill in are written as [like this] and shown highlighted."""
import html
import json
import sys
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import legal  # noqa: E402
import pixel  # noqa: E402
CSS_V = "20261208-1"
JS_V = "20261208-1"
OG_V = "16"
SITE = "https://ogbon.com"
TAGLINE = "Cybersecurity with insurance built in."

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
# The top bar: menus that open into grouped links, then Pricing. A link with a fourth item gets that class
# (r-africa shows it to visitors in Africa only).
MENUS = {
    "Products": {
        "groups": [
            ("Security", [
                ("/pentesting", "AI pentesting", "Every finding proven by our security team"),
                ("/attack-surface", "Attack surface management", "Every internet-facing asset, scanned daily"),
                ("/active-offense", "Active offense", "Pentesting that never stops"),
                ("/cctv", "CCTV for cyberattacks", "Replay every attack and pentest"),
                ("/ogbon-1", "ogbon-1 security model", "Writes the remediation for your team"),
            ]),
            ("Insurance", [
                ("/cover#refund", "Refund guarantee", "12 months of fees back if an attacker gets in"),
                ("/cover", "Insurance", "Pays for the loss, up to your limit"),
                ("/incident", "Incident response", "A responder on the line within an hour"),
                ("/cbn", "CBN compliance", "Maps to the 2024 framework for banks", "r-africa"),
            ]),
        ],
        "feature": ("/report", "Free security report",
                    "See what attackers can see about your company, and what it could cost you.", "Get your report"),
    },
    "Why Ogbon": {
        "groups": [(None, [
            ("/how-it-works", "How it works", "From your first scan to a verified remediation"),
            ("/#who-we-help", "Who we help", "Companies that hold money or data"),
            ("/cover#claims", "Claims", "Small, clear claims paid the same day"),
        ])],
    },
    "Company": {
        "groups": [(None, [
            ("/about", "About us", "Five years inside 100+ financial institutions"),
            ("/newsroom", "Newsroom", "Announcements, facts and logos"),
            ("mailto:secure@ogbon.com", "Contact", "secure@ogbon.com"),
        ])],
    },
}
NAV = [("menu", "Products"), ("menu", "Why Ogbon"), ("/pricing", "Pricing"), ("menu", "Company")]
FOOTER = [
    ("Security", [("/pentesting", "AI pentesting"), ("/attack-surface", "Attack surface management"), ("/active-offense", "Active offense"), ("/cctv", "CCTV for cyberattacks"),
                  ("/ogbon-1", "ogbon-1"), ("/how-it-works", "How it works"), ("/pricing", "Pricing")]),
    ("Insurance", [("/cover#refund", "Refund guarantee"), ("/cover", "Insurance"), ("/cover#claims", "Claims"), ("/incident", "Incident response"),
                   ("/cover-terms", "Cover terms")]),
    ("Resources", [("/report", "Free security report"), ("/blog", "Blog"), ("/newsroom", "Newsroom"), ("/cbn", "CBN compliance", "r-africa")]),
    ("Company", [("/about", "About"), ("mailto:secure@ogbon.com", "Contact"), ("/privacy", "Privacy"), ("/terms", "Terms")]),
]
LEGAL_AFRICA = (
    "Ogbon is not an insurer. Ogbon insurance and the refund guarantee are warranties from "
    "Ogbon Technology Solutions, not insurance policies. For customers in Africa, Ogbon insurance is backed by Casava, an insurer licensed by the "
    "National Insurance Commission (NAICOM) in Nigeria. Terms, limits and exclusions apply."
)
LEGAL_GLOBAL = (
    "Ogbon is not an insurer. Ogbon insurance and the refund guarantee are warranties from "
    "Ogbon Inc, not insurance policies. In the US and UK, Ogbon insurance will be backed by insurers licensed in those countries. "
    "Terms, limits and exclusions apply."
)
# Disclaimers under the warranty one, the way insurance and fintech companies close their footers.
LEGAL_SERVICES = (
    "Ogbon's scans, pentests, monitoring and ogbon-1 help you find and fix weaknesses, but no security service can "
    "find every weakness or stop every attack. Findings, scores and estimates of money and data at risk reflect what we could "
    "see at the time of each check, and are not a guarantee. We only run active tests on systems whose owner has "
    "verified them with us."
)
LEGAL_ADVICE = (
    "Nothing on this site is legal, financial, insurance or tax advice. What cover includes, and its limits, excess "
    'and exclusions, are set out in the <a href="/cover-terms">cover terms</a> and your Ogbon agreement, which take '
    "priority over anything on this site."
)
LEGAL_COMPANY = region(
    "© 2026 Ogbon Technology Solutions, a business name registered with the Corporate Affairs Commission in Nigeria "
    "(BN 10040150). 14B Grace Anjous Street, Lekki Phase 1, Lekki, Lagos State.",
    "© 2026 Ogbon Inc.",
) + " Other company names and logos on this site belong to their&nbsp;owners."
BACKED = ('<p class="backed{cls} r-africa"><span class="backed-label">Insurance in Africa backed by</span>'
          '<a href="https://casava.com/" target="_blank" rel="noopener" aria-label="Casava (opens in a new tab)">'
          '<img src="/assets/partners/casava.png" alt="Casava" width="112" height="27"></a></p>')


def nav(current):
    here = "/" + current.removesuffix(".html")

    def cur(href):
        return ' aria-current="page"' if href == here else ""

    def item(href, label, desc, cls=""):
        c = f' class="{cls}"' if cls else ""
        return f'              <a href="{href}"{c}{cur(href)}><b>{label}</b><span>{desc}</span></a>'

    def menu(label):
        m = MENUS[label]
        key = "nav-" + label.lower().replace(" ", "-")
        groups = []
        for head, items in m["groups"]:
            top = f'              <p class="dd-head">{head}</p>\n' if head else ""
            groups.append(f'            <div class="dd-group">\n{top}' + "\n".join(item(*i) for i in items) + "\n            </div>")
        if m.get("feature"):
            href, title, desc, go = m["feature"]
            groups.append(f'            <a class="dd-feature" href="{href}"><b>{title}</b><span>{desc}</span><em>{go} {icon("arrow")}</em></a>')
        wide = " nav-dd-wide" if len(groups) > 1 else ""
        active = " is-current" if here in {i[0] for _, items in m["groups"] for i in items} else ""
        return f"""          <div class="nav-dd{active}">
            <button class="nav-dd-btn" type="button" aria-expanded="false" aria-controls="{key}">{label}{pixel.NAV_ICONS["chevron"]}</button>
            <div class="nav-dd-menu{wide}" id="{key}">
{chr(10).join(groups)}
            </div>
          </div>"""

    links = "\n".join(menu(label) if href == "menu" else f'          <a href="{href}"{cur(href)}>{label}</a>' for href, label in NAV)
    inc = ' aria-current="page"' if current == "incident.html" else ""
    return f"""  <header class="nav" id="nav">
    <div class="nav-inner">
      <a class="nav-logo" href="/" aria-label="Ogbon home">{LOGO}</a>
      <nav class="nav-links" aria-label="Primary">
{links}
          <a class="nav-incident" href="/incident"{inc}>{pixel.NAV_ICONS["alert"]}Under attack?</a>
      </nav>
      <div class="nav-actions">
        <a class="nav-login" href="https://my.ogbon.com">Log in</a>
        <a class="btn btn-primary btn-sm" data-email="Book a demo" href="#contact">Get a demo</a>
        <button class="nav-menu" type="button" aria-expanded="false" aria-controls="nav-panel" aria-label="Menu"><span></span><span></span></button>
      </div>
    </div>
  </header>"""


def footer():
    def li(href, label, cls=""):
        c = f' class="{cls}"' if cls else ""
        return f'            <li{c}><a href="{href}">{label}</a></li>'

    cols = "\n".join(
        f"""        <nav class="footer-col" aria-label="{t}">
          <h2>{t}</h2>
          <ul>
{chr(10).join(li(*i) for i in items)}
          </ul>
        </nav>"""
        for t, items in FOOTER
    )
    return f"""  <footer class="footer">
    <div class="wrap">
      <div class="footer-top">
        <div class="footer-brand">
          <p>{TAGLINE}</p>
          <p class="footer-contact"><a href="mailto:secure@ogbon.com">secure@ogbon.com</a><span class="r-africa"><br><a href="tel:+2347107144122">+234 710 714 4122</a></span></p>
          {SOCIAL}
        </div>
{cols}
      </div>
      <a class="footer-mark" href="/" aria-label="Ogbon home">{LOGO}</a>
      <div class="footer-legal">
        <p class="r-africa">{LEGAL_AFRICA}</p>
        <p class="r-global">{LEGAL_GLOBAL}</p>
        <p>{LEGAL_SERVICES}</p>
        <p>{LEGAL_ADVICE}</p>
        <p>{LEGAL_COMPANY}</p>
      </div>
    </div>
  </footer>"""


# The small mono label above each page's headline.
KICKERS = {
    "report.html": "Free security report", "report-results.html": "Your security report", "how-it-works.html": "How it works",
    "cover.html": "Refund guarantee and insurance", "pricing.html": "Pricing", "incident.html": "Incident response",
    "ogbon-1.html": "ogbon-1 security model", "cover-terms.html": "Legal", "privacy.html": "Legal", "terms.html": "Legal",
    "pentesting.html": "AI pentesting", "attack-surface.html": "Attack surface management", "active-offense.html": "Active offense", "cbn.html": "CBN compliance", "cctv.html": "CCTV for cyberattacks",
    "about.html": "About us", "404.html": "Error 404", "blog.html": "Resources", "newsroom.html": "Company",
}


def page(slug, title, desc, body, robots="index, follow", ld=""):
    # Every page hero sits over the blue dot matrix, like the home hero.
    body = body.replace('<section class="page-hero', '<section data-dots class="page-hero', 1)
    if slug in KICKERS:
        body = body.replace('<h1 id="page-title">', f'<p class="kicker">{KICKERS[slug]}</p>\n          <h1 id="page-title">', 1)
    url = SITE + ("/" if slug == "index.html" else "/" + slug.removesuffix(".html"))
    # One preview image per page, from its own headline (tools/og.py). Report results are personal: home image.
    og = f"{SITE}/assets/og/{'index' if slug == 'report-results.html' else slug.removesuffix('.html')}.png?v={OG_V}"
    t = html.escape(title, quote=True)
    d = html.escape(desc, quote=True)
    current = slug
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <!-- Google Tag Manager -->
  <script async src="https://www.googletagmanager.com/gtm.js?id=GTM-KXWLL6LV"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    dataLayer.push({{'gtm.start': new Date().getTime(), event: 'gtm.js'}});
  </script>
  <script>
    try {{ var rg = new URLSearchParams(location.search).get("region") || localStorage.getItem("ogbon-region"); if (rg !== "africa" && rg !== "global") rg = (Intl.DateTimeFormat().resolvedOptions().timeZone || "").indexOf("Africa/") === 0 ? "africa" : "global"; document.documentElement.dataset.region = rg; }} catch (e) {{}}
  </script>
  <title>{t}</title>
  <meta name="description" content="{d}">
  <meta name="robots" content="{robots}">
  <meta name="google-site-verification" content="TMQezal_UH2JRRQMls634qto7pwaackCmYipcE6Nakg">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="#141414">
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
  <meta property="og:image:alt" content="{t}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="@ogbonhq">
  <meta name="twitter:title" content="{t}">
  <meta name="twitter:description" content="{d}">
  <meta name="twitter:image" content="{og}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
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

  <script src="/script.js?v={JS_V}" defer></script>
</body>
</html>
"""


def cta(dim="See what an attacker can see about your company", head="Start with a free security report",
        text="Enter your company domain and we'll show what an attacker can see from the outside, your biggest risks, and what they could cost you."):
    return f"""
    <div class="frame">
      <section class="cta" data-dots aria-labelledby="cta-title">
        <div class="wrap">
          <h2 class="dv-h2" id="cta-title"><span>{dim}</span> {head}</h2>
          <p>{text}</p>
          <form class="cta-form" action="/report" method="get">
            <label class="sr-only" for="cta-domain">Company domain</label>
            <input id="cta-domain" name="domain" type="text" inputmode="url" autocomplete="url" placeholder="yourcompany.com" required>
            <button class="btn btn-light" type="submit">Get my report</button>
          </form>
        </div>
      </section>
    </div>"""


def cta_demo(dim, text, email, head="Book a 30-minute demo", label="Get a demo", report=True):
    second = '<a class="btn btn-ghost-light" href="/report">Get free security report</a>' if report else ""
    return f"""
    <div class="frame">
      <section class="cta" data-dots aria-labelledby="cta-title">
        <div class="wrap">
          <h2 class="dv-h2" id="cta-title"><span>{dim}</span> {head}</h2>
          <p>{text}</p>
          <div class="hero-actions" style="margin-top:32px"><a class="btn btn-light" data-email="{email}" href="#contact">{label}</a>{second}</div>
        </div>
      </section>
    </div>"""


# Prices in US dollars for every country, per product. None = not set yet: shows a highlighted [$__].
PRICES = {
    "pentest": 1_000,     # per root domain or asset, one time
    "surface": 500,       # per asset a month
    "cctv": 500,          # a month
    "ogbon1": 50,         # per device a month
    "drills": 50,         # per person a month
}


WITH_EVERY_PRODUCT = "Every product comes with the refund guarantee and 24/7 incident response."


def price_text(k):
    v = PRICES.get(k)
    return money(v, True) if v is not None else tbd("[$__]")


# ---------------------------------------------------------------- Home
# Product rows with dashboard mock-ups, in tools/partials/showcase.html.
# ogbon-1, introduced right under the hero, in tools/partials/model.html.
MODEL = (ROOT / "tools/partials/model.html").read_text().rstrip().replace("%APPLE%", icon("apple")).replace("%LOGO%", LOGO).replace("%ARROW%", icon("arrow"))
# How Ogbon works, as a loop from the way in to a verified fix (on /how-it-works), in tools/partials/loop.html.
LOOP = (ROOT / "tools/partials/loop.html").read_text().rstrip()
SHOWCASE = (ROOT / "tools/partials/showcase.html").read_text().rstrip().replace("%ARROW%", icon("arrow"))
FAQ = [
    ("Is Ogbon an insurance company?",
     "No. Ogbon is a cybersecurity company with insurance built in. If an attacker gets through, we refund the platform fees you paid in the 12 months before. If you add insurance, we also pay for the loss, up to your limit, and manage your claim with you from start to finish."),
    ("What is the refund guarantee?",
     "It comes with every product. If an attacker gets through while you're on Ogbon, we refund the platform fees you paid in the 12 months before the attack. It starts once Ogbon is installed across all your systems, you've remediated what we found and your security score reaches 80 out of 100. It stays on while your score stays there."),
    ("Do I need insurance as well?",
     "It depends on what an attack could cost you. The refund gives back what you paid us. Insurance pays for stolen money, data breach costs and fines where the law allows, and getting back to work. Your free security report shows what an attack could cost, so you can decide."),
    ("Is Ogbon's insurance an insurance policy?",
     ("No. It's a warranty from Ogbon, backed by Casava, an insurer licensed by NAICOM in Nigeria. You'll get the full warranty terms before you sign.",
      "No. It's a warranty from Ogbon. In the US and UK it will be backed by insurers licensed in each country. You'll get the full warranty terms before you sign.")),
    ("Which countries does Ogbon work in?",
     ("The US, the UK and across Africa. Security work, ogbon-1 and incident response are the same everywhere. Insurance for customers in Africa is backed by Casava.",
      "The US and the UK. Security work, ogbon-1, incident response and the refund guarantee start straight away. Insurance will be backed by insurers licensed in each country. Contact sales for start dates.")),
    ("Do you install anything on our laptops?",
     "Only if you turn on endpoint protection for laptops and servers. Everything else connects read-only to your web and mobile apps, APIs, cloud and internal systems."),
    ("What data can Ogbon see?",
     "Configuration and access settings from the cloud accounts and systems you connect, and the code repositories you choose. We don't read emails, chats or documents. Access is read-only and you can disconnect at any time."),
    ("What is CCTV for cyberattacks?",
     "Ogbon records what happens across your systems and every pentest we run, and keeps the recording where an attacker can't change it. If something goes wrong, you and our responders can replay exactly what happened, step by step."),
    ("How long does setup take?",
     "Connecting your systems takes about an hour of your IT team's time. Your refund guarantee and insurance start once you've remediated what we found and your security score reaches 80 out of 100. How long that takes depends on how much there is to fix."),
    ("What is ogbon-1?",
     "ogbon-1 is Ogbon's own 30B security model. It finds and fixes security problems across your code, cloud and systems. Your engineering and IT teams use it through Ogbon Harness or the Ogbon API, and it's included in every plan."),
    ("Can we keep our code on our own servers?",
     "Yes. ogbon-1 runs on a single GPU, so you can host it yourself and your code never leaves your network. We never use customer code to train our models."),
    ("Do you cover money stolen through hacked accounts or leaked API keys?",
     "Yes, if you add insurance, up to your limit."),
    ("What if we can't remediate something in time?",
     "Tell us before the due date and we'll agree a new date or another remediation plan. Your refund guarantee and insurance are only affected if a critical issue is left open past its due date without telling us."),
    ("Which currencies do you work in?",
     ("US dollars, pounds sterling and naira. Your prices, insurance limits and reports are set in the currency you choose.",
      "US dollars and pounds sterling. Your prices, insurance limits and reports are set in the currency you choose.")),
    ("How quickly are claims paid?",
     f"With insurance, small, clear claims are paid the same day: incident response costs, and confirmed losses up to {money(5_000, True, 500_000)}. For larger claims we decide within 15 working days of getting all documents, and pay within 5 working days of approval. People decide every claim, and a person explains any refusal in writing."),
    ("What is the security giveback?",
     "If you have insurance and the part of your price that pays for it isn't used for claims during the year, we give 10% of it back as extra pentests, fixes or a discount at renewal. We earn more when you stay safe, so we have no reason to refuse a fair claim."),
    ("Does Ogbon help with compliance?",
     ("Yes. Ogbon includes audit evidence mapped to SOC 2, ISO 27001, PCI DSS, GDPR and UK GDPR, the Nigeria Data Protection Act and the CBN risk-based cybersecurity framework.",
      "Yes. Ogbon includes audit evidence mapped to SOC 2, ISO 27001, PCI DSS, GDPR and UK GDPR.")),
    ("Can we cancel?",
     "Yes, at the end of any billing period. We don't refund cover you haven't used."),
]

faq_html = "\n".join(
    f"""          <details>
            <summary>{q}{icon("plus")}</summary>
            <p>{region(tbd(a[0]), tbd(a[1])) if isinstance(a, tuple) else tbd(a)}</p>
          </details>""" for q, a in FAQ
)
# Search engines get the version for everyone outside Africa.
faq_ld = ",\n".join(
    "          " + json.dumps({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}, ensure_ascii=False)
    for q, a in ((q, a[1] if isinstance(a, tuple) else a) for q, a in FAQ) if "[" not in a
)

# Products on Home, in two groups the way the nav has them: href, name, icon, what it does, price line.
HOME_PRODUCTS = [
    ("Security", [
        ("/pentesting", "AI pentesting", "key", "AI agents attack your web and mobile apps and APIs. Our security team proves every finding.",
         f"{price_text('pentest')} per root domain or asset, one time"),
        ("/attack-surface", "Attack surface management", "globe", "Every internet-facing asset discovered and scanned each day, with an alert when a new one appears.",
         f"{price_text('surface')} per asset a month"),
        ("/cctv", "CCTV for cyberattacks", "monitor", "A recording of your systems and every pentest, kept where attackers can't change it.",
         f"{price_text('cctv')} a month"),
        ("/ogbon-1", "ogbon-1", "code", "Our 30B security model writes each remediation as a pull request or a configuration change.",
         f"{price_text('ogbon1')} per device a month"),
        ("/pricing", "Security drills", "chat", "Phishing drills by email, SMS, WhatsApp, phone calls and deepfakes, with training for anyone who clicks.",
         f"{price_text('drills')} per person a month"),
    ]),
    ("Insurance", [
        ("/cover#refund", "Refund guarantee", "shield", "If an attacker gets through, we refund the platform fees you paid in the 12 months before.",
         "Included with every product"),
        ("/cover", "Insurance", "money", "Pays for stolen money, ransomware recovery, data breach costs and lost income, up to your limit.",
         "Priced by quote"),
        ("/incident", "Incident response", "phone", "Report an incident and a responder calls you back within an hour, day or night.",
         "Included with every product"),
    ]),
]
home_products = "\n".join(
    f"""        <div class="prod-group">
          <h3 class="prod-head">{group}</h3>
          <div class="prod-grid">
{chr(10).join(f'''            <a class="prod" href="{h}">
              <span class="badge">{icon(ic)}</span>
              <span class="prod-go">{icon("arrow")}</span>
              <b>{name}</b>
              <p>{desc}</p>
              <span class="prod-price">{price}</span>
            </a>''' for h, name, ic, desc, price in items)}
          </div>
        </div>"""
    for group, items in HOME_PRODUCTS
)

# Home hero visual: the looping clip with stepped pixel corners from the logo, a lilac block offset behind it
# (like the buttons' shadow), a pixel score bar and an ogbon-1 message. script.js steps both through one fix:
# a critical finding, the pull request, then the retest that turns protection on. The clip lives at
# assets/hero/hero-loop.mp4 (square, muted, first and last frames the same) with hero-poster.jpg as its first
# frame. Until the clip is added, a dark pixel panel stands in so the page never shows a broken video.
HERO_DIR = ROOT / "assets/hero"
if (HERO_DIR / "hero-loop.mp4").exists():
    webm = '<source src="/assets/hero/hero-loop.webm" type="video/webm">' if (HERO_DIR / "hero-loop.webm").exists() else ""
    poster = ' poster="/assets/hero/hero-poster.jpg"' if (HERO_DIR / "hero-poster.jpg").exists() else ""
    HERO_MEDIA = f'<video class="hv-video" autoplay muted loop playsinline preload="auto"{poster} aria-hidden="true">{webm}<source src="/assets/hero/hero-loop.mp4" type="video/mp4"></video>'
else:
    HERO_MEDIA = '<div class="hv-stand-in" aria-hidden="true"></div>'
HV_CELLS = "".join(f'<i{" class=\"on\"" if n < 14 else ""}></i>' for n in range(20))
HERO_VISUAL = f"""        <figure class="hero-visual" aria-label="Example: ogbon-1 finds a critical vulnerability, writes the fix and retests it, and the company's refund guarantee and insurance switch on" data-hv>
          <div class="hv-media">
            {HERO_MEDIA}
            <div class="hv-score" aria-hidden="true">
              <p class="hv-s-top"><i class="hv-live"></i>yourcompany.com</p>
              <p class="hv-s-num"><b data-hv-score>72</b><span>/100</span><em data-hv-left>8 to go</em></p>
              <div class="hv-cells" data-hv-cells>{HV_CELLS}<s></s></div>
              <p class="hv-s-foot"><span>Score</span><span>Protected at 80</span></p>
            </div>
          </div>
          <div class="hv-msg" aria-hidden="true">
            <p class="hv-m-head"><span class="hv-mark"><svg viewBox="0 0 3 3" shape-rendering="crispEdges" fill="currentColor"><rect width="3" height="1"/><rect y="1" width="1" height="1"/><rect x="2" y="1" width="1" height="1"/><rect y="2" width="3" height="1"/></svg></span><b>ogbon-1</b><span>now</span></p>
            <p class="hv-m-text" data-hv-text>Anyone can replay an approved transfer and withdraw the same money twice. It works on every&nbsp;account.</p>
            <p class="hv-m-tags" data-hv-tags><span class="sw-tag crit">Critical</span><span class="sw-tag money">{money(2_400_000, True)} at risk</span></p>
            <p class="hv-m-actions"><span class="hv-m-btn" data-hv-btn>Open pull request</span><span class="hv-m-ghost">Explain</span></p>
          </div>
        </figure>"""


# ---------------------------------------------------------------- Home, in the style of devin.ai/security
def dv_head(id_, dim, bright, text="", extra=""):
    """A two-line section head: the grey line names the problem, the white line gives Ogbon's answer."""
    sub = f'\n          <p class="dv-sub">{text}</p>' if text else ""
    return f"""        <div class="dv-head">
          <h2 class="dv-h2" id="{id_}"><span>{dim}</span> {bright}</h2>{sub}{extra}
        </div>"""


def triage_svg():
    """Findings flowing from where they were found, through triage, to what happened to them (example data)."""
    k, top, x_src, x_mid, x_out, bar = 0.135, 46, 196, 495, 790, 6
    src = [("Attack surface", 940, 260), ("AI pentests", 610, 230), ("Active offense", 320, 90), ("Your scanners", 270, 40)]
    mid = [("To remediate", 620), ("Dismissed", 1520)]
    out = [("Pull request merged", 533, 0, "#4CD38A"), ("In review", 87, 0, "#4489FF"), ("Not exploitable", 880, 1, "#6B6B6B"), ("Duplicate", 640, 1, "#6B6B6B")]
    span = 2140 * k

    def stack(sizes, height):
        gap = (height - sum(sizes)) / (len(sizes) - 1)
        ys, y = [], top
        for sz in sizes:
            ys.append(y)
            y += sz + gap
        return ys

    H = span + 42
    sy = stack([n * k for _, n, _ in src], H)
    my = stack([n * k for _, n in mid], H)
    oy = stack([n * k for _, n, _, _ in out], H)

    def band(x1, a0, a1, x2, b0, b1, fill):
        xm = (x1 + x2) / 2
        return (f'<path d="M{x1} {a0:.1f}C{xm} {a0:.1f} {xm} {b0:.1f} {x2} {b0:.1f}L{x2} {b1:.1f}'
                f'C{xm} {b1:.1f} {xm} {a1:.1f} {x1} {a1:.1f}Z" fill="{fill}"/>')

    paths, fix_y, dis_y = [], my[0], my[1]
    for (name, n, fix), y in zip(src, sy):
        f, d = fix * k, (n - fix) * k
        paths.append(band(x_src + bar, y, y + f, x_mid, fix_y, fix_y + f, "rgba(68,137,255,0.32)"))
        paths.append(band(x_src + bar, y + f, y + f + d, x_mid, dis_y, dis_y + d, "rgba(255,255,255,0.07)"))
        fix_y += f
        dis_y += d
    m_off = [my[0], my[1]]
    for (name, n, parent, colour), y in zip(out, oy):
        h = n * k
        fill = "rgba(76,211,138,0.3)" if colour == "#4CD38A" else ("rgba(68,137,255,0.3)" if parent == 0 else "rgba(255,255,255,0.06)")
        paths.append(band(x_mid + bar, m_off[parent], m_off[parent] + h, x_out, y, y + h, fill))
        m_off[parent] += h

    nodes, labels = [], []
    for (name, n, _), y in zip(src, sy):
        nodes.append(f'<rect x="{x_src}" y="{y:.1f}" width="{bar}" height="{n * k:.1f}" fill="#F0B54A"/>')
        labels.append(f'<text x="{x_src - 12}" y="{y + n * k / 2 + 4:.1f}" text-anchor="end">{name} <tspan class="n">{n:,}</tspan></text>')
    for (name, n), y, colour in zip(mid, my, ("#4489FF", "#6B6B6B")):
        nodes.append(f'<rect x="{x_mid}" y="{y:.1f}" width="{bar}" height="{n * k:.1f}" fill="{colour}"/>')
        labels.append(f'<text x="{x_mid + bar + 10}" y="{y + 14:.1f}">{name} <tspan class="n">{n:,}</tspan></text>')
    for (name, n, _, colour), y in zip(out, oy):
        nodes.append(f'<rect x="{x_out}" y="{y:.1f}" width="{bar}" height="{n * k:.1f}" fill="{colour}"/>')
        labels.append(f'<text x="{x_out + bar + 12}" y="{y + n * k / 2 + 4:.1f}">{name} <tspan class="n">{n:,}</tspan></text>')
    heads = (f'<text class="h" x="{x_src - 12}" y="16" text-anchor="end">Found by</text>'
             f'<text class="h" x="{x_mid + bar + 10}" y="16">Triage</text>'
             f'<text class="h" x="{x_out + bar + 12}" y="16">Outcome</text>')
    return (f'<svg class="dv-sankey-svg" viewBox="0 0 1000 {H + top:.0f}" role="img" aria-label="Example: 2,140 findings, 71% dismissed as noise, 86% of the rest remediated">'
            + heads + "".join(paths) + "".join(nodes) + "".join(labels) + "</svg>")


TRIAGE = f"""        <figure class="dv-panel dv-triage">
          <div class="dv-stats">
            <p><b>2,140</b><span>findings checked</span></p>
            <p><b>71%</b><span>dismissed as noise</span></p>
            <p><b>86%</b><span>of the rest remediated</span></p>
          </div>
          <div class="dv-sankey">
            <div class="dv-sankey-in">
              {triage_svg()}
              <p class="dv-trace" aria-hidden="true"><i></i>Checking whether an attacker can reach this&nbsp;endpoint</p>
            </div>
          </div>
        </figure>
        <p class="dv-caption">Example data. Counts are illustrative.</p>"""

THREE = f"""        <div class="dv-three">
          <article class="dv-card">
            <div class="dv-card-art dv-art-a" aria-hidden="true">
              <div class="dv-mini">
                <p class="dv-mini-top"><b>Attack surface</b><span>214 assets</span></p>
                <ul class="dv-mini-list">
                  <li><span class="sw-tag info">New</span><span><b>staging-api.yourcompany.com</b><small>Found 2 hours ago</small></span></li>
                  <li><span class="sw-tag crit">Critical</span><span><b>Postgres port 5432 open</b><small>18.133.92.7</small></span></li>
                  <li><span class="sw-tag med">High</span><span><b>AWS key in a public repository</b><small>github.com/yourcompany</small></span></li>
                </ul>
              </div>
            </div>
            <h3>Find every exposure, ranked by the money at&nbsp;risk</h3>
            <p>Ogbon maps your web and mobile apps, APIs, cloud and internal systems every day, and ranks each exposure by the money and data it puts at&nbsp;risk.</p>
            <a class="link" href="/attack-surface">Attack surface management {icon("arrow")}</a>
          </article>
          <article class="dv-card">
            <div class="dv-card-art dv-art-b" aria-hidden="true">
              <div class="dv-mini">
                <p class="dv-mini-top"><b>AI pentest</b><span>app.yourcompany.com</span></p>
                <ul class="dv-mini-steps">
                  <li><span>Validate</span>Exploit reproduced by our security team</li>
                  <li><span>Rank</span>Critical: 48,210 customer orders readable</li>
                  <li><span>Assign</span>Remediation sent to ogbon-1</li>
                </ul>
              </div>
            </div>
            <h3>Prove what an attacker can exploit, with no false&nbsp;alarms</h3>
            <p>AI agents pentest your apps and APIs the way an attacker would. Our security team proves every finding before it reaches&nbsp;you.</p>
            <a class="link" href="/pentesting">AI pentesting {icon("arrow")}</a>
          </article>
          <article class="dv-card">
            <div class="dv-card-art dv-art-c" aria-hidden="true">
              <div class="dv-mini">
                <p class="dv-mini-top"><b>Pull request #482</b><span class="ok">Retest passed</span></p>
                <div class="dv-mini-diff mono">
                  <p class="del">- res.json(order);</p>
                  <p class="add">+ if (order.customerId !== req.user.id)</p>
                  <p class="add">+   return res.status(404).end();</p>
                </div>
                <p class="dv-mini-foot"><span>ogbon-1</span>Worked for 4 min · 12 tests passed</p>
              </div>
            </div>
            <h3>Remediate the root cause with&nbsp;ogbon-1</h3>
            <p>ogbon-1 writes each remediation as a pull request or a configuration change. Your team reviews it, and we retest once it&nbsp;ships.</p>
            <a class="link" href="/ogbon-1">ogbon-1 {icon("arrow")}</a>
          </article>
        </div>"""

DV_STEPS = [
    ("Map", "ogbon-1 maps every host, port and service on the domains you&nbsp;approve."),
    ("Test", "Each endpoint is tested live. Only what can be reproduced is&nbsp;kept."),
    ("Prove", "Our security team validates each finding with a proof of&nbsp;concept."),
    ("Chain", "Single findings are linked into the path an attacker would&nbsp;take."),
    ("Remediate", "You get a report, and ogbon-1 opens a pull request for each&nbsp;finding."),
]
dv_steps_html = "\n".join(f'          <li><b>{h}</b><p>{p}</p></li>' for h, p in DV_STEPS)

ENGAGE = f"""        <figure class="dv-panel dv-engage" data-engage>
          <div class="dv-log mono" aria-hidden="true">
            <p><span class="k">map</span><span>yourcompany.com</span><span class="r">38 hosts, 212 endpoints</span></p>
            <p><span class="k">test</span><span>GET /v1/accounts/:id</span><span class="r bad">returns any account</span></p>
            <p><span class="k">test</span><span>POST /v1/transfers</span><span class="r bad">trusts the app's limit</span></p>
            <p><span class="k">prove</span><span>transfer replayed twice</span><span class="r">confirmed by our team</span></p>
            <p><span class="k">chain</span><span>4 findings, 1 path</span><span class="r">{money(210_000, True)} at risk</span></p>
            <p><span class="k">fix</span><span>pull request #519</span><span class="r ok">retest passed</span></p>
          </div>
          <div class="dv-side">
            <div class="dv-cover">
              <p><span>Endpoint coverage</span><b data-cover>100% tested</b></p>
              <div class="dv-cover-bar"><i data-cover-bar></i></div>
              <small>212 endpoints · 4 with findings</small>
            </div>
            <p class="dv-side-head">Attack chain</p>
            <ol class="dv-chain">
              <li><i></i><span>staging-api.yourcompany.com is public</span></li>
              <li><i></i><span>An old app version accepts any session token</span></li>
              <li><i></i><span>Transfers trust the limit sent by the app</span></li>
              <li><i></i><span>Second approval skipped on large transfers</span></li>
              <li class="end"><i></i><span>{money(210_000, True)} could leave customer wallets</span></li>
            </ol>
          </div>
        </figure>
        <p class="dv-caption">Example engagement. Testing starts only on the scope you&nbsp;approve.</p>"""

THREATS = """        <figure class="dv-panel dv-threats">
          <div class="dv-th-top">
            <b>Threats</b>
            <p class="dv-th-tabs"><span class="on">Active 3</span><span>Remediated 31</span><span>Not affected 112</span></p>
          </div>
          <div class="dv-th-scroll">
            <table>
              <thead><tr><th>Threat</th><th>Status</th><th>Findings</th><th>Added</th></tr></thead>
              <tbody>
                <tr><td><b>Remote code execution in an open-source web server</b><small>Affects servers that take untrusted web traffic</small></td><td><span class="dv-pill test"><i></i>Testing</span></td><td>2</td><td>Today</td></tr>
                <tr><td><b>Login bypass in a widely used API gateway</b><small>Affects gateways with the admin route exposed</small></td><td><span class="dv-pill bad">Affected</span></td><td>1</td><td>Yesterday</td></tr>
                <tr><td><b>SQL injection in a reporting dashboard</b><small>Affects installs where any user can call the API</small></td><td><span class="dv-pill">Not affected</span></td><td>0</td><td>3 days ago</td></tr>
                <tr><td><b>Token leak in a mobile payments SDK</b><small>Affects apps on versions before 4.2</small></td><td><span class="dv-pill ok">Remediated</span></td><td>3</td><td>5 days ago</td></tr>
              </tbody>
            </table>
          </div>
        </figure>
        <p class="dv-caption">Example data.</p>"""

# Brand marks from Simple Icons (CC0), one path each, drawn in currentColor. The trademarks belong to their owners.
TOOLS = [("GitHub", "github"), ("GitLab", "gitlab"), ("Bitbucket", "bitbucket"), ("AWS", "aws"), ("Google Cloud", "google-cloud"),
         ("Azure", "azure"), ("Kubernetes", "kubernetes"), ("Slack", "slack"), ("Microsoft Teams", "microsoft-teams"),
         ("WhatsApp", "whatsapp"), ("Email", "email"), ("Ogbon API", None)]


def tool_logo(name):
    if name is None:
        return icon("code", "dv-tool-logo")
    return (ROOT / f"tools/partials/logos/{name}.svg").read_text().strip().replace("<svg ", '<svg class="dv-tool-logo" ', 1)


tools_html = "\n".join(f"          <li>{tool_logo(f)}<span>{t}</span></li>" for t, f in TOOLS)

GOVERNANCE = [
    "Read-only access to the systems you connect",
    "We never train our models on customer code",
    "ogbon-1 can run on your own servers, on one GPU",
    "We don't read emails, chats or documents",
    "Active tests only on systems you've verified with us",
    "Every pentest recorded where attackers can't change it",
    "Disconnect at any time",
    "Audit evidence for SOC 2, ISO 27001, PCI DSS and " + region("GDPR, the NDPA and the CBN framework", "GDPR and UK&nbsp;GDPR"),
]
gov_html = "\n".join(f"          <li>{g}</li>" for g in GOVERNANCE)

home = f"""    <section class="hero" data-dots aria-labelledby="hero-title">
      <div class="wrap hero-grid">
        <div class="hero-main">
          <h1 id="hero-title">Cybersecurity with insurance built&nbsp;in</h1>
          <p class="hero-sub">Our security tools find and remediate vulnerabilities in your products and networks. If an attacker still gets through, our cyber insurance pays you&nbsp;back.</p>
          <div class="hero-actions">
            <a class="btn btn-primary" href="/report">Free risk assessment</a>
            <a class="btn btn-outline" data-email="Sales" href="#contact">Contact sales</a>
          </div>
          {BACKED.format(cls="")}
        </div>
{HERO_VISUAL}
      </div>
    </section>

    <section class="dv-promo-wrap" id="who-we-help" aria-label="Free security report">
      <div class="wrap">
        <a class="dv-promo" href="/report">
          <span class="dv-promo-art" aria-hidden="true">{LOGO}</span>
          <span class="dv-promo-text"><small>Free security report</small><b>See what attackers can see about your company</b><span>Your exposed systems, your biggest risks and what they could cost you, at no&nbsp;cost.</span></span>
          <span class="dv-promo-go">Get started {icon("arrow")}</span>
        </a>
        <p class="dv-who">Built for companies that hold money or data in {region("the US, the UK and across&nbsp;Africa", "the US and the&nbsp;UK")}: banks and fintech, payments and lending, insurance, government, healthcare, telecoms and&nbsp;energy.</p>
      </div>
    </section>

    <section class="dv-section" id="approach" aria-labelledby="triage-title">
      <div class="wrap">
{dv_head("triage-title", "Most security tools hand you a list of alerts", "Ogbon proves which ones matter, and fixes&nbsp;them",
         "We test your products and networks the way an attacker would, dismiss what can't be exploited, and open a pull request for each finding worth&nbsp;remediating.")}
{TRIAGE}
      </div>
    </section>

    <section class="dv-section" aria-labelledby="platform-title">
      <div class="wrap">
{dv_head("platform-title", "Find, prove and remediate", "in one&nbsp;platform")}
{THREE}
      </div>
    </section>

    <section class="dv-section" aria-labelledby="live-title">
      <div class="wrap">
{dv_head("live-title", "A yearly pentest is out of date after your next release", "Ogbon tests your live systems every&nbsp;day",
         "AI pentesting points ogbon-1 at the domains and networks you approve. It maps your attack surface, tests every endpoint, chains what it finds, and our security team proves each finding before it reaches&nbsp;you.")}
        <ol class="dv-steps">
{dv_steps_html}
        </ol>
{ENGAGE}
      </div>
    </section>

    <section class="dv-section" aria-labelledby="threats-title">
      <div class="wrap">
{dv_head("threats-title", "A new attack method is published", "We test your systems for it within&nbsp;days",
         "Active offense checks your products and networks for each new exploit, shows where you're affected, and opens a pull request for each&nbsp;finding.",
         f'\n          <a class="link" href="/active-offense">How active offense works {icon("arrow")}</a>')}
{THREATS}
      </div>
    </section>

    <section class="dv-section" id="insurance" aria-labelledby="insurance-title">
      <div class="wrap dv-stat">
        <p class="dv-stat-num" aria-hidden="true">12<span>months</span></p>
        <div class="dv-stat-text">
          <h2 id="insurance-title"><span class="sr-only">12 months </span>of platform fees back if an attacker gets&nbsp;through</h2>
          <p>Add insurance and we also pay for the loss, up to your limit: stolen money, ransomware recovery, data breach costs and income lost while you're&nbsp;down.</p>
          <div class="dv-stat-links">
            <a class="link" href="/cover">How the refund and insurance work {icon("arrow")}</a>
            <a class="link" data-email="Sales: insurance quote" href="#contact">Get a quote {icon("arrow")}</a>
          </div>
          {BACKED.format(cls="")}
        </div>
      </div>
    </section>

{MODEL}

    <section class="dv-section" id="products" aria-labelledby="products-title">
      <div class="wrap">
{dv_head("products-title", "Pay only for the products you need", "Each one comes with the refund guarantee and 24/7 incident&nbsp;response")}
{home_products}
        <p class="prod-more"><a class="link" href="/pricing">See pricing {icon("arrow")}</a></p>
      </div>
    </section>

    <section class="dv-section" aria-labelledby="tools-title">
      <div class="wrap">
{dv_head("tools-title", "Works with the tools you already use", "to test every release and alert the right&nbsp;team",
         "Tests start when you ship from GitHub, GitLab or Bitbucket. Alerts reach your team by email, Slack, Teams or&nbsp;WhatsApp.")}
        <ul class="dv-tools" aria-label="Works with">
{tools_html}
        </ul>
        <p class="dv-caption">Product names and logos are trademarks of their owners. Brand icons from Simple&nbsp;Icons.</p>
      </div>
    </section>

    <section class="dv-section" aria-labelledby="gov-title">
      <div class="wrap">
        <div class="dv-gov-head">
          <h2 class="dv-h2" id="gov-title">Security and governance</h2>
          {region(f'<a class="link" href="/cbn">See the CBN framework map {icon("arrow")}</a>', f'<a class="link" href="/privacy">Read our privacy policy {icon("arrow")}</a>')}
        </div>
        <ul class="dv-gov">
{gov_html}
        </ul>
      </div>
    </section>

    <section class="dv-section" id="faq" aria-labelledby="faq-title">
      <div class="wrap dv-faq">
        <h2 class="dv-h2" id="faq-title">Questions</h2>
        <div class="faq">
{faq_html}
        </div>
      </div>
    </section>
{cta()}
"""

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
        "sameAs": ["https://x.com/ogbonhq", "https://www.linkedin.com/company/ogbonhq", "https://github.com/ogbonhq", "https://www.instagram.com/ogbonhq"],
        "contactPoint": {{ "@type": "ContactPoint", "contactType": "incident response", "email": "secure@ogbon.com", "areaServed": ["US", "GB", "Africa"], "availableLanguage": "en", "hoursAvailable": {{ "@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "00:00", "closes": "23:59" }} }},
        "logo": "{SITE}/assets/icons/icon-512.png",
        "slogan": "{TAGLINE}",
        "description": "Ogbon pays for the loss when a cyber attack gets through, and checks the systems of digital businesses every day to keep attackers out.",
        "email": "secure@ogbon.com",
        "address": {{ "@type": "PostalAddress", "streetAddress": "14B Grace Anjous Street, Lekki Phase 1", "addressLocality": "Lekki", "addressRegion": "Lagos State", "addressCountry": "NG" }}
      }},
      {{
        "@type": "FAQPage",
        "mainEntity": [
{faq_ld}
        ]
      }}
    ]
  }}
  </script>"""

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

{cta_demo("Ogbon can help you fix these and cover what's&nbsp;left", "Our team will go through your report with you and show what to remediate&nbsp;first.", "Book a call", head="Book a 20-minute call", label="Book a call", report=False)}
"""

# ---------------------------------------------------------------- How it works
steps = [
    ("Get your free security report", "Tell us your company domain. We map your external attack surface and show you your biggest risks and what they could cost&nbsp;you. Then pick the products you need and sign up online, or talk it through with our&nbsp;team."),
    ("Connect your systems", "Connect your cloud accounts on AWS, Google Cloud or Azure, your code and all your internal systems, with read-only access. Install the Ogbon app on staff laptops, on Mac or Windows. Setup takes about an&nbsp;hour."),
    ("Remediate what matters", "Ogbon prioritises the vulnerabilities that could lead to stolen money or a reportable data breach. ogbon-1 prepares each remediation, from a cloud setting to a code change, and your team approves it. Your score updates as you&nbsp;go."),
    ("Get protected", "Your refund guarantee, and your insurance if you added it, start once Ogbon is installed across all your systems, you've remediated what we found and your security score reaches 80 out of 100. They stay on while your score stays&nbsp;there."),
    ("We keep watch", "Ogbon monitors your systems continuously and detects attacks as they happen. Report a problem " + region("on WhatsApp", "by email") + " or from your dashboard at any time. A responder calls back within an hour, and we handle your&nbsp;claim."),
]
steps_html = "\n".join(
    f"""          <li class="step"><span class="step-num">{i}</span><div><h3>{h}</h3><p>{tbd(p)}</p></div></li>"""
    for i, (h, p) in enumerate(steps, 1)
)
how = f"""    <div class="frame">
      <section class="page-hero theme-purple" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">Find, prove, remediate and <span>stay&nbsp;protected</span></h1>
          <p>Start with a free report. After an hour of setup, <br class="br-wide">Ogbon runs in the&nbsp;background.</p>
        </div>
      </section>
    </div>

{LOOP}
    <section class="section">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2"><span>Getting started</span> Get protected in five&nbsp;steps</h2></div>
        <ol class="steps">
{steps_html}
        </ol>
        <div class="note">
          <span class="badge badge-blue">{icon("plug")}</span>
          <p>Ogbon connects to AWS, Google Cloud, Azure, Kubernetes, GitHub, GitLab and Bitbucket, and runs on Mac and Windows laptops. For systems that can't be reached from outside, ogbon-1 can run on your own&nbsp;servers.</p>
        </div>
      </div>
    </section>
{cta()}
"""

# ---------------------------------------------------------------- Cover limits (cover and pricing pages)
COVER_LIMITS = [
    ("Total cover per year", money(250_000, ngn=25e6), money(1_000_000, ngn=75e6), money(3_000_000, ngn=200e6)),
    ("Stolen funds (account takeover, leaked API keys)", money(125_000, ngn=12.5e6), money(500_000, ngn=37.5e6), money(1_500_000, ngn=100e6)),
    ("Lost income while systems are down", money(50_000, ngn=5e6), money(200_000, ngn=15e6), money(600_000, ngn=40e6)),
    ("Ransomware, data breach, legal and notification costs", "Up to the full limit", "Up to the full limit", "Up to the full limit"),
    ("Customer pays first (excess)", money(10_000, ngn=1e6), money(25_000, ngn=2.5e6), money(75_000, ngn=7.5e6)),
    ("Incident response in the first 72 hours", "No excess", "No excess", "No excess"),
    ("Option to buy higher cover", "Up to " + money(500_000, ngn=50e6), "Up to " + money(2_000_000, ngn=150e6), "Up to " + money(7_500_000, ngn=500e6) + ", or custom"),
]


def limits_table():
    rows = "\n".join(
        f'              <tr><th scope="row">{r}</th><td>{a}</td><td class="is-featured">{b}</td><td>{c}</td></tr>'
        for r, a, b, c in COVER_LIMITS
    )
    return f"""        <div class="table-wrap">
          <table class="table table-plans table-limits">
            <thead>
              <tr>
                <th scope="col"><span class="sr-only">Cover</span></th>
                <th scope="col"><b>$250,000</b><span>Limit a year</span></th>
                <th scope="col" class="is-featured"><b>$1,000,000</b><span>Limit a year</span></th>
                <th scope="col"><b>$3,000,000</b><span>Limit a year</span></th>
              </tr>
            </thead>
            <tbody>
{rows}
            </tbody>
          </table>
        </div>"""


# ---------------------------------------------------------------- Cover
rows = [
    ("Attackers took over an account, a system or an API key and stole money", "The money lost, up to your limit"),
    ("Ransomware locked your systems", "Investigation, recovery and restoring your data"),
    ("Customer or staff data was leaked", "Investigation, legal advice, notifying customers and data protection regulators, and regulatory costs where the law allows"),
    ("Your systems went down after an attack", "Income lost after the first 12 hours"),
    ("Any covered incident", "Incident responders from the first call"),
]
rows_html = "\n".join(f"              <tr><th scope=\"row\">{a}</th><td>{b}</td></tr>" for a, b in rows)
excl = [
    "Losses caused by a critical issue we flagged that wasn't fixed by its due date",
    "Fraud carried out or approved by an owner or director",
    "Attacks that started before your protection started",
    "War, and outages of national power, telecoms or internet networks",
    "Fines the law doesn't allow to be insured",
    "Lost, stolen or damaged devices",
    "Crypto assets",
]
excl_html = "\n".join(f'            <li><span class="tick tick-x">{icon("x")}</span>{e}</li>' for e in excl)
basics = [
    "Ogbon is connected to your web and mobile apps, APIs, cloud and code",
    "MFA is enforced on all admin and cloud accounts",
    "No critical issue is left open past its due date",
    "Payments above your set limit need dual approval",
    "Backups are immutable and restore-tested every quarter",
    "Incidents are reported to us within 72 hours",
]
basics_html = "\n".join(f"          <li>{b}</li>" for b in basics)
cover = f"""    <div class="frame">
      <section class="page-hero" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">If an attacker gets through, <span>we&nbsp;pay</span></h1>
          <p>A refund guarantee with every product. <br class="br-wide">Add insurance and we pay for the&nbsp;loss.</p>
          {BACKED.format(cls=" backed-hero")}
        </div>
      </section>
    </div>

    <section class="section" id="refund" aria-labelledby="folds-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="folds-title"><span>Two kinds of protection</span> A refund with every product, and insurance if you add it</h2></div>
        <div class="cards">
          <article class="card choice">
            <span class="badge">{icon("shield")}</span>
            <h3>Refund guarantee</h3>
            <p class="choice-price">With every product</p>
            <p>If an attacker gets through while you're on Ogbon, we refund the platform fees you paid in the 12 months before the&nbsp;attack.</p>
            <p class="fine">It starts once Ogbon is on all your systems, you've remediated what we found and your security score reaches 80 out of&nbsp;100.</p>
          </article>
          <article class="card choice is-featured">
            <span class="badge badge-pink">{icon("money")}</span>
            <h3>Insurance</h3>
            <p class="choice-price">Add to any plan</p>
            <p>We pay for the money lost, lost income, ransomware recovery, data breach costs and incident response, up to your limit. Priced by quote from your size, industry and security&nbsp;score.</p>
            <a class="btn btn-primary btn-sm" data-email="Sales: insurance quote" href="#contact">Get an insurance quote</a>
          </article>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="covered-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="covered-title"><span>What insurance covers</span> What happened, and what we pay for</h2></div>
        <div class="table-wrap">
          <table class="table">
            <thead><tr><th scope="col">What happened</th><th scope="col">What we pay for</th></tr></thead>
            <tbody>
{rows_html}
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="section section-tight" id="limits" aria-labelledby="limits-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="limits-title"><span>Insurance limits</span> Pick the limit that fits your business</h2></div>
{limits_table()}
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="excl-title">
      <div class="wrap split" style="align-items:start">
        <div>
          <h2 class="dv-h2" id="excl-title"><span>What insurance doesn't cover</span> The main exclusions</h2>
          <p class="lead">The full list is in your&nbsp;agreement.</p>
        </div>
        <ul class="checks" style="margin-top:0">
{excl_html}
        </ul>
      </div>
    </section>

    <section class="section section-tight" id="claims" aria-labelledby="claims-title">
      <div class="wrap">
        <div class="dv-head">
          <h2 class="dv-h2" id="claims-title"><span>We already hold most of the evidence</span> so claims are paid fast</h2>
          <p class="dv-sub">We check your systems every day, so a claim needs little extra from&nbsp;you.</p>
        </div>
        <div class="cards cards-3">
          <article class="card"><span class="badge">{icon("clock")}</span><h3>Same day for small claims</h3><p>{tbd("Incident response costs, and confirmed losses up to " + money(5_000, True, 500_000) + ", are paid the day you claim.")}</p></article>
          <article class="card"><span class="badge badge-pink">{icon("file")}</span><h3>Larger claims in weeks</h3><p>A decision within 15 working days of getting all documents, and payment within 5 working days of&nbsp;approval.</p></article>
          <article class="card"><span class="badge badge-lilac">{icon("chat")}</span><h3>Decided by people</h3><p>AI helps us gather the evidence. People decide every claim, and a person explains any refusal in&nbsp;writing.</p></article>
        </div>
      </div>
    </section>

    <section class="section section-tight" id="giveback" aria-labelledby="giveback-title">
      <div class="wrap split">
        <div>
          <h2 class="dv-h2" id="giveback-title"><span>The security giveback</span> Unused cover comes back to you</h2>
          <p class="lead">{tbd("If the part of your price that pays for cover isn't used for claims during the year, we give 10% of it back to you. We earn more when you stay safe, so we have no reason to refuse a fair claim.")}</p>
        </div>
        <div class="panel panel-pink">
          <ul class="flow" aria-label="How the giveback can be used">
            <li><span class="badge">{icon("shield")}</span><span>Extra pentests<small>On the systems you choose</small></span></li>
            <li><span class="badge badge-blue">{icon("code")}</span><span>Fixes done for you<small>By our security team</small></span></li>
            <li><span class="badge badge-lilac">{icon("money")}</span><span>A lower price<small>Taken off your renewal</small></span></li>
          </ul>
        </div>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="basics-title">
      <div class="wrap">
        <div class="dv-head">
          <h2 class="dv-h2" id="basics-title"><span>Staying protected</span> Six basics, each green or red on your dashboard</h2>
          <p class="dv-sub">Your refund guarantee and insurance start once Ogbon is installed across all your systems, you've remediated what we found and your security score reaches 80 out of&nbsp;100. To keep them on, keep your score there and these six basics in place. Each one shows as green or red on your&nbsp;dashboard.</p>
        </div>
        <ol class="basics">
{basics_html}
        </ol>
        <div class="note"><span class="badge badge-blue">{icon("clock")}</span><p>If something falls behind, we'll tell you and give you time to fix it before it affects your&nbsp;protection.</p></div>
        <p class="fine">The refund guarantee and Ogbon insurance are warranties under your Ogbon agreement, not insurance policies. {region("For customers in Africa, insurance is backed by Casava, an insurer licensed by NAICOM in Nigeria.", "In the US and UK, insurance will be backed by insurers licensed in each country; contact sales for start dates.")} You'll get the full warranty terms before you&nbsp;sign.</p>
        <p class="fine"><a class="link" href="/cover-terms">Read the terms in plain words {icon("arrow")}</a></p>
      </div>
    </section>
{cta()}
"""

# ---------------------------------------------------------------- Cover terms, in plain words
COVER_TERMS_INTRO = (
    "This is what Ogbon's refund guarantee and insurance promise, in plain words. Your Ogbon agreement has the full legal wording, and it "
    "wins if the two ever differ. You'll get it before you sign."
)
COVER_TERMS = [
    ("What they are", [
        "The refund guarantee comes with every Ogbon product. Insurance is an option you add. Both are warranties "
        "from " + legal.ENTITY + ". Neither is an insurance policy, and Ogbon is not an insurer.",
        "For customers in Africa, Ogbon insurance is backed by Casava, an insurer licensed by the National Insurance "
        "Commission (NAICOM) in Nigeria. For customers in the US and UK, it will be backed by insurers licensed in those "
        "countries. Contact sales for start dates.",
    ]),
    ("The refund guarantee", [
        "If an attacker gets through while you're on an Ogbon plan, we refund the platform fees you paid in the 12 months "
        "before the attack.",
        "It applies only if, when the attack happened, Ogbon was installed across all your systems, you had remediated what "
        "we found by the due dates, your security score was at or above 80 out of 100, "
        "the six basics were in place, and you report the attack within 72 hours.",
    ]),
    ("What we pay for", [[f"{a}: {b[0].lower() + b[1:]}." for a, b in rows]]),
    ("How much we pay", [
        "Each insurance limit has a total for the year, and lower limits for stolen money and lost income. The standard "
        'limits are on the <a class="link" href="/cover#limits">cover page</a>, in the currency you are billed in.',
        "You pay the first part of each loss (the excess). There is no excess for incident response in the first 72 hours.",
    ]),
    ("What we don't pay for", [[e + "." for e in excl]]),
    ("When protection starts", [
        "Your refund guarantee, and your insurance if you added it, start once all three of these are true:",
        ["Ogbon is installed across all your systems: cloud accounts, code, apps and staff laptops.",
         "You've remediated what we found.",
         "Your security score reaches 80 out of 100."],
        "Your dashboard shows when you get there. Attacks that start before then aren't covered.",
    ]),
    ("Staying protected", [
        "To stay protected, keep your security score at or above 80 out of 100 and these six basics in place. Each one shows as "
        "green or red on your dashboard:",
        [b + "." for b in basics],
        "If something falls behind, we'll tell you and give you time to fix it before it affects your protection.",
    ]),
    ("Making a claim", [
        [
            "Tell us within 72 hours of finding an attack, " + region("on WhatsApp, by phone", "by email") + " or from your dashboard.",
            "We've been checking your systems every day, so we already hold most of the evidence. We only ask for what we don't have.",
            "Small, clear claims are paid the same day: incident response costs, and confirmed losses up to " + money(5_000, True, 500_000) + ".",
            "For larger claims we decide within 15 working days of getting all documents, and pay within 5 working days of approval.",
            "People decide every claim. If we refuse all or part of a claim, a person explains why in writing.",
            "If you disagree, someone who wasn't involved in the first decision reviews it. [Independent dispute route].",
        ],
    ]),
    ("The security giveback", [
        "If the part of your price that pays for cover isn't used for claims during the year, we give 10% of it back "
        "to you. You choose how to use it: extra pentests, fixes done by our security team, or money off your renewal.",
    ]),
    ("Your price", [
        "Your price depends on your team size, industry and security score. Fix more, and you pay less at renewal. If "
        "your score drops, we tell you first and give you time to fix things before it affects your renewal price.",
    ]),
    ("Changing or ending your cover", [
        [
            "You can move to a bigger plan at any time. Your new limits start the same day, and your score and history carry over.",
            "You can cancel at the end of any billing period. Your cover ends when your subscription ends.",
            "Attacks that started before your protection started aren't covered.",
        ],
    ]),
]


# ---------------------------------------------------------------- Pricing
YES = f'<span class="yes" aria-label="Included">{icon("check")}</span>'
NO = '<span class="no" aria-label="Not included">·</span>'
# ---- Pricing: each product priced on its own, grouped the way the dashboard is (Find, Understand, Fix, Train), plus
# insurance. Prices in US dollars for every country. None = not set yet: shows a highlighted [$__].
PICKER = [
    {"key": "pentest", "group": "Find", "name": "AI Pentesting", "price": "pentest", "once": True,
     "unit": "per root domain or asset, one time",
     "desc": "AI agents attack your web and mobile apps and APIs the way a real attacker would. Our security team proves every finding.",
     "qty": {"one": "root domain or asset", "many": "root domains or assets", "options": [1, 2, 3, 5, 10]},
     "chips": ("Tests", ["Web apps", "Mobile apps", "APIs"]),
     "includes": ["Every finding proven by our security team", "Proof of concept, steps to reproduce and remediation guidance", "Retests after remediation",
                  "A report for your auditors", "Findings ranked by the money and data at risk"]},
    {"key": "surface", "group": "Find", "name": "Attack surface", "price": "surface", "unit": "per asset a month",
     "desc": "External attack surface management: every internet-facing asset, discovered and scanned every day.",
     "qty": {"one": "asset", "many": "assets", "options": [1, 3, 5, 10, 25]},
     "chips": ("Alerts in", ["Email", "Slack", "Teams", "WhatsApp"]),
     "includes": ["Every domain, subdomain, app and API found", "Scanned every day", "Alerts the day a new exposure appears",
                  "Leaked credentials and exposed secrets", "Issues ranked by the money and data at risk"]},
    {"key": "cctv", "group": "Understand", "name": "CCTV for cyberattacks", "price": "cctv", "unit": "a month",
     "desc": "A recording of what happens across your systems and every pentest, kept where attackers can't change it.",
     "chips": ("Records", ["Apps", "Cloud", "Laptops", "Pentests"]),
     "includes": ["Replay any incident step by step", "Every pentest recorded", "Evidence for responders, claims and auditors",
                  "Kept where attackers can't change it"]},
    {"key": "ogbon1", "group": "Fix", "name": "ogbon-1", "price": "ogbon1", "unit": "per device a month",
     "desc": "Our security model writes each remediation, from a code change to a cloud configuration, and your team approves it.",
     "qty": {"one": "device", "many": "devices", "options": [5, 10, 25, 50, 100]},
     "chips": ("Works in", ["Ogbon Harness", "GitHub", "GitLab", "Mac and Windows"]),
     "includes": ["Remediation for code, cloud and endpoints", "Pull requests your team reviews", "Retest after every remediation",
                  "Runs on one GPU, even on your own servers"]},
    {"key": "drills", "group": "Train", "name": "Security drills", "price": "drills", "unit": "per person a month",
     "desc": "Phishing simulations by email, SMS, WhatsApp, voice calls and deepfakes, with just-in-time training for anyone who falls for one.",
     "qty": {"one": "person", "many": "people", "options": [10, 25, 50, 100, 250]},
     "chips": ("Drills by", ["Email", "SMS", "WhatsApp", "Phone calls", "Deepfakes"]),
     "includes": ["A new simulation every month", "Just-in-time training the moment someone clicks", "Results by team",
                  "Evidence for your auditors"]},
    {"key": "insurance", "group": "Protect", "name": "Insurance", "quote": True, "unit": "by quote",
     "desc": "Pays for stolen money, data breach costs and fines where the law allows, up to your limit. Priced from your size, industry and security score.",
     "limits": ["Up to $250,000 a year", "Up to $1,000,000 a year", "Up to $3,000,000 a year", "Higher limits"],
     "includes": ["Stolen funds after an account takeover or a leaked key", "Ransomware investigation and recovery",
                  "Data breach costs, notifications and fines where the law allows", "Income lost while your systems are down",
                  "Small, clear claims paid the same day"]},
]


def picker_html():
    import json
    rail, panels, groups = [], [], []
    for p in PICKER:
        if p["group"] not in groups:
            groups.append(p["group"])
    for g in groups:
        rail.append(f'<p class="pk-group">{g}</p>')
        for p in (x for x in PICKER if x["group"] == g):
            first = p["key"] == PICKER[0]["key"]
            rail.append(f'<button type="button" class="pk-item{" is-active" if first else ""}" data-pk-show="{p["key"]}" aria-controls="pk-{p["key"]}">'
                        f'<span>{p["name"]}</span><span class="pk-switch" data-pk-switch="{p["key"]}" role="switch" aria-checked="false" aria-label="Add {p["name"]}"></span></button>')
    for i, p in enumerate(PICKER):
        if p.get("quote"):
            price = '<span class="pk-amt">By quote</span>'
            ctl = ('<label class="pk-ctl"><span class="sr-only">Insurance limit</span><select data-pk-opt="insurance">'
                   + "".join(f"<option>{x}</option>" for x in p["limits"]) + "</select></label>")
        else:
            price = f'<span class="pk-amt">{price_text(p["price"])}</span><span class="pk-unit">{tbd(p["unit"])}</span>'
            ctl = ""
            if p.get("qty"):
                q = p["qty"]
                ctl = (f'<label class="pk-ctl"><span class="sr-only">How many</span><select data-pk-qty="{p["key"]}">'
                       + "".join(f'<option value="{n}">{n} {q["one"] if n == 1 else q["many"]}</option>' for n in q["options"]) + "</select></label>")
        chips = ""
        if p.get("chips"):
            label, items = p["chips"]
            chips = f'<div class="pk-chips"><p>{label}</p><ul>' + "".join(f"<li>{x}</li>" for x in items) + "</ul></div>"
        inc = "".join(f'<li><span class="tick">{icon("check")}</span><span>{x}</span></li>' for x in p["includes"])
        panels.append(f'''<div class="pk-panel" id="pk-{p["key"]}" data-pk-panel="{p["key"]}"{"" if i == 0 else " hidden"}>
            <div class="pk-main">
              <h3>{p["name"]}</h3>
              <p class="pk-desc">{p["desc"]}</p>
              <p class="pk-price">{price}</p>
              {ctl}
              <button type="button" class="btn btn-outline pk-add" data-pk-add="{p["key"]}">{icon("check")}<span>Add to selection</span></button>
              {chips}
            </div>
            <div class="pk-inc"><p class="pk-inc-head">Includes</p><ul class="checks">{inc}</ul></div>
          </div>''')
    js = {"prices": PRICES, "products": [{k: p.get(k) for k in ("key", "name", "price", "unit", "quote", "once", "qty")} for p in PICKER]}
    return f'''<div class="pk" data-picker>
          <nav class="pk-rail" aria-label="Products">{"".join(rail)}</nav>
          {"".join(panels)}
          <aside class="pk-est" aria-live="polite">
            <p class="pk-est-head">Your estimate</p>
            <p class="pk-empty" data-pk-empty>Switch on a product to see your&nbsp;estimate.</p>
            <div class="pk-total" data-pk-totalbox hidden><span class="pk-total-amt" data-pk-total></span><span class="pk-total-unit">a month</span><p class="pk-total-note" data-pk-note></p></div>
            <ul class="pk-lines" data-pk-lines></ul>
            <p class="pk-small">{WITH_EVERY_PRODUCT}</p>
            <button type="button" class="btn btn-primary pk-cta" data-pricing="" data-pk-cta>Get started</button>
            <p class="pk-small">Or <a href="/report">start with a free security report</a>.</p>
          </aside>
          <script type="application/json" id="pk-data">{json.dumps(js)}</script>
        </div>'''


ENTERPRISE_POINTS = [
    "Many companies, countries or business units",
    "Insurance limits above $3,000,000",
    "A named security adviser",
    "Security questionnaires and vendor onboarding",
    "ogbon-1 on your own servers",
    "Audit evidence for SOC 2, ISO 27001, GDPR" + region(" and NDPA", ""),
]


def price_list_html():
    groups = []
    for p in PICKER:
        if p["group"] not in [g for g, _ in groups]:
            groups.append((p["group"], []))
        dict(groups)[p["group"]].append(p)
    notes = {"Find": "Map and test your attack surface.", "Understand": "Forensic replay of every incident.",
             "Fix": "Remediate what we find.", "Train": "Build your team's security awareness.", "Protect": "Get paid if an attack gets through."}
    body = ""
    for g, items in groups:
        body += f'<tr class="pl-group"><th scope="rowgroup" colspan="3"><b>{g}</b><span>{notes.get(g, "")}</span></th></tr>'
        for p in items:
            body += (f'<tr><th scope="row">{p["name"]}</th><td>{tbd("a year, limits from $250,000" if p.get("quote") else p["unit"])}</td>'
                     f'<td>{"By quote" if p.get("quote") else price_text(p["price"])}</td></tr>')
    return f'''<div class="table-wrap"><table class="table table-pricelist">
            <thead><tr><th scope="col">Product</th><th scope="col">Unit</th><th scope="col">Price</th></tr></thead>
            <tbody>{body}</tbody></table></div>'''


pricing = f"""    <div class="frame">
      <section class="page-hero theme-purple" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">Pay only for the products <span>you&nbsp;need</span></h1>
          <p>Every one comes with our refund&nbsp;guarantee.</p>
        </div>
      </section>
    </div>

    <section class="section pk-sec" aria-labelledby="pk-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="pk-title"><span>Choose your products</span> Each one has its own price</h2></div>
        {picker_html()}
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="ent-title">
      <div class="wrap">
        <div class="ent">
          <div class="ent-main">
            <p class="eyebrow">Enterprise</p>
            <h2 class="dv-h2" id="ent-title"><span>Everything else</span> scoped to&nbsp;you</h2>
            <p class="lead">Pricing built around your organisation, with insurance limits to&nbsp;match.</p>
            <button class="btn btn-primary" type="button" data-pricing="Enterprise">Talk to sales</button>
            <p class="fine">Custom monthly or annual contract.</p>
          </div>
          <ol class="ent-list">{"".join(f'<li><span class="mono">{i:02d}</span><b>{x}</b></li>' for i, x in enumerate(ENTERPRISE_POINTS, 1))}</ol>
        </div>
      </div>
    </section>

    <section class="section section-tight" id="price-list" aria-labelledby="pl-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="pl-title"><span>Price list</span> Every product, one&nbsp;price</h2></div>
        {price_list_html()}
        <p class="fine">Prices in US dollars for every country, before tax. Monthly products are billed monthly. AI pentests are paid before the test starts. Insurance is quoted from your size, industry and security&nbsp;score.</p>
      </div>
    </section>

    <section class="section section-tight" id="cover-limits" aria-labelledby="limits-title">
      <div class="wrap">
        <div class="dv-head">
          <h2 class="dv-h2" id="limits-title"><span>Insurance limits</span> Pick the limit that fits your business</h2>
          <p class="dv-sub">Insurance is priced by quote, from your size, industry and security score. These are the standard limits; higher ones are&nbsp;available.</p>
        </div>
{limits_table()}
        <p class="fine"><a class="link" href="/cover">See what insurance covers and what it doesn't {icon("arrow")}</a></p>
      </div>
    </section>
{cta()}
    <dialog class="modal" id="pricing-modal" aria-labelledby="pm-title">
      <form class="form" id="pricing-form" action="https://formspree.io/f/mqpqjwzn" method="post" novalidate>
        <input type="hidden" name="_subject" value="Pricing request">
        <div class="hp" aria-hidden="true"><label for="pm-gotcha">Leave this empty</label><input id="pm-gotcha" name="_gotcha" type="text" tabindex="-1" autocomplete="off"></div>
        <button class="modal-close" type="button" data-close aria-label="Close">{icon("x")}</button>
        <p class="eyebrow">Pricing request</p>
        <h2 class="modal-title" id="pm-title">Get Ogbon pricing</h2>
        <p class="modal-step" aria-live="polite">Step <span data-step-num>1</span> of 3</p>
        <div class="modal-bar" aria-hidden="true"><span></span><span></span><span></span></div>

        <fieldset class="modal-pane" data-pane="1">
          <legend>Your details</legend>
          <p class="modal-sub">Enter your work email and we'll send your pricing&nbsp;there.</p>
          <div class="field">
            <label for="pm-email">Work email</label>
            <input id="pm-email" name="email" type="email" autocomplete="email" placeholder="you@yourcompany.com" required>
          </div>
          <div class="modal-actions"><button class="btn btn-primary" type="button" data-next>Next</button></div>
        </fieldset>

        <fieldset class="modal-pane" data-pane="2" hidden>
          <legend>Your company</legend>
          <p class="modal-sub">This tells us which plan fits and what to&nbsp;check.</p>
          <div class="field">
            <label for="pm-company">Company name</label>
            <input id="pm-company" name="company" type="text" autocomplete="organization" required>
          </div>
          <div class="form-row">
            <div class="field">
              <label for="pm-staff">Number of staff</label>
              <select id="pm-staff" name="staff" required>{STAFF_OPTS}</select>
            </div>
            <div class="field">
              <label for="pm-industry">Industry</label>
              <select id="pm-industry" name="industry" required>{INDUSTRY_OPTS}</select>
            </div>
          </div>
          <div class="field">
            <label for="pm-country">Country</label>
            <select id="pm-country" name="country" required>{COUNTRY_OPTS}</select>
          </div>
          <div class="modal-actions"><button class="btn btn-outline" type="button" data-back>Back</button><button class="btn btn-primary" type="button" data-next>Next</button></div>
        </fieldset>

        <fieldset class="modal-pane" data-pane="3" hidden>
          <legend>What you need</legend>
          <p class="modal-sub">Pick what you'd like pricing&nbsp;for.</p>
          <input type="hidden" name="interest" value="">
          <div class="field">
            <span class="field-label">Products</span>
            <label class="check"><input type="checkbox" name="products" value="AI Pentesting"> AI Pentesting</label>
            <label class="check"><input type="checkbox" name="products" value="Attack surface"> Attack surface</label>
            <label class="check"><input type="checkbox" name="products" value="CCTV for cyberattacks"> CCTV for cyberattacks</label>
            <label class="check"><input type="checkbox" name="products" value="ogbon-1"> ogbon-1</label>
            <label class="check"><input type="checkbox" name="products" value="Security drills"> Security drills</label>
            <label class="check"><input type="checkbox" name="products" value="Insurance"> Insurance</label>
          </div>
          <div class="field">
            <label for="pm-phone">Phone number <span class="optional">(optional)</span></label>
            <input id="pm-phone" name="phone" type="tel" autocomplete="tel">
          </div>
          <div class="modal-actions"><button class="btn btn-outline" type="button" data-back>Back</button><button class="btn btn-primary" type="submit">Get pricing</button></div>
          <p class="form-error" role="alert" hidden>Something went wrong. Please try again, or email us at secure@ogbon.com.</p>
        </fieldset>
      </form>
      <div class="modal-done" role="status" hidden>
        <button class="modal-close" type="button" data-close aria-label="Close">{icon("x")}</button>
        <p class="eyebrow">Pricing request</p>
        <h2 class="modal-title">Thanks, we've got your request</h2>
        <p class="modal-sub" data-done-text></p>
        <div class="modal-actions"><button class="btn btn-primary" type="button" data-close>Done</button></div>
      </div>
    </dialog>
"""

# ---------------------------------------------------------------- Report an incident
timeline = [
    ("A responder calls you back", "Within 1 hour"),
    ("Investigators start work", "Within 4 hours"),
    ("You get the investigation report", "Within 10 working days"),
    ("Small, clear claims paid", "The same day"),
    ("Larger claims decided", "Within 15 working days of full documents"),
    ("Payment", "Within 5 working days of approval"),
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
        <div class="note"><span class="badge badge-blue">{icon("shield")}</span><p>Ogbon has been checking your setup every day, so we already have most of the evidence a claim needs. You won't have to prove what security you had in&nbsp;place.</p></div>
      </div>
    </section>
"""

# ---------------------------------------------------------------- About
about = f"""    <div class="frame">
      <section class="page-hero theme-deep" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">We protect companies that hold money <span>and&nbsp;data</span></h1>
          <p>Five years inside 100+ financial institutions <br class="br-wide">showed us where attackers get&nbsp;in.</p>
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
              <p>Before Ogbon, we built Mono, the Y Combinator-backed open banking API that lets apps connect to people's accounts. The financial institutions had no APIs for this, so we reverse-engineered how Africa's largest ones really work: their internet banking, mobile apps, logins, one-time passwords, statements and&nbsp;payments.</p>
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
              <p>Most organisations buy security and insurance separately. The security vendor doesn't pay when something goes wrong, and the insurer doesn't know how you're set up. Ogbon does both. We check your systems every day, ogbon-1 helps your teams find and fix gaps, and if an attack still gets through, we pay for the&nbsp;loss.</p>
              <p>Ogbon started in Lagos and works with businesses in {region("the US, the UK and across Africa", "the US and the UK")}. Ogbon means wisdom in&nbsp;Yoruba.</p>
            </div>
          </li>
        </ol>
        <div class="facts r-africa">
          <article class="card r-africa"><span class="badge">{icon("shield")}</span><h2 style="margin-top:18px">Partners</h2><p class="backed"><a href="https://casava.com/" target="_blank" rel="noopener" aria-label="Casava (opens in a new tab)"><img src="/assets/partners/casava.png" alt="Casava" width="112" height="27"></a></p><p>In Africa, our cover warranty is backed by Casava, an insurer licensed by NAICOM in Nigeria, and by a reinsurer. In the US and UK it will be backed by insurers licensed there. Investigations are carried out by our own experts.</p></article>
          <article class="card"><span class="badge badge-lilac">{icon("chat")}</span><h2 style="margin-top:18px">Contact</h2><p><a class="link" href="mailto:secure@ogbon.com">secure@ogbon.com</a><span class="r-africa"><br><a href="tel:+2347107144122">+234 710 714 4122</a></span><br>14B Grace Anjous Street, Lekki Phase 1, Lekki, Lagos&nbsp;State</p></article>
        </div>
      </div>
    </section>
{cta()}
"""


# ---------------------------------------------------------------- Penetration testing
pt_steps = [
    ("Map your attack surface", "Ogbon discovers your web and mobile apps, APIs, cloud services and forgotten subdomains, including the ones your team no longer tracks. Each one goes on a live inventory."),
    ("Attack it like a real attacker", "ogbon-1 runs the test: it explores each system, tries the techniques attackers use today, and chains low-severity flaws into real attack paths. It runs in hours, not weeks."),
    ("Prove every finding", "Our security team validates each finding by hand before it reaches you. You get only real, exploitable issues, each with proof, the steps to reproduce it and the money it puts at&nbsp;risk."),
    ("Remediate, then retest", "ogbon-1 prepares the remediation and your team approves it. We retest straight away and close the finding once the remediation is verified. Your report and score update on their&nbsp;own."),
]
pt_steps_html = "\n".join(
    f"""          <li class="step"><span class="step-num">{i}</span><div><h2>{h}</h2><p>{tbd(p)}</p></div></li>"""
    for i, (h, p) in enumerate(pt_steps, 1)
)
pt_scope = [
    ("Web apps", "Authentication, session management, payments and business logic."),
    ("APIs", "Partner and mobile APIs: broken object-level authorisation, excessive data exposure and missing rate&nbsp;limits."),
    ("Mobile apps", "Android and iOS apps, and the servers they talk&nbsp;to."),
    ("Cloud", "AWS, Google Cloud and Azure: misconfigurations, IAM roles and exposed&nbsp;services."),
    ("Internal network", "Lateral movement and privilege escalation once inside, tested&nbsp;safely."),
    ("AI and LLM apps", "Chatbots and AI features: prompt injection, data leaks and unsafe&nbsp;actions."),
]
pt_scope_html = "\n".join(f'          <article class="card"><h3 style="margin-top:0">{h}</h3><p>{p}</p></article>' for h, p in pt_scope)

pentesting = f"""    <div class="frame">
      <section class="page-hero theme-ink" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">AI pentesting, <span>proven by&nbsp;people</span></h1>
          <p>ogbon-1 attacks your products and networks, <br class="br-wide">and our team proves every&nbsp;finding.</p>
          <div class="hero-actions">
            <a class="btn btn-light" data-email="Book a demo: penetration testing" href="#contact">Get a demo</a>
            <a class="btn btn-ghost-light" href="/report">Get free security report</a>
          </div>
        </div>
      </section>
    </div>

    <section class="section" aria-labelledby="gap-title">
      <div class="wrap split">
        <div>
          <h2 class="dv-h2" id="gap-title"><span>Most of your systems have never been tested</span> Ogbon tests all of them, all year</h2>
          <p class="lead">A yearly pentest covers a few apps for a few weeks. Your team ships changes every day, and attackers test whatever you leave out. Ogbon covers all of it for less than a single traditional&nbsp;engagement.</p>
        </div>
        <div class="card card-illus" style="width:100%">{art("coverage")}<p style="margin-top:18px;color:var(--muted)">Systems a yearly pentest covers, against everything an attacker can&nbsp;reach.</p></div>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="how-pt-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="how-pt-title"><span>How an Ogbon pentest works</span> From your attack surface to a retested remediation</h2></div>
        <ol class="steps">
{pt_steps_html}
        </ol>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="proof-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="proof-title"><span>AI finds more</span> People prove what&nbsp;matters</h2></div>
        <div class="cards">
          <article class="card">
            <h3 style="margin-top:0">AI scanner on its own</h3>
            <ul class="checks" style="margin-top:18px">
              <li><span class="tick tick-x">{icon("x")}</span>Thousands of alerts for your team to sort through</li>
              <li><span class="tick tick-x">{icon("x")}</span>False alarms that waste engineering time</li>
              <li><span class="tick tick-x">{icon("x")}</span>No proof that an issue can really be used</li>
              <li><span class="tick tick-x">{icon("x")}</span>No idea what each issue could cost you</li>
            </ul>
          </article>
          <article class="card">
            <h3 style="margin-top:0">Ogbon</h3>
            <ul class="checks" style="margin-top:18px">
              <li><span class="tick">{icon("check")}</span>Only real, exploitable findings</li>
              <li><span class="tick">{icon("check")}</span>Proof and steps to reproduce each one</li>
              <li><span class="tick">{icon("check")}</span>Ranked by the money or data each one puts at risk</li>
              <li><span class="tick">{icon("check")}</span>A fix ready to approve, and a retest when it ships</li>
              <li><span class="tick">{icon("check")}</span><span>A recording of every test, to replay in <a class="link-inline" href="/cctv">CCTV</a></span></li>
            </ul>
          </article>
        </div>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="scope-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="scope-title"><span>What we test</span> Apps, APIs, cloud, networks and AI features</h2></div>
        <div class="cards cards-3">
{pt_scope_html}
        </div>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="pt-more-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="pt-more-title"><span>Pentesting is one part of the platform</span> Every new asset and release gets tested too</h2></div>
        <div class="cards cards-3">
          <a class="card prod" href="/attack-surface"><span class="badge">{icon("globe")}</span><span class="prod-go">{icon("arrow")}</span><b>Attack surface management</b><p>A live inventory of everything you expose, so every new asset gets&nbsp;tested.</p></a>
          <a class="card prod" href="/active-offense"><span class="badge">{icon("key")}</span><span class="prod-go">{icon("arrow")}</span><b>Active offense</b><p>The pentest keeps running on every release, new system and new attack&nbsp;method.</p></a>
          <a class="card prod" href="/cctv"><span class="badge">{icon("monitor")}</span><span class="prod-go">{icon("arrow")}</span><b>CCTV for cyberattacks</b><p>Every test recorded, so you can replay exactly what it did, step by&nbsp;step.</p></a>
        </div>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="reports-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="reports-title"><span>One pentest, three reports</span> For your engineers, your leadership and your auditors</h2></div>
        <div class="cards cards-3">
          <article class="card"><h3 style="margin-top:0">For engineers</h3><p>Each finding with proof, the steps to reproduce it and a remediation ready to&nbsp;review.</p></article>
          <article class="card"><h3 style="margin-top:0">For leadership</h3><p>Your risk in {region("dollars, pounds or naira", "dollars or pounds")}, how it is changing, and what your team remediated this&nbsp;month.</p></article>
          <article class="card"><h3 style="margin-top:0">For auditors</h3><p>A record of every test, finding, remediation and retest, ready for SOC 2, ISO 27001, PCI DSS{region(", GDPR, NDPA and <a class=\"link\" href=\"/cbn\">CBN&nbsp;reviews</a>", " and GDPR&nbsp;reviews")}.</p></article>
        </div>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="pt-cover-title">
      <div class="wrap split">
        <div>
          <h2 class="dv-h2" id="pt-cover-title"><span>The only pentest that comes with insurance</span> If an attacker gets through, we refund your fees</h2>
          <p class="lead">Every Ogbon plan comes with our refund guarantee: 12 months of platform fees back. Add insurance and we also pay for stolen money, data breach costs and fines where the law allows, and getting back to&nbsp;work.</p>
          <a class="link" href="/cover">How the refund and insurance work {icon("arrow")}</a>
        </div>
        <div class="card card-illus" style="width:100%">{art("cover")}<p style="margin-top:18px;color:var(--muted)">Insurance up to {money(3_000_000, ngn=200e6)} a year, depending on your&nbsp;limit.</p></div>
      </div>
    </section>

{cta_demo("See an AI pentest on your own&nbsp;systems", "We'll show you what ogbon-1 finds in your web apps, mobile apps and APIs, and how our team proves&nbsp;it.", "Book a demo: penetration testing")}
"""

# ---------------------------------------------------------------- Attack surface management
asm_finds = [
    ("Domains and subdomains", "Every domain you own and every subdomain under it, including the test and staging ones nobody&nbsp;tracks."),
    ("Web and mobile apps", "Customer apps, admin panels and back offices, and the servers your mobile apps talk&nbsp;to."),
    ("APIs", "Public, partner and mobile APIs, including old versions that still answer&nbsp;requests."),
    ("Cloud services", "Storage, databases, load balancers and functions on AWS, Google Cloud and Azure that the internet can&nbsp;reach."),
    ("Open ports and network services", "VPN gateways, remote access, databases and admin services exposed on your&nbsp;network."),
    ("Exposed secrets", "API keys, cloud keys and passwords left in public code, apps and files, before an attacker finds&nbsp;them."),
]
asm_finds_html = "\n".join(f'          <article class="card"><h3 style="margin-top:0">{h}</h3><p>{p}</p></article>' for h, p in asm_finds)
asm_steps = [
    ("Start from your domain", "Tell us your main domain. Ogbon finds everything connected to it: subdomains, certificates, cloud services, IP ranges and the apps and APIs behind&nbsp;them."),
    ("Scan every day", "Each asset is checked every day for vulnerabilities, misconfigurations, exposed secrets and services that shouldn't be&nbsp;public."),
    ("Alert the day something changes", "A new subdomain, an open port or a leaked key reaches your team the same day by email, Slack, Teams or&nbsp;WhatsApp."),
    ("Test it, then rank it", "New assets go straight into AI pentesting, and every issue is ranked by the money and data it puts at&nbsp;risk."),
]
asm_steps_html = "\n".join(
    f"""          <li class="step"><span class="step-num">{i}</span><div><h3>{h}</h3><p>{p}</p></div></li>"""
    for i, (h, p) in enumerate(asm_steps, 1)
)

attack_surface = f"""    <div class="frame">
      <section class="page-hero theme-ink" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">Everything you expose, <span>found and&nbsp;tested</span></h1>
          <p>A live inventory of everything you expose online. <br class="br-wide">Anything new gets tested the same&nbsp;day.</p>
          <div class="hero-actions">
            <a class="btn btn-light" data-email="Book a demo: attack surface management" href="#contact">Get a demo</a>
            <a class="btn btn-ghost-light" href="/report">Get free security report</a>
          </div>
        </div>
      </section>
    </div>

    <section class="section" aria-labelledby="asm-gap-title">
      <div class="wrap split">
        <div class="card card-illus" style="width:100%">{art("forgotten")}<p style="margin-top:18px;color:var(--muted)">The test server from 2019 that nobody remembers is often where an attack&nbsp;starts.</p></div>
        <div>
          <h2 class="dv-h2" id="asm-gap-title"><span>Attackers find what you forgot</span> Ogbon finds it first</h2>
          <p class="lead">Attackers scan the whole internet every day for forgotten servers, old APIs and open VPN gateways. Most breaches start on a system the security team didn't know was&nbsp;public.</p>
        </div>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="asm-finds-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="asm-finds-title"><span>What we discover</span> Every asset the internet can reach</h2></div>
        <div class="cards cards-3">
{asm_finds_html}
        </div>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="asm-how-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="asm-how-title"><span>How it works</span> From one domain to a live inventory</h2></div>
        <ol class="steps">
{asm_steps_html}
        </ol>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="asm-price-title">
      <div class="wrap split">
        <div>
          <h2 class="dv-h2" id="asm-price-title"><span>Pay for the assets you want watched</span> {price_text("surface")} per asset a month</h2>
          <p class="lead">Add AI pentesting, CCTV or ogbon-1 when you need them. {WITH_EVERY_PRODUCT}</p>
          <a class="link" href="/pricing">See pricing {icon("arrow")}</a>
        </div>
        <div class="card card-illus" style="width:100%">{art("cover")}<p style="margin-top:18px;color:var(--muted)">If an attacker gets in through an asset we watch, we refund your fees, or pay for the loss with&nbsp;insurance.</p></div>
      </div>
    </section>

{cta(dim="See what you expose to the&nbsp;internet", text="Enter your domain and we'll map what an attacker can see from the outside, and what it could cost&nbsp;you.")}
"""

# ---------------------------------------------------------------- Active offense
ao_triggers = [
    ("A new release", "Every deploy from GitHub, GitLab or Bitbucket starts a test of what changed, so a new flaw doesn't sit in production for&nbsp;months."),
    ("A new system", "When attack surface management finds a new app, API, server or open port, active offense tests it the same&nbsp;day."),
    ("A new attack method", "When a new exploit is published, we test your systems for it within days, before attackers&nbsp;arrive."),
    ("A remediation to verify", "Every fix is retested as soon as it ships. A finding is closed only when the retest&nbsp;passes."),
]
ao_triggers_html = "\n".join(f'          <article class="card"><h3 style="margin-top:0">{h}</h3><p>{p}</p></article>' for h, p in ao_triggers)

active_offense = f"""    <div class="frame">
      <section class="page-hero theme-ink" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">Pentesting that never <span>stops</span></h1>
          <p>We test every release, new system and attack method <br class="br-wide">the day it&nbsp;appears.</p>
          <div class="hero-actions">
            <a class="btn btn-light" data-email="Book a demo: active offense" href="#contact">Get a demo</a>
            <a class="btn btn-ghost-light" href="/report">Get free security report</a>
          </div>
        </div>
      </section>
    </div>

    <section class="section" aria-labelledby="ao-gap-title">
      <div class="wrap split">
        <div>
          <h2 class="dv-h2" id="ao-gap-title"><span>Attackers don't wait for your test window</span> Active offense tests all year</h2>
          <p class="lead">A yearly pentest is out of date after your next release. Active offense keeps ogbon-1 and our security team attacking your products and networks all year, the way a real attacker&nbsp;would.</p>
          <ul class="checks" style="margin-top:24px">
            <li><span class="tick">{icon("check")}</span>Tests start when you ship, not when the calendar says</li>
            <li><span class="tick">{icon("check")}</span>New attack methods tested across your systems within days</li>
            <li><span class="tick">{icon("check")}</span>Patterns across findings, so the same mistake stops coming back</li>
          </ul>
        </div>
        <div class="card card-illus" style="width:100%">{art("checks")}<p style="margin-top:18px;color:var(--muted)">Every system, checked every&nbsp;day.</p></div>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="ao-when-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="ao-when-title"><span>What starts a test</span> Four things set it off</h2></div>
        <div class="cards">
{ao_triggers_html}
        </div>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="ao-vs-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="ao-vs-title"><span>A yearly pentest tests a few systems once</span> Active offense tests every system all year</h2></div>
        <div class="cards">
          <article class="card">
            <h3 style="margin-top:0">Yearly pentest</h3>
            <ul class="checks" style="margin-top:18px">
              <li><span class="tick tick-x">{icon("x")}</span>A few systems, tested for a few weeks</li>
              <li><span class="tick tick-x">{icon("x")}</span>Out of date after the next release</li>
              <li><span class="tick tick-x">{icon("x")}</span>New attack methods wait until next year</li>
              <li><span class="tick tick-x">{icon("x")}</span>Retests booked and paid for separately</li>
            </ul>
          </article>
          <article class="card">
            <h3 style="margin-top:0">Active offense</h3>
            <ul class="checks" style="margin-top:18px">
              <li><span class="tick">{icon("check")}</span>Every product and network system, all year</li>
              <li><span class="tick">{icon("check")}</span>Tested on every release</li>
              <li><span class="tick">{icon("check")}</span>New attack methods tested within days</li>
              <li><span class="tick">{icon("check")}</span>Every remediation retested as it ships</li>
              <li><span class="tick">{icon("check")}</span><span>Every test recorded in <a class="link-inline" href="/cctv">CCTV</a></span></li>
            </ul>
          </article>
        </div>
      </div>
    </section>

{cta_demo("Keep the pentest&nbsp;running", "We'll show you how active offense tests your releases, new systems and new attack methods as they&nbsp;appear.", "Book a demo: active offense")}
"""

# ---------------------------------------------------------------- CCTV for cyberattacks
cctv_events = [
    ("02:14", "Login to the admin dashboard from a new country", ""),
    ("02:16", "New API key created by the same account", "warn"),
    ("02:19", "4,000 customer records read through the new key", "bad"),
    ("02:20", "Ogbon alert sent to your team and our responders", ""),
    ("02:31", "API key revoked and the account locked", "ok"),
    ("02:40", "Recording shared with the responder and the claims team", ""),
]
cctv_events_html = "\n".join(
    f'            <li class="{c}"><span class="rp-time">{t}</span><i aria-hidden="true"></i><span>{e}</span></li>' for t, e, c in cctv_events
)
cctv_uses = [
    ("Investigations", "Responders start from the recording, so they know how the attacker got in, what they touched and when, without&nbsp;guessing."),
    ("Claims", "The recording shows what happened and what it cost, so your claim needs less back and forth. <a class=\"link-inline\" href=\"/cover#claims\">How claims&nbsp;work</a>"),
    ("Audits", "A record of who did what in your systems, ready for SOC 2, ISO 27001" + region(", GDPR and NDPA&nbsp;reviews", " and GDPR&nbsp;reviews") + "."),
    ("Pentest proof", "Watch exactly what each Ogbon pentest did, step by step, and see that nothing was changed or&nbsp;harmed."),
]
cctv_uses_html = "\n".join(f'          <article class="card"><h3 style="margin-top:0">{h}</h3><p>{p}</p></article>' for h, p in cctv_uses)

cctv = f"""    <div class="frame">
      <section class="page-hero theme-ink" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">Replay every attack, <span>step by&nbsp;step</span></h1>
          <p>Your systems and every pentest, recorded <br class="br-wide">where attackers can't change&nbsp;it.</p>
          <div class="hero-actions">
            <a class="btn btn-light" data-email="Book a demo: CCTV" href="#contact">Get a demo</a>
            <a class="btn btn-ghost-light" href="/report">Get free security report</a>
          </div>
        </div>
      </section>
    </div>

    <section class="section" aria-labelledby="why-title">
      <div class="wrap split">
        <div>
          <h2 class="dv-h2" id="why-title"><span>After an attack, everyone asks what happened</span> CCTV has the answer on record</h2>
          <p class="lead">How did they get in? What did they touch? What did they take? Without a record, nobody can answer for sure, and every answer you find later costs more time and money. Ogbon keeps the record before you need&nbsp;it.</p>
        </div>
        <div class="card card-illus" style="width:100%">{art("cctv")}<p style="margin-top:18px;color:var(--muted)">Always recording, kept where an attacker can't reach&nbsp;it.</p></div>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="record-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="record-title"><span>What we record</span> Your systems, and every pentest we run</h2></div>
        <div class="cards">
          <article class="card">
            <h3 style="margin-top:0">Your systems</h3>
            <p>Logins, admin actions, API calls, and changes to your cloud and settings, from the tools you connect with read-only&nbsp;access.</p>
          </article>
          <article class="card">
            <h3 style="margin-top:0">Every pentest we run</h3>
            <p>A step-by-step replay of everything ogbon-1 did: each page it opened, each request it sent and the answer it got, what it found and what it left&nbsp;alone.</p>
          </article>
        </div>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="replay-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="replay-title"><span>Something looks wrong at 2am</span> Replay it, minute by minute</h2></div>
        <figure class="replay">
          <div class="rp-bar">
            <span class="rp-dot" aria-hidden="true"></span><span class="rp-label">Recording · api.yourcompany.com</span>
            <span class="rp-tag">Example</span>
          </div>
          <div class="rp-track" aria-hidden="true"><i style="left:8%"></i><i class="warn" style="left:22%"></i><i class="bad" style="left:41%"></i><i style="left:47%"></i><i class="ok" style="left:78%"></i><span class="rp-head" style="left:41%"></span></div>
          <ol class="rp-events">
{cctv_events_html}
          </ol>
          <figcaption>An example recording of an account takeover. Times are in your time&nbsp;zone.</figcaption>
        </figure>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="uses-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="uses-title"><span>What the recording is for</span> Investigations, claims, audits and pentest proof</h2></div>
        <div class="cards cards-4">
{cctv_uses_html}
        </div>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="safe-title">
      <div class="wrap split">
        <div>
          <h2 class="dv-h2" id="safe-title"><span>A recording is only useful if you can trust it</span> Kept where attackers can't reach it</h2>
          <p class="lead">An attacker who gets into your systems can delete your logs. They can't delete&nbsp;ours.</p>
        </div>
        <ul class="checks">
          <li><span class="tick">{icon("check")}</span>Stored outside your systems, so nobody inside them can change or delete it</li>
          <li><span class="tick">{icon("check")}</span>Read-only access to the tools you connect</li>
          <li><span class="tick">{icon("check")}</span><span>{tbd("Kept for [12 months], and you can export it at any time")}</span></li>
          <li><span class="tick">{icon("check")}</span>We record activity, not the content of your emails, chats or documents</li>
        </ul>
      </div>
    </section>

{cta_demo("See a recording of a pentest on your own&nbsp;systems", "We'll run ogbon-1 on your web or mobile app and replay every step it took, with what it&nbsp;found.", "Book a demo: CCTV")}
"""

# ---------------------------------------------------------------- ogbon-1 for engineers
ogbon1 = f"""    <div class="frame">
      <section class="page-hero theme-ink" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">Find and fix security gaps <span>across your organisation</span></h1>
          <p>Finds vulnerabilities and writes the remediation. <br class="br-wide">{money(50, True)} per device a&nbsp;month.</p>
          <div class="hero-actions">
            <a class="btn btn-light" href="https://my.ogbon.com">{icon("apple")}Download for Mac</a>
            <a class="btn btn-light" href="https://my.ogbon.com">{icon("windows")}Download for Windows</a>
          </div>
        </div>
      </section>
    </div>

    <section class="section" aria-labelledby="does-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="does-title"><span>What ogbon-1 does</span> Finds vulnerabilities, detects attacks and remediates them</h2></div>
        <ol class="cards cards-3">
          <li class="card"><span class="badge">{icon("monitor")}</span><h3>Finds vulnerabilities everywhere</h3><p>It scans your apps, cloud, servers, endpoints and CI/CD pipelines for what an attacker could exploit, like exposed secrets, misconfigurations and excessive&nbsp;privileges.</p></li>
          <li class="card"><span class="badge badge-pink">{icon("shield")}</span><h3>Detects attacks as they happen</h3><p>It watches for account takeover, anomalous logins and suspicious activity on your systems and devices, and joins related alerts into one incident for your&nbsp;team.</p></li>
          <li class="card"><span class="badge badge-lilac">{icon("check")}</span><h3>Remediates them</h3><p>ogbon-1 prepares the remediation, from a cloud configuration to a code change or a device policy. Your team approves it before it goes&nbsp;in.</p></li>
        </ol>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="where-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="where-title"><span>One model, wherever your teams work</span> Laptops, engineering, cloud and CI</h2></div>
        <div class="cards cards-4">
          <article class="card"><span class="badge">{icon("monitor")}</span><h3>Staff laptops</h3><p>Install the Ogbon app on Mac and Windows to protect company laptops from attacks and risky devices.</p></article>
          <article class="card"><span class="badge badge-pink">{icon("code")}</span><h3>Engineers</h3><p>Ogbon Harness, our desktop app, finds and fixes security issues while your engineers&nbsp;build.</p></article>
          <article class="card"><span class="badge badge-lilac">{icon("globe")}</span><h3>Cloud and servers</h3><p>Connect AWS, Google Cloud, Azure and Kubernetes with read-only access. ogbon-1 checks them every&nbsp;day.</p></article>
          <article class="card"><span class="badge badge-grey">{icon("plug")}</span><h3>CI and your tools</h3><p>Call the Ogbon API from your build pipeline or your own tools to check every release before it&nbsp;ships.</p></article>
        </div>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="covers-title">
      <div class="wrap">
        <div class="dv-head"><h2 class="dv-h2" id="covers-title"><span>What ogbon-1 covers</span> Your code, your cloud and attacks as they happen</h2></div>
        <div class="cov-grid">
          <article class="card cov">
            <span class="badge badge-blue">{icon("code")}</span>
            <h3>Code and apps</h3>
            <p>Before and after you ship</p>
            <dl class="cov-list">
              <div><dt>SAST</dt><dd>Code flaws, like injection and broken access checks</dd></div>
              <div><dt>SCA</dt><dd>Open-source libraries with known vulnerabilities</dd></div>
              <div><dt>Secrets</dt><dd>Hard-coded passwords and API keys</dd></div>
              <div><dt>SBOM</dt><dd>A full list of the software inside your apps</dd></div>
              <div><dt>DAST</dt><dd>Your web apps, mobile apps and APIs, tested from the outside</dd></div>
              <div><dt>Image scan</dt><dd>Container images, before they ship</dd></div>
            </dl>
          </article>
          <article class="card cov">
            <span class="badge">{icon("lock")}</span>
            <h3>Cloud and data</h3>
            <p>Your cloud and who can access it</p>
            <dl class="cov-list">
              <div><dt>CSPM</dt><dd>Risky settings in your cloud accounts</dd></div>
              <div><dt>KSPM</dt><dd>Kubernetes cluster settings</dd></div>
              <div><dt>CIEM</dt><dd>Accounts and roles with more access than they need</dd></div>
              <div><dt>DSPM</dt><dd>Where sensitive data lives and who can reach it</dd></div>
              <div><dt>CWPP</dt><dd>Servers and containers while they run</dd></div>
              <div><dt>AI-SPM</dt><dd>The AI tools and models your teams use</dd></div>
            </dl>
          </article>
          <article class="card cov">
            <span class="badge badge-pink">{icon("shield")}</span>
            <h3>Attacks and response</h3>
            <p>Spot and stop attacks as they happen</p>
            <dl class="cov-list">
              <div><dt>CDR</dt><dd>Suspicious activity in your cloud</dd></div>
              <div><dt>EDR</dt><dd>Laptops and servers, watched for attacks</dd></div>
              <div><dt>ITDR / UEBA</dt><dd>Hijacked accounts and unusual logins</dd></div>
              <div><dt>Device control</dt><dd>USB drives and other devices on company machines</dd></div>
              <div><dt>Threat intel</dt><dd>Known attackers' addresses and methods</dd></div>
              <div><dt>Correlation</dt><dd>Alerts from everywhere, joined into one incident</dd></div>
            </dl>
          </article>
        </div>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="score-title">
      <div class="wrap split">
        <div>
          <h2 class="dv-h2" id="score-title"><span>Part of your risk score</span> Ranked by the money each finding puts at risk</h2>
          <p class="lead">What ogbon-1 finds goes on the same fix list as the rest of your security. Your founders see the effect on the dashboard; your engineering and IT teams see the details in the Ogbon app.</p>
        </div>
        <div class="panel">
          <figure class="dash" aria-label="Example Ogbon fix list">
            <div class="dash-top"><span class="dash-domain">Fix list</span><span class="status status-warn">3 open</span></div>
            <div class="dash-list" style="padding-top:12px">
              <ul>
                <li><span>Missing access check on an endpoint<small>Code · {money(30_000, True, 12_000_000)} at risk</small></span><span class="status status-bad">Critical</span></li>
                <li><span>MFA off for cloud admins<small>Cloud · {money(45_000, True, 19_000_000)} at risk</small></span><span class="status status-warn">Fix</span></li>
                <li><span>Injection flaw in a search endpoint<small>Code · {money(20_000, True, 8_500_000)} at risk</small></span><span class="status status-warn">Fix</span></li>
              </ul>
            </div>
          </figure>
        </div>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="yours-title">
      <div class="wrap split">
        <div class="panel panel-pink">
          <ul class="flow" aria-label="Where ogbon-1 runs">
            <li><span class="badge">{icon("globe")}</span><span>Ogbon Platform<small>Hosted by us</small></span></li>
            <li><span class="badge badge-pink">{icon("lock")}</span><span>Your own servers<small>Your code never leaves your network</small></span></li>
            <li><span class="badge badge-lilac">{icon("monitor")}</span><span>A single GPU<small>Enough to run ogbon-1</small></span></li>
          </ul>
        </div>
        <div>
          <h2 class="dv-h2" id="yours-title"><span>Your code stays yours</span> We never use it to train our models</h2>
          <p class="lead">Run ogbon-1 on Ogbon Platform, or on your own servers if your code can't leave your network. It runs on a single&nbsp;GPU.</p>
        </div>
      </div>
    </section>

{cta()}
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
cover_terms = legal_page("Cover terms, <span>in plain words</span>", COVER_TERMS_INTRO, COVER_TERMS)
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

# ---------------------------------------------------------------- CBN cybersecurity framework (Nigerian banks and PSBs)
# The CBN Risk-Based Cybersecurity Framework and Guidelines for DMBs and PSBs (May 2024, in force July 1, 2024). Ogbon
# maps to the clauses it can test or evidence from the outside; the obligations stay with the bank. Never say Ogbon
# makes a bank compliant. The dashboard's CBN page (findings by clause, monthly report, incident form) is the product.
cbn_rows = [
    ("Section 2.2(iii), Appendix II 1.2(e)", "A third-party penetration test at least once a year, and more often for internet-facing financial apps",
     '<a class="link" href="/pentesting">AI Pentesting</a>, run continuously, with every finding validated by our security team'),
    ("Appendix II 1.1(a)", "An up-to-date inventory of every IT asset, on premises and in the cloud",
     '<a class="link" href="/attack-surface">Attack surface management</a> discovers every internet-facing asset and keeps the inventory current'),
    ("Appendix II 1.2(b)", "Vulnerability assessments reported to the steering committee and senior management every quarter",
     "Findings ranked by severity and money at risk, with a report ready for every quarter"),
    ("Appendix III 1.9(a) and (d)", "Remediation timelines by category, and confirmation that each fix worked",
     '<a class="link" href="/ogbon-1">ogbon-1</a> writes each remediation, every finding has a due date, and we retest until it passes'),
    ("Appendix III 3(b)", "Cyber drills and table-top exercises, run regularly",
     "Phishing simulations by email, SMS, WhatsApp, voice calls and deepfakes, with results for your auditors"),
    ("Appendix III 3(f)", "Forensic evidence gathered in a way that holds up",
     '<a class="link" href="/cctv">CCTV for cyberattacks</a> keeps a replay of every incident and pentest, outside your systems'),
    ("Section 2.3(viii)", "Insurance cover for technology risks you can insure",
     '<a class="link" href="/cover">Insurance</a> backed by Casava, an insurer licensed by NAICOM'),
    ("Appendix II 1.3(g)", "A cyber-threat intelligence report to CBN by the 5th of every month",
     "Prepared in your dashboard from your mapping, pentests and simulations, in the CBN template"),
    ("Section 5.0(v)", "Cyber incidents reported to CBN within 24 hours",
     "Our responders join within four hours, and your dashboard pre-fills the CBN incident report"),
]
cbn_rows_html = "\n".join(
    f'              <tr><th scope="row">{c}</th><td>{a}</td><td>{o}</td></tr>' for c, a, o in cbn_rows
)
cbn_reports = [
    ("file", "", "Monthly threat report", "Due to the Banking Supervision Department by the 5th. Ogbon fills each threat in CBN's template, with likelihood, impact and residual risk, ready to sign and send as a&nbsp;PDF."),
    ("clock", " badge-pink", "24-hour incident report", "We check your incident against the Appendix I definition, then pre-fill the CBN form with what we already know. You add the rest and send it on&nbsp;time."),
    ("check", " badge-lilac", "Yearly self-assessment", "Your self-assessment is due by February 28. A year of pentests, retests, simulations and incidents is kept together, ready to back up your&nbsp;answers."),
]
cbn_reports_html = "\n".join(
    f'          <article class="card"><span class="badge{b}">{icon(i)}</span><h3>{h}</h3><p>{p}</p></article>'
    for i, b, h, p in cbn_reports
)
cbn = f"""    <div class="frame">
      <section class="page-hero theme-ink" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">CBN cybersecurity, <span>mapped by clause</span></h1>
          <p>For banks and PSBs, with the monthly <br class="br-wide">reports CBN&nbsp;expects.</p>
          <div class="hero-actions">
            <a class="btn btn-light" data-email="Book a demo: CBN framework" href="#contact">Get a demo</a>
            <a class="btn btn-ghost-light" href="/report">Get free security report</a>
          </div>
        </div>
      </section>
    </div>

    <section class="section" aria-labelledby="why-title">
      <div class="wrap split">
        <div>
          <h2 class="h2" id="why-title">Built around the <span>2024 framework</span></h2>
          <p class="lead">Since July 1, 2024, every commercial, merchant, non-interest and payment service bank in Nigeria must meet CBN's minimum cybersecurity controls. Ogbon covers the controls that need testing from the outside, and keeps the evidence your examiners ask&nbsp;for.</p>
        </div>
        <ul class="checks">
          <li><span class="tick">{icon("check")}</span>Penetration testing validated by our security team</li>
          <li><span class="tick">{icon("check")}</span>A live inventory of every internet-facing asset</li>
          <li><span class="tick">{icon("check")}</span>Remediation deadlines, with a retest for every fix</li>
          <li><span class="tick">{icon("check")}</span>Insurance for technology risk, backed by Casava</li>
        </ul>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="clauses-title">
      <div class="wrap">
        <div class="head head-left"><h2 class="h2" id="clauses-title">Clause by <span>clause</span></h2></div>
        <div class="table-wrap">
          <table class="table table-cbn">
            <thead><tr><th scope="col">Clause</th><th scope="col">What CBN asks for</th><th scope="col">How Ogbon helps</th></tr></thead>
            <tbody>
{cbn_rows_html}
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="reports-title">
      <div class="wrap">
        <div class="head"><h2 class="h2" id="reports-title">Reports we prepare <span>for you</span></h2></div>
        <div class="cards cards-3">
{cbn_reports_html}
        </div>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="inside-title">
      <div class="wrap split">
        <div>
          <h2 class="h2" id="inside-title">What stays with <span>your team</span></h2>
          <p class="lead">Ogbon tests and monitors from the outside. These controls need access inside your network, so they stay with your team or your SOC&nbsp;provider.</p>
        </div>
        <ul class="checks">
          <li><span class="tick tick-x">{icon("x")}</span>24/7 monitoring through a security operations centre</li>
          <li><span class="tick tick-x">{icon("x")}</span>Quarterly internal vulnerability scans</li>
          <li><span class="tick tick-x">{icon("x")}</span>Logging, log retention and privileged access reviews</li>
          <li><span class="tick tick-x">{icon("x")}</span>Backups and restore tests</li>
        </ul>
      </div>
    </section>

    <section class="section section-tight" aria-labelledby="fintech-title">
      <div class="wrap split">
        <div>
          <h2 class="h2" id="fintech-title">Connecting a fintech <span>to a bank?</span></h2>
          <p class="lead">Under Section 4.7 and Appendix II 1.4, banks must assess every fintech and vendor that connects to them by API. An Ogbon report shows your latest pentest, the fixes we retested and your insurance, so the bank's review moves&nbsp;faster.</p>
        </div>
        <div class="card"><p class="fine" style="margin:0">Ogbon helps you meet the framework's requirements. It doesn't certify compliance, and the obligations under the framework stay with your institution. Confirm with your examiners how they treat each piece of&nbsp;evidence.</p></div>
      </div>
    </section>

{cta_demo("See your findings against each CBN&nbsp;clause", "We'll map your attack surface and show what we find, clause by&nbsp;clause.", "Book a demo: CBN framework")}
"""
PAGES = [
    ("index.html", "Ogbon | Cybersecurity & Cyber Insurance",
     "Cybersecurity with insurance built in, for digital businesses. Ogbon checks your systems every day and helps you fix them, and refunds your fees or pays for the loss if an attack gets through.",
     home, "index, follow", home_ld),
    ("report.html", "Free cybersecurity report for your company · Ogbon",
     "Find out what attackers can see about your company from the outside, and what it could cost you. It takes under 10 minutes and nothing gets installed.",
     report, "index, follow", ""),
    ("how-it-works.html", "How Ogbon works · Cybersecurity with insurance built in",
     "It starts with a free security report. Then connect your systems, fix what matters, add insurance if you want it, and Ogbon keeps watch every day.",
     how, "index, follow", ""),
    ("cover.html", "Refund guarantee and cyber insurance · Ogbon",
     "If an attacker gets through, Ogbon refunds 12 months of platform fees. Add insurance and we pay for stolen money, data breach costs and fines where the law allows, and getting back to work.",
     cover, "index, follow", ""),
    ("pricing.html", "Pricing: AI Pentesting from $1,000, attack surface from $500 a month · Ogbon",
     "Pay only for the Ogbon products you need: AI Pentesting, attack surface, CCTV for cyberattacks, ogbon-1 and security drills, each with a refund guarantee. Insurance by quote.",
     pricing, "index, follow", ""),
    ("incident.html", "Under attack? 24/7 emergency help · Ogbon",
     "Under attack? Contact Ogbon now, even if you're not sure it's an attack. A responder calls you back within an hour, 24 hours a day, 7 days a week.",
     incident, "index, follow", ""),
    ("ogbon-1.html", "ogbon-1: AI security for engineering and IT teams · Ogbon",
     "ogbon-1 is Ogbon's 30B security model. It finds and fixes security gaps across your apps, cloud, servers and laptops, on Mac and Windows or through the Ogbon API.",
     ogbon1, "index, follow", ""),
    ("cover-terms.html", "Refund guarantee and insurance terms · Ogbon",
     "What Ogbon's refund guarantee and insurance pay for, what they don't, how to stay protected and how claims work, in plain words.",
     cover_terms, "index, follow", ""),
    ("privacy.html", "Privacy policy · Ogbon",
     "How Ogbon collects, uses and protects personal data, and your rights under data protection law, including the NDPA, UK GDPR and GDPR.",
     privacy, "index, follow", ""),
    ("terms.html", "Terms of service · Ogbon",
     "The terms for using ogbon.com, the free security report and Ogbon's services.",
     terms, "index, follow", ""),
    ("pentesting.html", "AI penetration testing, proven by people · Ogbon",
     "Ogbon's AI pentesting tests your web and mobile apps, APIs and cloud every day. Our security team proves each finding, ranked by the money or data it puts at risk.",
     pentesting, "index, follow", ""),
    ("attack-surface.html", "Attack surface management · Ogbon",
     "Ogbon keeps a live inventory of every domain, app, API, cloud service and network service you expose, scans it every day and tests anything new the same day.",
     attack_surface, "index, follow", ""),
    ("active-offense.html", "Active offense: pentesting that never stops · Ogbon",
     "Active offense tests every release, new system and new attack method as it appears, and retests every remediation before closing it.",
     active_offense, "index, follow", ""),
    ("cbn.html", "CBN cybersecurity framework for banks and PSBs · Ogbon",
     "Ogbon maps to the CBN Risk-Based Cybersecurity Framework for banks and payment service banks: penetration testing, asset inventory, remediation, insurance, and the monthly and incident reports CBN expects.",
     cbn, "index, follow", ""),
    ("cctv.html", "CCTV for cyberattacks · Ogbon",
     "Ogbon records what happens across your systems and every pentest we run, so you can replay exactly what happened, step by step. The record is kept where attackers can't reach it.",
     cctv, "index, follow", ""),
    ("about.html", "About Ogbon · Cybersecurity with insurance built in",
     "Ogbon protects digital businesses. We help you fix the weaknesses attackers use, and cover the loss if an attack still gets through.",
     about, "index, follow", ""),
    ("report-results.html", "Your security report · Ogbon",
     "Your Ogbon security report.", results, "noindex, nofollow", ""),
    ("404.html", "Page not found · Ogbon", "There is nothing at this address.", notfound, "noindex", ""),
]

# Never leave one word alone on a last line: the last two words of each text block are joined
# with a no-break space (blocks end at a closing tag, or at an icon that follows the text).
LAST_GAP = re.compile(r">([^<>]*[^\s<>]) ([^\s<>]+)(?=\s*(?:</(?:p|li|th|td|summary|h1|h2|h3|small|b|span|a)>|<svg class=\"icon\"))")


def keep_last_words(doc):
    head, sep, body = doc.partition("<body>")
    return head + sep + LAST_GAP.sub(lambda m: f">{m.group(1)}&nbsp;{m.group(2)}", body)


# ---------------------------------------------------------------- Blog and newsroom (content in tools/posts.py)
import datetime
import posts as P

def long_date(d):
    return datetime.date.fromisoformat(d).strftime("%-d %B %Y")

def post_cards(items, base):
    return "\n".join(f"""          <a class="card card-illus post-card" href="/{base}/{x['slug']}">{art(x['art'], 'sm')}<p class="post-date">{long_date(x['date'])}</p><h3>{x['title']}</h3><p>{x['description']}</p><span class="link">Read {icon("arrow")}</span></a>""" for x in items)

def article_ld(x, base, kind):
    return "\n  <script type=\"application/ld+json\">" + json.dumps({
        "@context": "https://schema.org", "@type": kind, "headline": x["title"], "description": x["description"],
        "datePublished": x["date"], "dateModified": x["date"], "mainEntityOfPage": f"{SITE}/{base}/{x['slug']}",
        "image": f"{SITE}/assets/og/{base}/{x['slug']}.png?v={OG_V}",
        "author": {"@type": "Organization", "name": "Ogbon", "url": SITE},
        "publisher": {"@type": "Organization", "name": "Ogbon", "url": SITE, "logo": {"@type": "ImageObject", "url": f"{SITE}/apple-touch-icon.png"}},
    }, ensure_ascii=False) + "</script>"

def article(x, base, back, more):
    others = [o for o in more if o["slug"] != x["slug"]][:2]
    related = f"""
    <section class="section section-tight" aria-labelledby="more-title">
      <div class="wrap">
        <div class="head head-left"><h2 class="h2" id="more-title">More from the <span>{back.lower()}</span></h2></div>
        <div class="cards">
{post_cards(others, base)}
        </div>
      </div>
    </section>""" if others else ""
    who = "" if base == "newsroom" else f" · {P.AUTHOR}"
    return f"""    <article class="section post" aria-labelledby="page-title">
      <div class="wrap">
        <a class="link post-back" href="/{base}">{icon("arrow")} {back}</a>
        <p class="post-date">{long_date(x['date'])}{who}</p>
        <h1 class="post-title" id="page-title">{x['title']}</h1>
        <p class="lead post-lead">{x['description']}</p>
        <div class="post-art">{art(x['art'])}</div>
        <div class="post-body">
{tbd(x['body'].strip())}
        </div>
      </div>
    </article>
{related}
{cta()}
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
        <div class="cards cards-3 post-grid">
{post_cards(P.BLOG, "blog")}
        </div>
      </div>
    </section>
{cta()}
"""

press_facts = [
    ("Company", region("Ogbon Technology Solutions", "Ogbon Inc")),
    ("Registration", "BN 10040150, Corporate Affairs Commission, Nigeria", "r-africa"),
    ("Founders", "Prakhar Singh and Abdulhamid Hassan"),
    ("Started in", "Lagos, Nigeria"),
    ("Works in", "The US, the UK and across Africa"),
    ("What we do", "Cybersecurity with insurance built in"),
    ("Website", '<a href="/">ogbon.com</a>'),
]
press_files = [
    ("Logo for light backgrounds", "SVG", "/assets/logo.svg"),
    ("Logo for dark backgrounds", "SVG", "/assets/logo-light.svg"),
    ("Founders photo", "WEBP", "/assets/team/founders.webp"),
    ("Share image", "PNG", "/assets/og.png"),
]
newsroom = f"""    <div class="frame">
      <section class="page-hero theme-ink" aria-labelledby="page-title">
        <div class="wrap">
          <h1 id="page-title">Ogbon <span>newsroom</span></h1>
          <p>Ogbon announcements, plus our story, <br class="br-wide">key facts and logos for the&nbsp;press.</p>
        </div>
      </section>
    </div>

    <section class="section" aria-labelledby="news-title">
      <div class="wrap">
        <div class="head head-left"><h2 class="h2" id="news-title">Announcements</h2></div>
        <div class="cards post-grid">
{post_cards(P.NEWS, "newsroom")}
        </div>
      </div>
    </section>

    <section class="section section-tight" id="press-kit" aria-labelledby="kit-title">
      <div class="wrap">
        <div class="head head-left"><h2 class="h2" id="kit-title">Press <span>kit</span></h2></div>
        <div class="cards">
          <article class="card">
            <h3 style="margin-top:0">About Ogbon</h3>
            <p>{P.BOILERPLATE}</p>
            <dl class="press-facts">
{chr(10).join(f"              <div{f' class=\"{f[2]}\"' if len(f) > 2 else ''}><dt>{f[0]}</dt><dd>{f[1]}</dd></div>" for f in press_facts)}
            </dl>
          </article>
          <article class="card">
            <h3 style="margin-top:0">Logos and photos</h3>
            <ul class="press-files">
{chr(10).join(f'              <li><a href="{u}" download>{n}<span>{t}</span></a></li>' for n, t, u in press_files)}
            </ul>
            <h3>Press contact</h3>
            <p>For interviews, comments and anything else, email {tbd(f'<a href="mailto:{P.PRESS_EMAIL.strip("[]")}">{P.PRESS_EMAIL}</a>')}. We reply within one working&nbsp;day.</p>
          </article>
        </div>
      </div>
    </section>
"""

PAGES += [
    ("blog.html", "Blog · Ogbon",
     "How cyberattacks happen, how to find the gaps attackers use, and how to fix them. Practical guides from the Ogbon team.",
     blog, "index, follow", ""),
    ("newsroom.html", "Newsroom · Ogbon",
     "Announcements from Ogbon, plus our press kit: company description, key facts, logos, photos and press contact.",
     newsroom, "index, follow", ""),
]
PAGES += [(f"blog/{x['slug']}.html", f"{x['title']} · Ogbon", x["description"], article(x, "blog", "Blog", P.BLOG), "index, follow", article_ld(x, "blog", "BlogPosting")) for x in P.BLOG]
PAGES += [(f"newsroom/{x['slug']}.html", f"{x['title']} · Ogbon", x["description"], article(x, "newsroom", "Newsroom", P.NEWS), "index, follow", article_ld(x, "newsroom", "NewsArticle")) for x in P.NEWS]
(ROOT / "blog").mkdir(exist_ok=True)
(ROOT / "newsroom").mkdir(exist_ok=True)

for slug, title, desc, body, robots, ld in PAGES:
    out = keep_last_words(page(slug, title, desc, body, robots, ld))
    assert "—" not in out, f"em dash in {slug}"
    (ROOT / slug).write_text(out)
    print("wrote", slug)
