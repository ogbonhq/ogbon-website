"""Ogbon compared with other security companies: one page each at /compare/<slug>, and the list at /compare.
Each value comes from the company's own website, checked on CHECKED. True shows a tick, False a dash ("not on
their website"), and a string is shown as written. Keep the wording plain and fair: say what they do well.
"short" is the name used in the footer, where the column is narrow."""

CHECKED = "14 December 2026"

# Group, icon, rows. The keys match the cells in each company below.
ROWS = [
    ("Vulnerability discovery", "key", [
        ("asm", "Finds the domains, apps and APIs you have on the internet"),
        ("test", "Tests web and mobile apps and APIs the way an attacker would"),
        ("pentest", "A security team proves findings and runs penetration tests"),
    ]),
    ("Agent protection", "shield", [
        ("bots", "Blocks bots at signup, login and payment"),
        ("agents", "Tells AI agents apart from people and bots"),
        ("trusted", "Lets your customers' trusted AI agents in"),
        ("nocaptcha", "Never shows your customers a CAPTCHA"),
        ("signals", "Shows the signals behind every verdict"),
        ("live", "Shows each session and attack live, as it happens"),
        ("replay", "Replays each session, step by step"),
        ("devices", "Catches emulators, rooted and jailbroken phones"),
        ("anyhost", "Works with any host or CDN"),
    ]),
    ("Laptops", "monitor", [
        ("endpoint", "Blocks phishing and malware on team laptops"),
        ("sandbox", "Runs untrusted code and AI agents away from your keys"),
    ]),
    ("Getting started", "plug", [
        ("free", "Free plan"),
    ]),
]

# What Ogbon chooses to say for each kind of company, after "Choose Ogbon if".
US = {
    "bots": "you want bots and AI agents blocked, and you also want your apps and APIs tested every day and your team's laptops protected, from one dashboard.",
    "network": "you want bot and AI agent protection that works with any host or CDN, plus daily testing of your apps and APIs and protection for your team's laptops.",
    "testing": "you want daily testing with every finding proven by our team and fixed as a pull request, plus bot and AI agent protection and laptop protection.",
    "endpoint": "you want laptop protection built for engineers who run AI agents and packages, plus daily app and API testing and bot protection, from one dashboard.",
    "devsec": "you want every finding proven by our security team before you see it, bot protection that tells AI agents apart from people, and a sandbox for AI agents on your team's laptops.",
    "suite": "you want to start free and set it up yourself: daily app and API testing, bot and AI agent protection and laptop protection, from one dashboard.",
}

COMPANIES = [
    {
        "slug": "foil", "name": "Foil", "site": "usefoil.com", "kind": "AI agent detection",
        "intro": "Foil detects AI agents and malicious devices",
        "them": "you only need AI agent and bot detection, or you build AI agents and want Foil's agent browser.",
        "us": "bots",
        "cells": {"nocaptcha": True, "signals": False, "live": False, "replay": False, "devices": "Android and iOS SDKs", "anyhost": True,
                  "asm": False, "test": False, "pentest": False, "bots": True, "agents": True, "trusted": True,
                  "endpoint": False, "sandbox": False, "free": "Yes, 100 user sessions a month"},
    },
    {
        "slug": "aikido", "name": "Aikido", "site": "aikido.dev", "kind": "Developer security platform",
        "intro": "Aikido scans code, cloud and running apps",
        "them": "you want one tool for code, dependency, container and cloud scanning across your repositories, alongside AI pentests.",
        "us": "devsec",
        "cells": {"nocaptcha": False, "signals": False, "live": False, "replay": False, "devices": False, "anyhost": True,
                  "asm": True, "test": True, "pentest": "AI agent pentests", "bots": True, "agents": False, "trusted": False,
                  "endpoint": "Malicious packages and extensions on developer laptops", "sandbox": False, "free": "Yes, 2 users"},
    },
    {
        "slug": "group-ib", "name": "Group-IB", "site": "group-ib.com", "kind": "Threat intelligence and fraud",
        "intro": "Group-IB covers threat intelligence and fraud",
        "them": "you want a large threat intelligence team, digital risk protection and incident response from one provider.",
        "us": "suite",
        "cells": {"nocaptcha": False, "signals": False, "live": False, "replay": False, "devices": "Jailbreak and emulator detection", "anyhost": True,
                  "asm": True, "test": "Through its pentest services", "pentest": True, "bots": True, "agents": False,
                  "trusted": False, "endpoint": "Through Managed XDR", "sandbox": "Malware detonation for files", "free": False},
    },
    {
        "slug": "cloudflare", "name": "Cloudflare", "site": "cloudflare.com", "kind": "Network and bot management",
        "intro": "Cloudflare's network includes bot management",
        "them": "your sites already run through Cloudflare and you want bot management on the same network as your CDN and firewall.",
        "us": "network",
        "cells": {"nocaptcha": "Challenge pages when unsure", "signals": "A bot score and detection IDs", "live": "Bot traffic charts, mostly in real time", "replay": False, "devices": False, "anyhost": "Sites on Cloudflare's network",
                  "asm": "For sites on Cloudflare", "test": False, "pentest": False, "bots": True, "agents": True, "trusted": True,
                  "endpoint": "Web filtering in Cloudflare One", "sandbox": False, "free": "Yes, basic bot blocking"},
    },
    {
        "slug": "datadome", "name": "DataDome", "site": "datadome.co", "kind": "Bot and AI agent protection",
        "intro": "DataDome blocks bots and governs AI agents",
        "them": "you only need bot and AI agent protection, with options to charge AI crawlers for access.",
        "us": "bots",
        "cells": {"nocaptcha": "Its own CAPTCHA when unsure", "signals": False, "live": "A live view of threats across your traffic", "replay": False, "devices": "Android and iOS SDKs", "anyhost": True,
                  "asm": False, "test": False, "pentest": False, "bots": True, "agents": True, "trusted": True,
                  "endpoint": False, "sandbox": False, "free": "No, paid plans"},
    },
    {
        "slug": "human-security", "name": "HUMAN Security", "short": "HUMAN", "site": "humansecurity.com", "kind": "Bot and ad fraud protection",
        "intro": "HUMAN Security detects bots and AI agent fraud",
        "them": "you need bot protection together with ad fraud protection, at very large scale.",
        "us": "bots",
        "cells": {"nocaptcha": "Press-and-hold challenge when unsure", "signals": False, "live": "Traffic summaries in near real time", "replay": False, "devices": "Android and iOS SDKs", "anyhost": True,
                  "asm": False, "test": False, "pentest": False, "bots": True, "agents": True, "trusted": True,
                  "endpoint": False, "sandbox": False, "free": False},
    },
    {
        "slug": "kasada", "name": "Kasada", "site": "kasada.io", "kind": "Bot and AI agent protection",
        "intro": "Kasada blocks bots and verifies AI agents",
        "them": "you run a high-traffic online store and only need bot and AI agent protection, on an annual contract.",
        "us": "bots",
        "cells": {"nocaptcha": True, "signals": False, "live": False, "replay": False, "devices": False, "anyhost": True,
                  "asm": False, "test": False, "pentest": False, "bots": True, "agents": True, "trusted": True,
                  "endpoint": False, "sandbox": False, "free": False},
    },
    {
        "slug": "ipqualityscore", "name": "IPQualityScore", "short": "IPQS", "site": "ipqualityscore.com", "kind": "Fraud detection and IP intelligence",
        "intro": "IPQualityScore scores the fraud risk of IP addresses, emails, phone numbers and devices",
        "them": "you mainly want to check IP addresses, emails and phone numbers for fraud risk through an API, priced by the lookup. Its bot detection and device fingerprinting are on the Enterprise plan.",
        "us": "bots",
        "cells": {"nocaptcha": True, "signals": "A fraud score with proxy, VPN and Tor flags", "live": False, "replay": False, "devices": "Emulators on its Enterprise plan, with Android and iOS SDKs", "anyhost": True,
                  "asm": False, "test": False, "pentest": False, "bots": True, "agents": False, "trusted": False,
                  "endpoint": False, "sandbox": False, "free": "Yes, 1,000 lookups a month. Bot and device detection only on its Enterprise plan"},
    },
    {
        "slug": "akamai", "name": "Akamai", "site": "akamai.com", "kind": "Network and bot management",
        "intro": "Akamai's Bot Manager blocks bots and AI agents",
        "them": "your sites already run on Akamai and you want bot management on the same network as your CDN and firewall.",
        "us": "network",
        "cells": {"nocaptcha": "reCAPTCHA or a crypto challenge when unsure", "signals": "A bot score from 0 to 100", "live": "Real-time bot reports", "replay": False, "devices": "Mobile SDK", "anyhost": "Sites on Akamai's network",
                  "asm": "For APIs", "test": "For APIs", "pentest": False, "bots": True,
                  "agents": True, "trusted": True, "endpoint": "DNS and browser security", "sandbox": False, "free": False},
    },
    {
        "slug": "crowdstrike", "name": "CrowdStrike", "site": "crowdstrike.com", "kind": "Endpoint security",
        "intro": "CrowdStrike Falcon protects laptops and servers",
        "them": "you need endpoint detection and response for a large fleet of laptops and servers, with a managed threat hunting team.",
        "us": "endpoint",
        "cells": {"nocaptcha": False, "signals": False, "live": False, "replay": False, "devices": False, "anyhost": False,
                  "asm": True, "test": "Exposure scanning", "pentest": "Through CrowdStrike Services", "bots": False, "agents": False,
                  "trusted": False, "endpoint": True, "sandbox": "Malware analysis sandbox", "free": "No, free trial"},
    },
    {
        "slug": "hackerone", "name": "HackerOne", "site": "hackerone.com", "kind": "Bug bounty and pentesting",
        "intro": "HackerOne runs bug bounties and pentests",
        "them": "you want thousands of outside researchers testing your apps through a bug bounty programme.",
        "us": "testing",
        "cells": {"nocaptcha": False, "signals": False, "live": False, "replay": False, "devices": False, "anyhost": False,
                  "asm": "Asset inventory", "test": True, "pentest": True, "bots": False, "agents": False, "trusted": False,
                  "endpoint": False, "sandbox": False, "free": False},
    },
    {
        "slug": "detectify", "name": "Detectify", "site": "detectify.com", "kind": "Attack surface scanning",
        "intro": "Detectify scans your attack surface and web apps",
        "them": "you only need automated scanning of your attack surface and web apps.",
        "us": "testing",
        "cells": {"nocaptcha": False, "signals": False, "live": False, "replay": False, "devices": False, "anyhost": False,
                  "asm": True, "test": "Web apps and APIs", "pentest": False, "bots": False, "agents": False, "trusted": False,
                  "endpoint": False, "sandbox": False, "free": "Start for free"},
    },
]

for c in COMPANIES:
    assert set(c["cells"]) == {k for _, _, rows in ROWS for k, _ in rows}, c["slug"]
