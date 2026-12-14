"""Questions and answers at the bottom of each product page, shown on the page and sent as FAQPage data, so search
engines and AI assistants can quote a direct answer. Every answer restates what the product and pricing pages
already say: add nothing here that isn't true on those pages. Links use class="link"."""

PRODUCT_FAQ = {
    "agent-protection.html": ("Agent protection questions", "What people [[ask&nbsp;us]]", [
        ("What is Ogbon agent protection?",
         "Agent protection is Ogbon's bot and AI agent protection. It checks every signup, login, payment and API request for AI agents, "
         "automated browsers and tampered devices, and blocks the abuse before it costs you money. It works on your website, your Android "
         "and iOS apps and your API."),
        ("How does Ogbon tell an AI agent from a person?",
         "Ogbon checks three things on every request: whether the device or browser is what it claims to be, whether it has been seen on "
         "other accounts, and whether it behaves like a person or like software. The signals include headless and automated browsers, "
         "emulators, rooted and jailbroken phones, VPNs, proxies and data centre addresses, throwaway email domains, and forms filled "
         "faster than a person can type."),
        ("Does Ogbon use CAPTCHAs?",
         "No. AI agents solve CAPTCHAs in seconds. Ogbon checks every request in the background instead, so customers never solve a "
         'puzzle. Each request gets a verdict: allow, challenge or block. Read <a class="link" href="/blog/captcha-alternatives">what to '
         "use instead of CAPTCHAs</a>."),
        ("How do I add agent protection to my app?",
         "Add the Ogbon SDK to your signup, login and payment pages, with one line on your website, Android or iOS app. The SDK gives you "
         "a token for each action. Your server sends the token to Ogbon and gets a verdict, allow, challenge or block, in under 100 ms."),
        ("Which attacks does agent protection stop?",
         "Fake signups, free credit and trial abuse, promo code and one-time password guessing, credential stuffing and account takeover, "
         "API floods and scraping, and device fraud during identity checks and loan applications."),
        ("Can I let my customers' trusted AI agents in?",
         "Yes. You decide which AI agents to allow, which to challenge and which to block, by product and by risk. Read "
         '<a class="link" href="/blog/allow-trusted-ai-agents">how to let trusted AI agents in while blocking the rest</a>.'),
        ("How much does agent protection cost?",
         'The Free plan checks 1,000 user sessions a month. Startup is $500 a month with 50,000 user sessions, Pro is $1,000 a month with 100,000. Extra sessions cost '
         '$0.05 each on Startup and $0.03 on Pro. See <a class="link" href="/pricing">pricing</a>.'),
    ]),
    "vulnerability-discovery.html": ("Vulnerability discovery questions", "What people [[ask&nbsp;us]]", [
        ("What is Ogbon vulnerability discovery?",
         "Vulnerability discovery finds what attackers can exploit in your web and mobile apps, APIs and cloud. Ogbon maps every domain, "
         "app, API and cloud service you approve, and a swarm of AI agents tests each one the way an attacker would, every day. Our "
         "security team proves every finding, and ogbon-1 writes the fix."),
        ("How is it different from a yearly penetration test?",
         "Most companies test their security once or twice a year, and the next release changes what attackers can reach. Ogbon tests "
         "every day, and tests start when you ship from GitHub, GitLab or Bitbucket, so new code is tested the day it goes live. When a new "
         "attack method is published, we test your systems for it within days."),
        ("Are the findings checked by people?",
         "Yes. AI agents find the vulnerabilities, and our security team reproduces each one with a proof of concept before it reaches "
         "you, so you never chase a false alarm."),
        ("What does Ogbon test?",
         "Web and mobile apps, public and partner APIs, including routes your apps no longer call, cloud storage, keys and access "
         "settings, old subdomains and staging servers, payment limits and approvals, and sessions, one-time passwords and password resets."),
        ("How are vulnerabilities fixed?",
         "ogbon-1 writes the remediation as a pull request or a configuration change. Your team reviews it, and we retest once it ships."),
        ("Is the testing safe for my systems?",
         "Active tests run only on domains and networks you've verified with us, and every test is recorded."),
        ("Does it help with SOC 2, ISO 27001 and PCI DSS?",
         "Yes. Every finding comes with a report and evidence mapped to SOC 2, ISO 27001 and PCI DSS, for your auditors and your "
         "customers' security reviews."),
        ("How much does vulnerability discovery cost?",
         'The Free plan maps the attack surface of 1 asset. Pro is $1,000 a month with 1 asset, and each extra asset is $300 a month. See '
         '<a class="link" href="/pricing">pricing</a>.'),
    ]),
    "ogbon-os.html": ("Ogbon OS questions", "What people [[ask&nbsp;us]]", [
        ("What is Ogbon OS?",
         "Ogbon OS is endpoint security for team laptops. It's one app for every Mac, Windows and Linux laptop that blocks phishing, "
         "malware and malware callbacks, stops keys and tokens leaving the device, and runs untrusted code and AI agents in Safe run."),
        ("What is Safe run?",
         "Safe run is a throwaway virtual machine. Pull requests, packages, MCP servers and AI agents run in it with no access to keys, "
         "cookies or your office network, and it's deleted when they finish."),
        ("Can Ogbon OS stop AI coding agents and packages leaking keys?",
         "Yes. AWS keys, GitHub tokens and .env files are caught on their way out, whichever program sends them, and coding agents and "
         'MCP servers can run in Safe run, away from your keys. Read <a class="link" href="/blog/secure-ai-coding-agents">how to stop AI '
         "coding agents and MCP servers leaking your keys</a>."),
        ("How do we roll it out?",
         "Install it yourself or push it with Jamf, Intune or Kandji. Engineer and Staff profiles apply from your Entra ID or Okta groups, "
         "and each laptop checks in every 60 seconds."),
        ("Does it work when a laptop is offline?",
         "Yes. Blocking rules keep working when the laptop is offline."),
        ("Which plan includes Ogbon OS?",
         'Pro and Enterprise. See <a class="link" href="/pricing">pricing</a>.'),
    ]),
}
