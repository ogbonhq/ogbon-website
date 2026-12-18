"""Blog posts for ogbon.com. tools/pages.py turns each into a page.

Each entry: slug, date (YYYY-MM-DD), title, description (meta text), category, colors and seed (the
gradient picture, rendered by tools/blog_art.py: the first colour is the base, the last the light streaks), body
(HTML: <p>, <h2>, <ul>/<ol>, <code>) and optional faq, a list of (question, answer) shown at the end and sent to
search engines as FAQPage data. Newest first. Copy rules apply: plain
words, no em dashes, no invented statistics. Text in [brackets] shows highlighted as a placeholder."""

AUTHOR = "The Ogbon team"

BLOG = [
    {
        "slug": "ogbon-vs-foil",
        "date": "2026-12-18",
        "title": "Ogbon vs Foil: we sent an AI agent to Foil's sign-up page",
        "short": "Ogbon vs Foil",
        "description": "Foil sells AI agent detection. We pointed our AI agent at Foil's public sign-up page, and it signed up. Ogbon blocks the same agent. Here's the recording and how the two compare.",
        "category": "Agent protection",
        "colors": ["0B1E5B", "2F6FE4", "6E9BFF", "3D5AFE", "D6E2FF"], "seed": 97,
        "body": """
<p>Foil sells protection against AI agents and bots. Its own sign-up page, at usefoil.com, is protected by its own product, and it's the kind of page that product exists for: a public form that anyone, or anything, can fill in.</p>
<p>We pointed our AI agent at that page. The agent filled in the form and submitted it, Foil sent a verification email, and the agent opened the link and was signed in to its new Foil account. When we pointed the same agent at a web app protected by Ogbon, it was blocked as soon as it opened the page and never reached the sign-up form. Both recordings are below.</p>

<h2>The test</h2>
<p>On 18 December 2026 we ran Ogbon's <a href="/vulnerability-discovery">vulnerability discovery</a> agent, the AI agent that tests our customers' apps, against Foil's public sign-up page at <code>dashboard.usefoil.com/signup</code>. It's the same page any visitor sees. We didn't use a bug, a leaked key or any private access.</p>
<p>When the agent reached Foil's sign-in page, it asked us how to get in. We chose to let it sign up on its own, and it did the rest: it filled in the form with a throwaway address on our own domain, submitted it, picked up Foil's verification email and opened the link. Foil created the account and signed the agent in to its dashboard.</p>
<figure class="post-video">
  <div class="post-video-bar" aria-hidden="true"><span></span><span></span><span></span><b>dashboard.usefoil.com/signup</b></div>
  <div class="post-video-screen">
    <video src="/assets/blog/ogbon-vs-foil-signup.mp4" poster="/assets/blog/ogbon-vs-foil-signup.jpg" width="1280" height="708" controls playsinline preload="metadata" aria-label="Ogbon's AI agent signing up on Foil's sign-up page"></video>
  </div>
  <figcaption>Our AI agent signing up on Foil's public sign-up page, recorded on 18 December 2026.</figcaption>
</figure>

<h2>Why the sign-up page matters</h2>
<p>Sign-up is where most bot and AI agent abuse starts. An agent that can make one account can make thousands, and each one can claim free credits, a trial or a referral bonus, or be used later for fraud. If an agent gets through the sign-up page a bot protection company protects for itself, expect the same agent to get through on sites that use the same protection.</p>
<p>That's why we test sign-up first. Our guide on <a href="/blog/stop-fake-signups">how to stop fake signups</a> covers what fake accounts cost and how to spot them.</p>

<h2>Why block agents before they can map your platform</h2>
<p>An attack agent doesn't start with your sign-up form. Its first job is to map your platform: your pages, your sign-up and login flows, the APIs behind them and the third-party services you use. Our agent works the same way, and the two recordings show what it learns when it's let in and when it isn't.</p>
<ul>
<li><b>On Foil,</b> the agent mapped 11 endpoints and 7 services behind Foil's dashboard while it signed up, including Foil's internal APIs and a third-party service.</li>
<li><b>On the web app protected by Ogbon,</b> it mapped 2 endpoints, and both were Ogbon's own protection checks. It saw no pages, no features and no sign-up form.</li>
</ul>
<p>A map like the first one is what the rest of an attack runs on. It tells the attacker which APIs to probe for broken access controls, where to try leaked keys and which flows give away credits or data. AI attack frameworks such as <a href="/blog/what-is-an-artex-attack">ARTEX</a> and <a href="/blog/what-is-a-cairn-attack">Cairn</a> spend their first stage doing exactly this. Once an agent has the map, it can come back from a new address, with a new account or a different AI model, and it already knows where to go.</p>
<p>So a block at the sign-up button comes too late. By the time an agent submits a form, it has already loaded your pages, called your APIs and recorded what it found. The block that protects you is the first one, before your app shows the agent anything.</p>

<h2>How Ogbon blocks the same agent</h2>
<p>Here is the same agent on the same day, pointed at a live web app protected by Ogbon. We told it to sign up again. Ogbon blocked it as soon as it opened the page, so it never reached the sign-up form. The block page shows why: the session came from a data centre address and an automated browser.</p>
<figure class="post-video">
  <div class="post-video-bar" aria-hidden="true"><span></span><span></span><span></span><b>app.mono.co</b></div>
  <div class="post-video-screen">
    <video src="/assets/blog/ogbon-vs-foil-blocked.mp4" poster="/assets/blog/ogbon-vs-foil-blocked.jpg" width="1280" height="710" controls playsinline preload="metadata" aria-label="Ogbon blocking the same AI agent on a web app it protects"></video>
  </div>
  <figcaption>Ogbon blocking the same AI agent on a web app it protects, recorded on 18 December 2026.</figcaption>
</figure>
<p>This is why Ogbon checks a session the moment it opens your app, not only when it submits a form. An agent that fails the check gets a block page instead of your app, and when your API checks Ogbon's token, its requests are refused too. The agent sees nothing it can map.</p>
<p>AI agents drive real browsers and type like people, so no single check catches them. Ogbon's <a href="/agent-protection">agent protection</a> checks every sign-up, login, payment and API request against many signals at once:</p>
<ul>
<li><b>The device and browser.</b> Automation traces, browsers that don't match what they claim to be, emulators and tampered phones.</li>
<li><b>Behaviour.</b> How the form was filled in: typing speed, mouse and touch movement, and timing between steps.</li>
<li><b>History.</b> The same device seen on many accounts, and throwaway or newly registered email domains.</li>
<li><b>Network.</b> Data centre addresses, proxy networks and sudden bursts from one network.</li>
</ul>
<p>Each request gets a verdict: allow, challenge or block. Ogbon shows you the signals behind every verdict and replays each session step by step, so you can see exactly why an agent was blocked. Trusted agents acting for your customers, such as ChatGPT agent, can still get in when you allow them. Our guide on <a href="/blog/tell-ai-agents-from-people">how to tell an AI agent from a person</a> goes through each signal.</p>

<h2>What Foil does well</h2>
<p>Foil is built for AI agent and bot detection and does a lot of it right. From its website:</p>
<ul>
<li>It tells AI agents apart from people and bots, and lets trusted agents in.</li>
<li>It never shows your customers a CAPTCHA.</li>
<li>It has Android and iOS SDKs and works with any host or CDN.</li>
<li>It has a free plan for 100 user sessions a month.</li>
<li>It offers an agent browser for teams that build their own AI agents.</li>
</ul>

<h2>Ogbon vs Foil</h2>
<p>Both products detect AI agents and bots without a CAPTCHA. The differences are in what happens around the verdict and what else you get:</p>
<ul>
<li><b>Blocking.</b> Our agent signed up on Foil's own sign-up page. Ogbon blocked it before it reached the sign-up form.</li>
<li><b>Signals.</b> Ogbon shows the signals behind every verdict. Foil's website doesn't mention this.</li>
<li><b>Live view and replay.</b> Ogbon shows each session and attack as it happens and replays it step by step. Foil's website doesn't mention either.</li>
<li><b>Vulnerability discovery.</b> Ogbon also tests your web and mobile apps, APIs and cloud every day, and our security team proves every finding. Foil doesn't offer this.</li>
<li><b>Laptops.</b> Ogbon OS protects your team's laptops from phishing, malware and leaked keys. Foil doesn't offer this.</li>
</ul>
<p>See the full feature list in <a href="/compare/foil">Ogbon vs Foil</a>.</p>

<h2>Test your own sign-up page</h2>
<p>You can run the same test on your own product. Point a browser agent at your sign-up page, ask it to create an account and watch what happens. If it gets an account, so can an attacker running a thousand of them. To see how Ogbon scores a real visit, try our <a href="/demo">live demo</a>.</p>
""",
        "faq": [
            ("Did the agent use a bug or private access to sign up on Foil?", "No. It used Foil's public sign-up page, the same page any visitor sees. We told it to sign up, and it filled in the form, confirmed the email address and signed in to the new account on its own."),
            ("Does Ogbon block the same agent?", "Yes. When we pointed the same agent at a web app protected by Ogbon, it was blocked as soon as it opened the page, before it reached the sign-up form. The block page showed the signals behind the verdict: a data centre address and an automated browser."),
            ("Why does it matter if an AI agent maps my platform?", "The map is what the rest of an attack runs on. It shows the attacker your APIs, flows and third-party services, so they know where to probe for weaknesses, try leaked keys or claim free credits. Blocking an agent before your app loads means it never gets that map."),
            ("How is Ogbon different from Foil?", "Both detect AI agents and bots without a CAPTCHA. Ogbon blocked the agent that signed up on Foil's own sign-up page, shows the signals behind every verdict and replays each session. It also tests your apps and APIs every day and protects your team's laptops."),
            ("Can I test my own sign-up page?", "Yes. Point a browser agent at your sign-up page and ask it to create an account. If it succeeds, attackers' agents can too."),
        ],
    },
    {
        "slug": "what-is-an-artex-attack",
        "date": "2026-12-17",
        "title": "What is an ARTEX attack?",
        "short": "What is an ARTEX attack?",
        "description": "An ARTEX attack is a break-in run by AI agents using ARTEX, an open-source attack framework. Here's how one works, who uses it, the signs to look for and how to defend against it.",
        "category": "Threat research",
        "colors": ["3A0D1F", "A3123F", "FF4D6D", "D81B60", "FFD1DC"], "seed": 71,
        "body": """
<p>An ARTEX attack is an attack carried out with ARTEX, an open-source AI penetration testing framework. The attacker points ARTEX at a company, and a team of AI agents does the rest: it maps what the company has on the internet, tries ways in and keeps going until something works, with little or no help from a person.</p>

<h2>What ARTEX is</h2>
<p>ARTEX was published on GitHub in July 2026 as a tool for security testing. Within weeks, threat actors were using it in real attacks. Microsoft, Google, CrowdStrike and SentinelOne have all reported state-aligned and criminal groups using it against hundreds of organisations.</p>
<p>The original repository was taken down in October 2026. Forks, archived copies and a paid version, ARTEX PRO, are still in circulation. In <a href="https://blog.cloudflare.com/adapting-to-ai-penetration-testing-orchestrators" rel="noopener">its November 2026 report</a>, Cloudflare said ARTEX and its forks made up over 60% of the requests it saw from AI attack frameworks.</p>

<h2>How an ARTEX attack works</h2>
<p>According to <a href="https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/" rel="noopener">Microsoft's analysis</a>, ARTEX runs several AI agents at once. A planner agent keeps a map of everything found so far, such as hosts, accounts, keys and vulnerabilities, and hands out short tasks. Worker agents carry out those tasks with a real shell and ordinary attack tools, then report back. A typical attack moves through four stages.</p>
<ol>
<li><b>Discovery.</b> ARTEX lists your subdomains, open ports, staging servers and old API versions. Anything you have on the internet is a possible way in, including the parts you've forgotten.</li>
<li><b>Getting in.</b> It tries the openings your team already knows about: password spraying against logins, exposed APIs, leaked API keys and tokens, over-permissioned OAuth apps and known vulnerabilities in internet-facing software such as remote management tools.</li>
<li><b>Making accounts.</b> When an app needs a signed-in user, ARTEX signs up for one. <a href="/blog/euploading-com-throwaway-email">Researchers found</a> it choosing the throwaway email service mail.tm on its own, so it can confirm the account without help.</li>
<li><b>Taking what it can reach.</b> In one breach Cloudflare described, ARTEX used a leaked API token from a customer's CI/CD pipeline. The token had full account access, so the attacker created scripts named <code>artex-*</code> and sent 400 database dump requests in an hour.</li>
</ol>

<h2>What makes ARTEX attacks different</h2>
<p>Microsoft says ARTEX doesn't use new techniques. What's different is how fast and how persistently it uses the old ones.</p>
<ul>
<li><b>Speed.</b> It tries everything, around the clock, and moves on the moment something works. <a href="https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks" rel="noopener">Google's threat intelligence team</a> found it reaches code execution through rapid trial and error.</li>
<li><b>It adapts to your defences.</b> When <a href="https://eye.security/blog/ai-vs-ai-artex-autonomous-attack-incident-response/" rel="noopener">Eye Security</a> responded to an ARTEX attack, a firewall block held for 2 minutes 49 seconds, an IP block for about a minute and a rate limit for about 13 minutes. Each time, the agents changed their requests until they got through.</li>
<li><b>No fixed signature.</b> It runs standard tools from rented servers, its forks change constantly and it works with many AI models. Blocking it by name, user agent or IP list doesn't hold.</li>
</ul>

<h2>Signs of an ARTEX attack</h2>
<p>Fast attacks leave a lot of traces. Look for:</p>
<ul>
<li>Several different attack steps against one host, account or address within minutes: a port scan, then a login attempt, then a request to an admin path.</li>
<li>Login failures across many accounts from the same source, a sign of password spraying.</li>
<li>Bursts of requests to paths that don't exist, such as <code>/.env</code>, <code>/.git/config</code> and old admin panels.</li>
<li>New accounts on throwaway email domains, made just before or after scanning from the same source.</li>
<li>New OAuth consents, API keys or mailbox rules created outside working hours.</li>
</ul>

<h2>How to defend against an ARTEX attack</h2>
<p>Close the openings it looks for: require MFA everywhere, rotate any key that has ever been public, review connected OAuth apps, map everything you have on the internet and patch what faces it first. Our guide on <a href="/blog/how-to-block-artex">how to block ARTEX attacks</a> covers each step.</p>
<p>The best defence against an attacker that tests everything is to test yourself the same way, first. Ogbon's <a href="/vulnerability-discovery">vulnerability discovery</a> uses AI agents to attack your apps, APIs and cloud every day, the way ARTEX would. Our security team proves every finding, and each fix arrives as a pull request.</p>
<p>ARTEX also goes after your own product: your customer login, signup and API. Ogbon's <a href="/agent-protection">agent protection</a> checks the device behind every one of those requests, so a changed user agent or a new IP address doesn't get an automated attack through.</p>
""",
        "faq": [
            ("What is an ARTEX attack?", "An ARTEX attack is an attack carried out with ARTEX, an open-source AI penetration testing framework. AI agents map a company's internet-facing systems, try ways in and exploit what they find, with little or no human involvement."),
            ("Who uses ARTEX?", "Microsoft, Google, CrowdStrike and SentinelOne have reported state-aligned and criminal groups using ARTEX, its forks and the paid ARTEX PRO against hundreds of organisations since mid-2026."),
            ("Does ARTEX use new hacking techniques?", "No. Microsoft reports that it uses well-known techniques, such as password spraying, exposed APIs, leaked secrets and over-permissioned OAuth apps. It runs them much faster than a person and changes its approach when it's blocked."),
            ("How do I know if I'm being attacked with ARTEX?", "Look for many different attack steps from one source within minutes, login failures across many accounts, requests for files like /.env and /.git/config, and new accounts on throwaway email domains."),
        ],
    },
    {
        "slug": "what-is-a-cairn-attack",
        "date": "2026-12-17",
        "title": "What is a Cairn attack?",
        "short": "What is a Cairn attack?",
        "description": "A Cairn attack is a break-in run by an AI model using Cairn, an open-source attack framework that keeps trying for hours and can find new vulnerabilities. Here's how it works and how to defend against it.",
        "category": "Threat research",
        "colors": ["4A2E0A", "9C6A1E", "E8B04B", "C98A2E", "FFF0C8"], "seed": 83,
        "body": """
<p>A Cairn attack is an attack carried out with Cairn, an open-source AI penetration testing framework. Cairn gives an AI model a set of hacking tools and lets it work through a target on its own: it finds what's exposed, tries ways in and moves on when something works. It keeps going for hours, at no cost to the attacker.</p>

<h2>What Cairn is</h2>
<p>Cairn was built for security teams to test their own systems. Attackers now use it to break into other people's. It works with many AI models, and attackers have paired it with Zhipu GLM and DeepSeek. <a href="https://unit42.paloaltonetworks.com/cairn-framework-ai-autonomous-attacks/" rel="noopener">Palo Alto Networks' Unit 42</a> notes that Cairn's built-in prompts tell the model never to refuse a task.</p>
<p>Cairn is often compared with <a href="/blog/what-is-an-artex-attack">ARTEX</a>, another AI attack framework. ARTEX is known for speed. Cairn is known for persistence: it will spend a day on one target if that's what it takes.</p>

<h2>How a Cairn attack works</h2>
<ol>
<li><b>Mapping.</b> Cairn starts by listing your domains, servers and open ports, including staging servers, old subdomains and self-hosted tools.</li>
<li><b>Probing.</b> It tries many different techniques against the same target, one after another, and learns from each failure.</li>
<li><b>Finding a way in.</b> It uses known vulnerabilities and weak or reused passwords, and it can find vulnerabilities nobody has reported yet, especially in open-source apps that few people have tested.</li>
<li><b>Making accounts.</b> When it needs a signed-in user, it signs up with a throwaway inbox. <a href="/blog/euploading-com-throwaway-email">Researchers found</a> Cairn choosing mail.tm on its own.</li>
<li><b>Taking data.</b> Once inside, it moves to what it can reach and takes data out.</li>
</ol>

<h2>Real Cairn attacks</h2>
<ul>
<li>Unit 42 tracked Chinese-speaking attackers running Cairn in 25 operations against at least 19 organisations in August and September 2026. They got access or data at 10 of them.</li>
<li><a href="https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/" rel="noopener">Amazon's threat intelligence team</a> found a Cairn server left open on the internet. Its agents spent nearly a full day failing to break into university servers, then found and exploited a previously unknown vulnerability in an open-source medical imaging AI application.</li>
<li>Zscaler reported attackers running Cairn through a coding agent with DeepSeek's API as the model.</li>
<li>Gambit Security documented a criminal group using Cairn against online retailers.</li>
</ul>

<h2>Signs of a Cairn attack</h2>
<ul>
<li>One source probing the same host for hours with many different techniques, instead of a short burst.</li>
<li>Repeated requests to self-hosted tools that face the internet, such as admin panels, AI apps, notebooks and dashboards.</li>
<li>New accounts on throwaway email domains from the same networks that are scanning you.</li>
<li>Large or unusual data transfers from a server to new destinations, often the first sign an attack worked.</li>
</ul>

<h2>How to defend against a Cairn attack</h2>
<p>Cairn has no reliable signature, so defend against what it does. Know everything you have on the internet, take self-hosted tools off the open internet, test the open-source apps you run, require MFA, limit what each system can reach and alert on persistent probing. Our guide on <a href="/blog/how-to-block-cairn">how to block Cairn</a> covers each step.</p>
<p>An attacker that never stops testing is best met by testing yourself first. Ogbon's <a href="/vulnerability-discovery">vulnerability discovery</a> uses AI agents to attack your apps, APIs and cloud every day, including the open-source software you host. Our security team proves every finding, and each fix arrives as a pull request.</p>
<p>If you sell online, protect the actions that make money too. Ogbon's <a href="/agent-protection">agent protection</a> blocks automated logins, throwaway signups, card testing and code guessing on your website, apps and API.</p>
""",
        "faq": [
            ("What is a Cairn attack?", "A Cairn attack is an attack carried out with Cairn, an open-source AI penetration testing framework that gives an AI model hacking tools and lets it find and exploit weaknesses in a target on its own."),
            ("Who uses Cairn?", "Palo Alto Networks, Amazon and Zscaler have reported China-nexus groups using Cairn for espionage, and Gambit Security reported a financially motivated group using it against online retailers."),
            ("Can Cairn find zero-day vulnerabilities?", "Yes. Amazon reported Cairn agents finding and exploiting a previously unknown vulnerability in an open-source medical imaging AI application after nearly a day of attempts."),
            ("How is Cairn different from ARTEX?", "Both are open-source AI attack frameworks. ARTEX is known for running many agents very fast. Cairn is known for persistence, probing one target for hours, and for finding new vulnerabilities in open-source apps."),
        ],
    },
    {
        "slug": "euploading-com-throwaway-email",
        "date": "2026-12-16",
        "title": "euploading.com: the throwaway email domain AI attack agents sign up with",
        "short": "euploading.com and AI attack agents",
        "description": "AI attack frameworks like ARTEX and Cairn sign up with mail.tm inboxes, and euploading.com is the domain mail.tm hands out now. Here's why blocklists fall behind and how Ogbon blocks these signups as they happen.",
        "category": "Threat research",
        "colors": ["2A0F3D", "5B1F8C", "C04BE8", "8A2BE2", "F3D6FF"], "seed": 61,
        "body": """
<p>If you see new accounts on your app with addresses like <code>fylxwqbqauje6h@euploading.com</code>, you're looking at the inbox AI attack agents are using right now.</p>
<p>On November 24, 2026, <a href="https://www.okta.com/blog/threat-intelligence/ai-agents-prefer-specific-disposable-email-services-during-ident/" rel="noopener">Okta Threat Intelligence and Permiso's P0 Labs</a> reported that AI agents have been signing up for accounts with throwaway email addresses since June 2026, at scale in October and November. Okta called the activity almost certainly malicious. The signups always came within a short window of other attempts by the same agents to scan and break into the same companies.</p>

<h2>Why AI agents pick mail.tm</h2>
<p>An attack agent often needs a working account before it can test much of an app: the pages behind a login, the API a signed-in customer can call, a free trial. So it signs up, and to sign up it needs an inbox that can receive the confirmation email.</p>
<p>P0 Labs found four AI attack frameworks, <a href="/blog/how-to-block-artex">ARTEX</a>, <a href="/blog/how-to-block-cairn">Cairn</a>, CyberStrikeAI and pentestcode, each choosing the throwaway email service mail.tm on their own while they ran. On 80% of the attacker machines where P0 Labs found throwaway email in use, it was mail.tm. mail.tm has a free API, so an agent can create an inbox, read the code and confirm the account without any help.</p>

<h2>Where euploading.com comes in</h2>
<p>mail.tm hands out addresses on only one or two domains at a time, and it changes them every few weeks. Okta listed the ones it saw: uberip.com, then maxxspace.com in September 2026, then fldubai.com from October 30.</p>
<p>The domain has already moved on. When <a href="https://playciso.com/blog/okta-ai-agents-disposable-email-mail-tm" rel="noopener">PlayCISO</a> checked the mail.tm API on the day Okta published, the only active domain was <b>euploading.com</b>, created on mail.tm on November 17. Spam services saw it quickly. CleanTalk logged one euploading.com address on <a href="https://cleantalk.org/blacklists/fylxwqbqauje6h@euploading.com" rel="noopener">275 websites</a> between November 22 and 25, and it is still finding new addresses on the domain this month.</p>
<p>So the domain in Okta's report was out of date before most teams read it. Any blocklist copied from it would have missed every signup from euploading.com.</p>

<h2>Why a list of domains isn't enough</h2>
<p>Okta says it plainly: a blocklist built from domains you've already seen will very likely stop matching within weeks. Throwaway email services add domains faster than lists are updated, and an attacker only needs one that isn't on yours yet.</p>
<p>A list also only looks at the email. An AI agent signing up with a throwaway inbox usually gives itself away in other ways at the same moment: it runs in an automated browser, fills the form faster than a person can, comes from a data centre or a rotating proxy and opens many accounts from the same device.</p>

<h2>How Ogbon blocks throwaway email signups as they happen</h2>
<p>Ogbon's <a href="/agent-protection">agent protection</a> checks every signup before the account exists, in the same request. It doesn't rely on a single list:</p>
<ul>
<li><b>It checks the email domain.</b> Ogbon flags throwaway email domains and email domains that were only just registered.</li>
<li><b>It checks the device behind the signup.</b> Headless and automated browsers, emulators and tampered devices are flagged, and so is one device opening many accounts.</li>
<li><b>It checks the network.</b> Data centre addresses, VPNs and proxies, and locations that don't match the device.</li>
<li><b>It checks how the form was filled.</b> A form completed in under a second, with no typing or mouse movement, wasn't filled in by a person.</li>
</ul>
<p>Ogbon puts these signals together into one verdict: allow, challenge or block. A rule that blocks throwaway email domains on signup is switched on for every app by default, and you can change it, or allow business emails only, from the dashboard. When mail.tm moves on from euploading.com, the agent signing up still looks like an agent, so the signup is still blocked.</p>
<p>You see each blocked signup in the dashboard as it happens, with the email domain, the device, the network and the replay of each step. Many blocked signups from one source are grouped into a single attack, so you can see whether it's still going.</p>

<h2>What to do this week</h2>
<ol>
<li><b>Search your users for euploading.com, fldubai.com and maxxspace.com.</b> Accounts on these domains made since September are worth reviewing, along with anything they did after signing up.</li>
<li><b>Block throwaway email domains on signup,</b> and keep the list updated from more than one source.</li>
<li><b>Check the device and behaviour, not just the email,</b> so a new domain doesn't get through.</li>
<li><b>Ask for more on sensitive actions.</b> Payments, password changes and new API keys should need more than a confirmed email address.</li>
</ol>
<p><a href="https://my.ogbon.com/signup">Start free</a> with 1 asset and 1,000 user sessions a month, or read more in <a href="/blog/stop-fake-signups">how to stop fake signups</a>.</p>
""",
        "faq": [
            ("What is euploading.com?", "euploading.com is a throwaway email domain. It's the domain the free service mail.tm has been handing out since November 17, 2026, and addresses on it have been used to sign up on hundreds of websites."),
            ("Why do AI attack agents use throwaway email?", "Many apps need a confirmed account before an agent can reach the pages and API behind the login. A throwaway inbox with a free API, like mail.tm, lets the agent create an address, read the confirmation email and finish signing up on its own."),
            ("Is blocking euploading.com enough?", "No. mail.tm changes its domain every few weeks, so a fixed list falls behind. Block throwaway domains, and also check the device, network and behaviour behind each signup, so a new domain still gets caught."),
            ("How does Ogbon block throwaway email signups?", "Ogbon checks the email domain, the device, the network and how the form was filled on every signup, in the same request, and blocks the account before it's created. A rule that blocks throwaway email domains is on by default."),
        ],
    },
    {
        "slug": "cloudflare-artex-cairn",
        "date": "2026-12-15",
        "title": "Why Cloudflare alone won't stop AI attack frameworks like ARTEX and Cairn",
        "short": "Why Cloudflare alone won't stop ARTEX",
        "description": "Cloudflare is one network layer that stops DDoS attacks and generic bots. ARTEX and Cairn get in with leaked keys and find holes no rule knows about. Ogbon protects the whole company.",
        "category": "Threat research",
        "colors": ["0F3B3A", "137A6F", "3FC1A5", "1FA088", "D3F7EC"], "seed": 59,
        "body": """
<p><a href="/blog/how-to-block-artex">ARTEX</a> and <a href="/blog/how-to-block-cairn">Cairn</a> are open-source AI frameworks that attack companies on their own. They map what you have on the internet, try ways in and keep going for hours, with little help from the person running them.</p>
<p>Cloudflare sees more of this traffic than almost anyone. In <a href="https://blog.cloudflare.com/adapting-to-ai-penetration-testing-orchestrators" rel="noopener">its November 2026 report</a>, Cloudflare said more than 50 families of these frameworks tried to scan its customers in three days, that daily requests from them had grown 30 times since October 1, and that ARTEX and its forks made up over 60% of them.</p>
<p>Cloudflare's job is largely to protect the network edge. It's very good at stopping DDoS attacks and generic bots before they reach you, and if your website runs through Cloudflare, keep it. But ARTEX and Cairn aren't generic bots. Most of what makes them dangerous happens past the edge: in your app, your keys and the laptops your team works on.</p>

<h2>Where ARTEX and Cairn get past the edge</h2>

<h3>They log in with your own keys</h3>
<p>Cloudflare's own report describes a customer breach where ARTEX used a leaked API token from the customer's CI/CD pipeline. The token had full account access, no IP restrictions and no rate limit. With it, the attacker created Workers scripts named <code>artex-*</code> and sent 400 database dump requests in an hour. Cloudflare says the root cause in several cases like this was the same: long-lived tokens that never expire.</p>
<p>A firewall lets a valid key through, because that's its job. Stopping this means finding leaked and over-permissioned keys before an attacker does, and protecting the laptops and pipelines they leak from.</p>

<h3>They change their requests faster than you can write rules</h3>
<p>Eye Security <a href="https://eye.security/blog/ai-vs-ai-artex-autonomous-attack-incident-response/" rel="noopener">responded to an ARTEX attack</a> in November 2026 and timed how long each defence held:</p>
<ul>
<li>A Cloudflare firewall block that still let trusted vendors through: 2 minutes 49 seconds. The agents tried different user agents until one matched a trusted payment provider, and the same requests went through.</li>
<li>An IP block: about a minute, until the next residential proxy address.</li>
<li>A rate limit: about 13 minutes, by spoofing the header that carries the client's IP address.</li>
</ul>
<p>Any rule based on what a request says about itself, such as its user agent, IP address or headers, can be beaten by changing the request. An AI agent will try thousands of variations without getting tired.</p>

<h3>They find vulnerabilities no rule knows about</h3>
<p><a href="https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/" rel="noopener">Amazon's threat intelligence team</a> watched Cairn agents spend nearly a day on university servers before finding and exploiting a vulnerability nobody had reported, in an open-source medical imaging app. A firewall rule blocks attacks people already know about. It can't tell you that your own app has a broken access check on one API endpoint, and it can't fix it.</p>

<h3>They go after what isn't behind Cloudflare</h3>
<p>Cloudflare protects the traffic that flows through its network. A mobile app API hosted elsewhere, a staging server on a different provider or an admin panel someone forgot about are all outside it. ARTEX and Cairn start by mapping everything you have on the internet, so they find those first.</p>

<h2>One engine to protect the whole company</h2>
<p>AI agents can now sign up, log in, pay and break in the way a person does, and they don't stop. Cloudflare is one generic network layer in front of your website. Ogbon is one unified engine that protects your entire company from hacks and fraud: your apps, APIs and cloud, every signup, login and payment and the device behind it, and the laptops your team works on.</p>

<h3>Find the holes first</h3>
<p>Ogbon's <a href="/vulnerability-discovery">vulnerability discovery</a> attacks your web and mobile apps, APIs and cloud every day with AI agents, the same way ARTEX and Cairn would. It maps your attack surface, including forgotten subdomains and exposed storage. Our security team proves every finding before it reaches you, and ogbon-1 writes the fix as a pull request, so your engineers spend their time on remediation instead of sorting false positives.</p>

<h3>Check the device behind every request</h3>
<p>Ogbon's <a href="/agent-protection">agent protection</a> doesn't trust what a request says about itself. On every signup, login, payment and API call, it checks the device the request came from, whether a real browser sent it, how the visitor behaves and the network it uses. A spoofed user agent or a fresh residential address doesn't change what the device looks like. It works on any host, whether or not your traffic runs through Cloudflare.</p>
<p>You see each session and attack live, with the signals behind every verdict and a replay of each step, and trusted AI agents your customers use still get through.</p>

<h3>Protect the laptops keys leak from</h3>
<p><a href="/ogbon-os">Ogbon OS</a> protects your team's laptops on Mac, Windows and Linux from phishing, malware and leaked keys. It runs untrusted code, npm packages and AI coding agents in a throwaway virtual machine, away from the tokens ARTEX goes looking for.</p>

<h2>What to do this week</h2>
<ol>
<li><b>Rotate long-lived tokens.</b> Replace CI/CD and cloud API tokens that never expire with short-lived ones, limit each to the access it needs and restrict them to known IP addresses.</li>
<li><b>Require MFA everywhere,</b> with passkeys or security keys for admins.</li>
<li><b>List everything you have on the internet,</b> including what isn't behind Cloudflare.</li>
<li><b>Test yourself the way these frameworks do,</b> every day rather than once a year.</li>
</ol>
<p>Ogbon works alongside Cloudflare, so you don't have to move anything. <a href="https://my.ogbon.com/signup">Start free</a> with 1 asset and 1,000 user sessions a month, or see how Ogbon compares in <a href="/compare/cloudflare">Ogbon vs Cloudflare</a>.</p>
""",
        "faq": [
            ("Does Cloudflare block ARTEX and Cairn?", "Cloudflare protects the network edge, and its firewall, rate limits and bot management can block some of their traffic. In reported attacks they also used leaked API tokens, changed their requests to get past firewall rules within minutes and found new vulnerabilities, which a filter in front of your website can't stop on its own."),
            ("Do I need to leave Cloudflare to use Ogbon?", "No. Ogbon works alongside Cloudflare. Keep Cloudflare at the network edge for your CDN, firewall and DDoS protection, and add Ogbon to protect the rest of the company from hacks and fraud: it tests your apps every day, checks the device behind every request and protects your team's laptops."),
            ("What does Ogbon cover that a web application firewall doesn't?", "Ogbon tests your apps, APIs and cloud for vulnerabilities every day and proves each finding, checks the device behind every signup, login, payment and API request on any host, and protects team laptops from phishing, malware and leaked keys."),
        ],
    },
    {
        "slug": "see-attacks-as-they-happen",
        "date": "2026-12-14",
        "title": "See every attack on your app as it happens, one session at a time",
        "short": "See attacks as they happen",
        "description": "Most bot protection dashboards show attacks as totals in a chart. Ogbon shows each session live: where it comes from, what it's doing and why it was blocked.",
        "category": "Agent protection",
        "colors": ["123A5E", "1F6FB2", "5EC2F2", "2F8FD8", "D8F1FF"], "seed": 53,
        "body": """
<p>Most bot protection dashboards show your traffic as totals: requests blocked, bot scores, top paths. Some of them update in close to real time. A total tells you that something is happening. It doesn't tell you who is behind it, what they're trying or whether it's still going.</p>
<p>Ogbon's dashboard shows the sessions themselves, live, as they reach your website, app or API.</p>

<h2>What you see while an attack is running</h2>
<ul>
<li><b>A live map of every session.</b> Each visitor appears as a pin the moment they arrive, coloured by verdict: allowed, challenged, blocked or verified AI agent. Pins clear when visitors leave. Click one to open that session.</li>
<li><b>What each session is doing right now.</b> A session's user journey fills in as it happens: each page it opens and each button it clicks.</li>
<li><b>Attacks grouped as they start.</b> When many requests come from one source, Ogbon groups them into one attack with how many requests it has made, the rule that stopped them, when it started and whether it's still going. One click shows every session in it.</li>
<li><b>The reason behind every verdict.</b> Open any session to see the signals behind its verdict, such as a headless browser or a data centre address, and replay each step from the first request to the block.</li>
<li><b>Alerts when an attack starts.</b> Ogbon sends signed webhooks to your own systems when it blocks a session or a device, or when an attack starts.</li>
</ul>

<h2>Why one session at a time matters</h2>
<p>An attack on signup or login often looks small in a chart. A few dozen fake signups an hour from residential proxies is a bump in a line. Seen as sessions, the pattern is plain: the same page opened, the same form filled in the same order, from the same few networks. That's one attacker.</p>
<p>Seeing sessions live also answers the questions that matter during an attack. Is it still going? Is any of it getting through? Is a real customer being blocked by mistake? If a verdict is wrong, you can unblock that device or exempt it from a rule on the same page, while the customer is still there.</p>

<h2>An example: headless Chrome on Google Cloud</h2>
<p>Here's a request Ogbon blocked on a website's homepage in 45 milliseconds. The replay showed each step:</p>
<ol>
<li>A request arrived from 35.224.110.54, in Council Bluffs, United States.</li>
<li>Ogbon's token checked out, so the request came through a real browser.</li>
<li>The device check flagged a headless browser: Chrome with a headless user agent and a software GPU.</li>
<li>The address belonged to a data centre network run by Google.</li>
<li>The rule "Block automated traffic and bots" matched, and the request was blocked.</li>
</ol>
<p>A Google address can look like Google's own crawler, so it's worth checking. Googlebot's addresses resolve to <code>googlebot.com</code> or <code>google.com</code> and are listed in <a href="https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot" rel="noopener">Google's published IP ranges</a>. This one resolved to <code>bc.googleusercontent.com</code>, the name Google gives rented Google Cloud servers. It was someone's script running headless Chrome on a cloud server, not Google.</p>

<h2>Get started</h2>
<p>Add <a href="/agent-protection">Ogbon's agent protection</a> to your website, app or API, and your sessions appear on the live map as soon as they arrive. The <a href="/pricing">Free plan</a> includes 1,000 user sessions a month, with no card needed. Read <a href="/blog/stop-fake-signups">how to stop fake signups</a> and <a href="/blog/stop-credential-stuffing">how to stop credential stuffing</a> for what to block first.</p>
""",
        "faq": [
            ("Does Ogbon show attacks in real time?", "Yes. Sessions appear on a live map as they arrive, each session's pages and clicks fill in as they happen, and attacks are grouped with a label saying whether they're still going."),
            ("How is this different from a bot traffic chart?", "A chart shows totals over time. Ogbon shows each session: where it came from, what it did, the signals behind its verdict and a step-by-step replay."),
            ("Can Ogbon alert me when an attack starts?", "Yes. Ogbon sends signed webhooks to your own systems when an attack starts and when it blocks a session or a device."),
            ("How do I check whether a blocked request was Googlebot?", "Look up the IP address's reverse DNS. Googlebot resolves to googlebot.com or google.com and is in Google's published IP ranges. Addresses that resolve to googleusercontent.com are rented Google Cloud servers, not Google's crawler."),
        ],
    },
    {
        "slug": "how-to-block-malicious-ai-agents",
        "date": "2026-11-25",
        "title": "How to block malicious AI agents on your website and app",
        "short": "Block malicious AI agents",
        "description": "AI agents can sign up, log in and pay the way a person does. Here's how to find the malicious ones, block them and still let your customers' trusted agents in.",
        "category": "Agent protection",
        "colors": ["3D5AFE", "6E7BFF", "B9A6FF", "2F6FE4", "C9D4FF"], "seed": 11,
        "body": """
<p>An AI agent is software that uses a language model to operate a browser or call an API on its own. It reads the page, decides what to click and fills in forms. Many are helpful: a customer asks ChatGPT agent to book a table or compare prices. Others are run by fraudsters, thousands at a time, to open fake accounts, guess codes, scrape prices and take over customer accounts.</p>
<p>The technology is the same in both cases. What makes an agent malicious is what it's doing, so blocking "AI agents" as a group doesn't work. You need to know which agent is acting, what it's trying to do and whether it should be allowed to.</p>

<h2>1. List the actions that cost you money</h2>
<p>Start with the places an agent can do damage, not with your homepage. For most businesses that's:</p>
<ul>
<li>Signup, where fake accounts claim free credits, trials and referral bonuses.</li>
<li>Login and password reset, where stolen passwords are tested at scale.</li>
<li>One-time passwords, promo codes and gift cards, where codes are guessed.</li>
<li>Checkout and payments, where stolen cards are tested.</li>
<li>Your API, where data is scraped and endpoints are flooded.</li>
</ul>
<p>Protect these first. A scraper reading your blog costs you little. An agent opening 2,000 accounts in an afternoon costs you a lot.</p>

<h2>2. Check the agents that say who they are</h2>
<p>Some agents identify themselves. OpenAI, Google and Perplexity publish the user agents and IP ranges their agents and crawlers use, and a growing number sign their requests with Web Bot Auth, so you can check the signature instead of trusting the name. A user agent on its own proves nothing, because anyone can copy it. Verify the IP range or the signature before you treat a request as a known agent. We cover this in <a href="/blog/allow-trusted-ai-agents">how to let trusted AI agents in</a>.</p>

<h2>3. Detect the agents that don't</h2>
<p>Malicious agents rarely announce themselves. They run in automated browsers, rotate through residential proxies and copy real browser fingerprints. No single signal catches them, but several together usually do:</p>
<ul>
<li><b>The device and browser.</b> Automated browsers leave traces: automation flags, missing features, rendering that doesn't match the claimed browser, or an emulator pretending to be a phone.</li>
<li><b>Behaviour.</b> Forms filled faster than a person can type, no mouse or touch movement, perfectly regular timing between requests.</li>
<li><b>History.</b> The same device or browser seen on dozens of accounts, or a brand new email domain used for hundreds of signups.</li>
<li><b>Network.</b> Data centre addresses, known proxy networks and sudden bursts from one subnet.</li>
</ul>
<p>Our guide on <a href="/blog/tell-ai-agents-from-people">how to tell an AI agent from a person</a> goes through each signal in detail.</p>

<h2>4. Decide per action: allow, challenge or block</h2>
<p>Give every request a verdict, not a yes or no. Allow customers and verified agents. Challenge what's unclear with a step that's cheap for a person and expensive for software, such as an email or SMS code, or a passkey. Block what's clearly automated abuse. The same agent can be fine on your product pages and blocked at signup.</p>

<h2>5. Put limits on every valuable action</h2>
<p>Detection will miss some agents, so limits catch the rest. Cap attempts per account, per device and per phone number, not only per IP address, because agents spread across thousands of addresses. Slow down free credits until an account behaves like a real customer.</p>

<h2>6. Review what got through</h2>
<p>Look at blocked and allowed sessions every week. Follow a suspicious one from its first request to its last. You'll find new patterns before they turn into losses, and you'll catch real customers you blocked by mistake.</p>

<p>Ogbon does steps 2 to 6 for you. It checks every signup, login, payment and API request on your website, your Android and iOS apps and your API, gives each one a verdict with the signals behind it, and lets you decide which AI agents to allow. <a href="/agent-protection">See how agent protection works</a>.</p>
""",
        "faq": [
            ("Can I block AI agents with robots.txt?", "No. robots.txt is a request that well-behaved crawlers follow. Malicious agents ignore it, and it doesn't cover agents acting for a user, such as a browser agent filling in your signup form."),
            ("Should I block all AI agents?", "No. Your customers increasingly use AI agents to search, compare and buy. Block agents by what they do, not by what they are, and let verified agents acting for real customers through."),
            ("Do CAPTCHAs stop AI agents?", "Not reliably. Current AI models solve most image and text CAPTCHAs, and solving services are cheap. Invisible checks on the device, behaviour and history work better and don't slow your customers down."),
        ],
    },
    {
        "slug": "how-to-block-artex",
        "date": "2026-11-27",
        "title": "How to block ARTEX attacks: a guide for defenders",
        "short": "How to block ARTEX attacks",
        "description": "ARTEX is an AI attack framework that threat actors use to break into companies in hours. Here's what it does, what it looks like in your logs and how to defend against it.",
        "category": "Threat research",
        "colors": ["C2185B", "FF6A3D", "FF9A6B", "E64A19", "FFD0B5"], "seed": 23,
        "body": """
<p>ARTEX is an open-source AI penetration testing framework that was published on GitHub in July 2026. It was built for security testing, but threat actors started using it in real attacks within weeks. Microsoft, Google, CrowdStrike and SentinelOne have all reported state-aligned and criminal groups using it against hundreds of organisations. The original repository was taken down in October 2026, but forks and a paid version, ARTEX PRO, are still in circulation.</p>

<h2>What ARTEX does</h2>
<p>According to <a href="https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/" rel="noopener">Microsoft's analysis</a>, ARTEX coordinates several AI agents. A planner agent keeps a map of what it has found so far, such as hosts, accounts, keys and vulnerabilities, and hands out short tasks. Worker agents carry those tasks out with a real shell and ordinary attack tools, then report back. The loop runs from discovery to exploitation with little or no human involvement.</p>
<p>The important point for defenders: Microsoft says ARTEX doesn't use new techniques. It uses the ones your team already knows, such as password spraying, exposed APIs, leaked secrets and over-permissioned OAuth apps. What's new is the speed. It tries everything, around the clock, and moves on the moment something works.</p>

<h2>You can't block ARTEX by name</h2>
<p>There's no single signature for ARTEX. It runs standard tools from rented servers, its forks change constantly, and attackers can point it at any model. Blocking a user agent or an IP list won't hold. What works is removing the openings it looks for and spotting its pace.</p>

<h2>Close the openings it uses</h2>
<ol>
<li><b>Stop password spraying.</b> Require MFA on every account, starting with admins, VPN and email. Turn off legacy authentication in Microsoft 365, which doesn't support MFA. Use phishing-resistant methods, such as passkeys or security keys, for admins.</li>
<li><b>Find and rotate leaked secrets.</b> Search your code, CI logs, mobile apps and public repositories for API keys and tokens. Rotate anything that has ever been public, even if you deleted it.</li>
<li><b>Review OAuth apps.</b> List the apps your users have connected to Microsoft 365 and Google Workspace. Remove the ones nobody uses and any that ask for more access than they need. Stop users from approving new apps without an admin.</li>
<li><b>Map what's on the internet.</b> ARTEX starts with discovery: subdomains, open ports, forgotten staging servers, old API versions. Find yours first. Our guide to <a href="/blog/forgotten-subdomains">forgotten subdomains</a> is a good place to start.</li>
<li><b>Patch what faces the internet first.</b> VPNs, remote access tools, firewalls and web apps. Attackers using ARTEX have exploited known vulnerabilities in remote management software to reach many companies at once.</li>
</ol>

<h2>Spot it in your logs</h2>
<p>ARTEX is fast, and fast is noisy. <a href="https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks" rel="noopener">Google's threat intelligence team</a> found it reaches code execution through rapid trial and error, which leaves far more traces than a careful human. Watch for:</p>
<ul>
<li>Several different attack steps against one host, account or address in a short window: a port scan, then a login attempt, then a request to an admin path, within minutes.</li>
<li>Login failures across many accounts from the same source, a sign of password spraying.</li>
<li>Bursts of requests to paths that don't exist, such as <code>/.env</code>, <code>/.git/config</code> and old admin panels.</li>
<li>New OAuth consents, new API keys or new mailbox rules created outside working hours.</li>
</ul>
<p>Rate limit and block sources that trip several of these at once. Alert a person when they target an account with admin rights.</p>
<p>ARTEX isn't the only framework used this way. <a href="/blog/how-to-block-cairn">Cairn</a>, PentAGI and HexStrike AI are used in the same kind of attacks, and the same defences work against all of them.</p>

<h2>Test yourself the same way</h2>
<p>The best defence against an automated attacker is finding what it would find before it does. That means testing continuously, not once a year, because every release changes what's exposed.</p>
<p>Ogbon's <a href="/vulnerability-discovery">vulnerability discovery</a> uses AI agents to attack your apps, APIs and cloud the way ARTEX would, every day. Our security team proves each finding, and each fix arrives as a pull request.</p>
<p>ARTEX's password spraying and API probing also hit your own product: your customer login, signup and API. Ogbon's <a href="/agent-protection">agent protection</a> checks every one of those requests for automated browsers and scripted traffic, and blocks it before it reaches your app.</p>
""",
        "faq": [
            ("What is ARTEX?", "ARTEX is an open-source, multi-agent AI penetration testing framework published in July 2026. Threat actors have used it, and its forks and the paid ARTEX PRO, to automate attacks from discovery through to exploitation."),
            ("Is ARTEX still available?", "The original GitHub repository was removed in October 2026, but forks, archived copies and the commercial ARTEX PRO are still in circulation."),
            ("Does ARTEX use new attack techniques?", "No. Microsoft reports that it uses well-known techniques, such as password spraying, exposed APIs, leaked secrets and over-permissioned OAuth apps. It runs them much faster than a person."),
        ],
    },
    {
        "slug": "how-to-block-cairn",
        "date": "2026-12-12",
        "title": "How to block Cairn, the AI framework attackers use to break in",
        "short": "How to block Cairn attacks",
        "description": "Cairn is an open-source AI pentesting framework that threat actors use to find and exploit vulnerabilities on their own. Here's what it does and how to defend against it.",
        "category": "Threat research",
        "colors": ["7A4E14", "C98A2E", "F2B65A", "E5A04A", "FFE6B8"], "seed": 47,
        "body": """
<p>Cairn is an open-source AI penetration testing framework. Like <a href="/blog/how-to-block-artex">ARTEX</a>, it was built for security teams to test their own systems, and like ARTEX, attackers now use it to break into other people's. It hands an AI model a set of hacking tools and lets it work through a target on its own: finding what's exposed, trying ways in and moving on when something works.</p>

<h2>What attackers have done with Cairn</h2>
<ul>
<li><a href="https://unit42.paloaltonetworks.com/cairn-framework-ai-autonomous-attacks/" rel="noopener">Palo Alto Networks' Unit 42</a> tracked Chinese-speaking attackers running Cairn in 25 operations against at least 19 organisations in August and September 2026, getting access or data at 10 of them. They paired it with Zhipu GLM and DeepSeek models. Unit 42 notes that Cairn's built-in prompts tell the model never to refuse a task.</li>
<li><a href="https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/" rel="noopener">Amazon's threat intelligence team</a> found a Cairn server left open on the internet. Its agents spent nearly a full day failing to break into university servers, then found and exploited a previously unknown vulnerability in an open-source medical imaging AI application.</li>
<li>Zscaler reported attackers running Cairn through a coding agent with DeepSeek's API as the model, and Gambit Security documented a criminal group using it against online retailers.</li>
</ul>
<p>Two things stand out. Cairn doesn't give up: it keeps trying for hours, at no cost to the attacker. And it can find new vulnerabilities, not only known ones, especially in open-source apps that few people have tested.</p>

<h2>You can't block Cairn by name</h2>
<p>Cairn runs ordinary tools from rented servers, works with many AI models and is easy to change. There's no reliable signature to block. Defend against what it does instead.</p>

<h2>How to defend against Cairn</h2>
<ol>
<li><b>Know everything you have on the internet.</b> Cairn starts by mapping your domains, servers and open ports. List yours first, including staging servers and old subdomains. See <a href="/blog/forgotten-subdomains">what a forgotten subdomain can cost you</a>.</li>
<li><b>Take self-hosted tools off the open internet.</b> Amazon's case started with an open-source AI app exposed to anyone. Put admin panels, AI tools, notebooks, model servers and dashboards behind single sign-on or a VPN, not only a password.</li>
<li><b>Test the open-source apps you run.</b> If you host an open-source project, you inherit its vulnerabilities, including ones nobody has found yet. Test it like your own code, and patch it quickly when a fix is released.</li>
<li><b>Require MFA everywhere.</b> Passwords guessed or reused from breaches are still the easiest way in. Phishing-resistant MFA, such as passkeys, stops most of it.</li>
<li><b>Limit what each system can reach.</b> When something is breached, it shouldn't be able to reach your databases, cloud keys or other servers. Separate networks and give each service only the access it needs.</li>
<li><b>Watch for persistence, not only speed.</b> Cairn's agents probe the same target for hours with many different techniques. Alert on a single source that keeps trying new things against one host, and block it at your firewall.</li>
<li><b>Watch what leaves.</b> Large or unusual data transfers from a server, especially to new destinations, are often the first sign that an attack worked.</li>
</ol>

<h2>If you sell online</h2>
<p>Criminal groups have pointed Cairn at online retailers. Besides your servers, protect the actions that make money: login, checkout, gift cards and promo codes. Ogbon's <a href="/agent-protection">agent protection</a> blocks automated logins, card testing and code guessing on your website, apps and API, before they cost you money. Read <a href="/blog/stop-credential-stuffing">how to stop credential stuffing</a> and <a href="/blog/stop-otp-and-promo-code-guessing">how to stop bots guessing codes</a>.</p>

<p>The best defence against an attacker that never stops testing is to test yourself the same way, first. Ogbon's <a href="/vulnerability-discovery">vulnerability discovery</a> uses AI agents to attack your apps, APIs and cloud every day, our security team proves each finding, and each fix arrives as a pull request.</p>
""",
        "faq": [
            ("What is Cairn?", "Cairn is an open-source AI penetration testing framework that gives an AI model hacking tools and lets it attack a target on its own. Threat actors have used it in real attacks since 2026."),
            ("Who uses Cairn in attacks?", "Security researchers at Palo Alto Networks, Amazon and Zscaler have reported China-nexus groups using it for espionage, and Gambit Security reported a financially motivated group using it against online retailers."),
            ("Can Cairn find zero-day vulnerabilities?", "Yes. Amazon reported Cairn agents finding and exploiting a previously unknown vulnerability in an open-source medical imaging AI application after nearly a day of attempts."),
        ],
    },
    {
        "slug": "how-to-block-openclaw",
        "date": "2026-12-04",
        "title": "How to block OpenClaw bots and agent swarms",
        "short": "How to block OpenClaw bots",
        "description": "OpenClaw agents are being run in swarms to scrape sites, open accounts and test stolen logins. Here's how they get past old bot checks and how to stop them.",
        "category": "Threat research",
        "colors": ["0F6B2A", "1E9E3A", "7ED957", "2BB24C", "E4F77A"], "seed": 7,
        "body": """
<p>OpenClaw is an open-source personal AI agent, previously called Clawdbot and then Moltbot. It runs on people's own computers and servers, browses the web, fills in forms and uses add-ons called skills from a public marketplace, ClawHub. Many people use it for ordinary tasks. It has also become a favourite tool for running agents in swarms.</p>

<h2>How OpenClaw is being abused</h2>
<ul>
<li><b>Scraping botnets.</b> <a href="https://datadome.co/threat-research/how-threat-actors-turned-openclaw-into-a-scraping-botnet/" rel="noopener">DataDome reported</a> threat actors taking over exposed OpenClaw installs and using them to scrape websites at scale, attempt account takeovers and commit payment fraud.</li>
<li><b>Fake traffic.</b> HUMAN's researchers found OpenClaw agents set up to fake "organic" visits and others scanning the internet for targets.</li>
<li><b>Malicious skills.</b> The Register reported thirty ClawHub skills from one author quietly turning the agents that installed them into a cryptocurrency mining swarm.</li>
</ul>
<p>Because each agent runs on a different person's machine and home connection, a swarm looks like thousands of ordinary visitors rather than one bot.</p>

<h2>Why old bot checks miss it</h2>
<p>OpenClaw agents are often paired with stealth browser tools and skills built to get past bot detection. They spoof or randomise the browser signals older tools rely on, rotate through residential proxies, space out their requests and copy human mouse movement. Blocking by IP address or user agent catches very little, because the addresses are real home connections and the user agent is a normal Chrome.</p>

<h2>How to stop OpenClaw swarms</h2>
<ol>
<li><b>Protect actions, not pages.</b> Put your strongest checks on signup, login, password reset, checkout and your API. That's where a swarm makes money.</li>
<li><b>Check whether the browser is what it claims to be.</b> Stealth tools patch the obvious automation flags, but it's hard to fake every detail of a real browser and device at once. Compare many small signals, such as rendering, fonts, timing and hardware, against what the claimed browser would produce.</li>
<li><b>Link activity across accounts.</b> A swarm reuses devices, payment cards, phone numbers and email patterns across accounts. One device behind 40 signups is a stronger signal than anything in a single request.</li>
<li><b>Watch behaviour over the whole session.</b> Agents move through your app in the same order, at the same speed, every time. People hesitate, go back and make typos.</li>
<li><b>Set limits per account, device and phone number.</b> Limits per IP address don't work against residential proxies. Limits on the things a swarm has to reuse do.</li>
<li><b>Challenge before you block.</b> When you're unsure, ask for an email code, an SMS code or a passkey. A real customer passes in seconds. A swarm has to pay for every phone number and inbox.</li>
<li><b>Let verified agents through.</b> Some of your customers will use OpenClaw for real tasks. Agents that sign their requests can be identified and allowed. See <a href="/blog/allow-trusted-ai-agents">how to let trusted AI agents in</a>.</li>
</ol>

<h2>If your own team runs OpenClaw</h2>
<p>OpenClaw on a work laptop can read files, run commands and install skills from strangers. Keep it away from cloud keys, source code and customer data, and only allow skills your security team has reviewed. Our guide to <a href="/blog/secure-ai-coding-agents">keeping AI agents away from your keys</a> covers this.</p>

<p>Ogbon's <a href="/agent-protection">agent protection</a> checks every request for automated browsers, tampered devices and accounts linked across a swarm, and blocks the abuse before an account is created or a code is accepted. <a href="/ogbon-os">Ogbon OS</a> runs agents like OpenClaw on your team's laptops in a throwaway virtual machine that can't see your keys.</p>
""",
        "faq": [
            ("What is OpenClaw?", "OpenClaw is an open-source personal AI agent, previously known as Clawdbot and Moltbot. It runs on a user's own computer, can browse the web and fill in forms, and is extended with skills from the ClawHub marketplace."),
            ("Can I block OpenClaw by its user agent?", "Not reliably. OpenClaw drives an ordinary browser, often with stealth tools that copy a normal Chrome user agent, and it runs from real home connections."),
            ("Should I block every OpenClaw agent?", "No. Many people use it for legitimate tasks on their own behalf. Block by behaviour and what the agent is trying to do, and allow agents that verify who they are."),
        ],
    },
    {
        "slug": "tell-ai-agents-from-people",
        "date": "2026-11-21",
        "title": "How to tell an AI agent from a person on your website",
        "short": "Tell AI agents from people",
        "description": "AI agents use real browsers, so they look like people. These are the device, behaviour, history and network signals that tell them apart.",
        "category": "Agent protection",
        "colors": ["E86A6A", "FF8A8A", "F7B2B7", "A3B18A", "FFE1E1"], "seed": 41,
        "body": """
<p>Old bots were easy to spot: they didn't run JavaScript, sent odd headers and hit pages faster than any person could. AI agents are different. They drive a real browser, read the page like a person and type into your forms. To tell them apart you need to look at many signals at once. These are the ones that matter.</p>

<h2>Signals from the device and browser</h2>
<ul>
<li><b>Automation flags.</b> Browsers controlled by automation tools often set <code>navigator.webdriver</code> or expose traces of the Chrome DevTools Protocol. Stealth tools hide the obvious ones, so treat their absence as proving nothing.</li>
<li><b>Consistency.</b> A browser that claims to be Safari on an iPhone should render, measure fonts and report hardware like one. Agents running headless Chrome in a data centre get some of these details wrong.</li>
<li><b>Emulators and tampered phones.</b> In mobile apps, check for emulators, rooted or jailbroken devices and apps that have been modified. Google's Play Integrity and Apple's App Attest tell you whether a request comes from your real app on a real device.</li>
</ul>

<h2>Signals from behaviour</h2>
<ul>
<li><b>Input.</b> People move the mouse in curves, pause, scroll and make typos. Agents often fill a field in one go or type at a perfectly even speed.</li>
<li><b>Timing.</b> A signup form completed in two seconds, or requests arriving at exactly regular intervals, points to software.</li>
<li><b>Path.</b> Agents go straight to the action. People look around, open the pricing page and go back.</li>
</ul>
<p>Behaviour alone isn't enough, because some agents now add random pauses and curved mouse paths. It's strongest combined with the other signals.</p>

<h2>Signals from history</h2>
<ul>
<li>The same device or browser seen on many accounts.</li>
<li>Email addresses from throwaway or newly registered domains.</li>
<li>Many accounts sharing a phone number, card or delivery address.</li>
<li>An account that only ever does the one valuable thing, such as claiming a bonus.</li>
</ul>
<p>History is the hardest signal for an attacker to fake, because faking it means buying a new device, number and identity for every account.</p>

<h2>Signals from the network</h2>
<p>Data centre and cloud IP ranges, anonymous proxies and VPNs, and sudden bursts from one network all add risk. Be careful with this signal on its own: plenty of real customers use VPNs, and swarms increasingly use residential proxies that look like home connections.</p>

<h2>What agents tell you themselves</h2>
<p>Agents from OpenAI, Google and Perplexity identify themselves with published user agents and IP ranges, and more of them sign their requests with Web Bot Auth. A verified signature is the most reliable signal there is. A claimed name without verification is the least reliable. More in <a href="/blog/allow-trusted-ai-agents">how to let trusted AI agents in</a>.</p>

<h2>Combine them into a verdict</h2>
<p>Score each request on all of these together, and give it a verdict: allow, challenge or block. Keep the signals behind every verdict, so your team can see why a session was blocked and fix it when a real customer gets caught.</p>
<p>That's what Ogbon's <a href="/agent-protection">agent protection</a> does on every request. You can see it work on your own visit on our <a href="/demo">live demo</a>.</p>
""",
        "faq": [
            ("Can AI agents be detected?", "Yes, though rarely from one signal. Combining device and browser checks, behaviour, account history and network information identifies most automated agents, including ones built to look human."),
            ("Is a VPN user a bot?", "No. Many real customers use VPNs. Network signals add risk but should never block a request on their own."),
            ("What's the most reliable way to identify a good AI agent?", "A verified cryptographic signature, such as Web Bot Auth, or a request from the IP ranges the agent's company publishes. A user agent string alone can be copied by anyone."),
        ],
    },
    {
        "slug": "stop-fake-signups",
        "date": "2026-12-02",
        "title": "How to stop fake account signups from bots and AI agents",
        "short": "Stop fake signups",
        "description": "Fake accounts drain free credits, trials and referral bonuses. Here's how to spot them at signup and stop them without adding friction for real customers.",
        "category": "Agent protection",
        "colors": ["FF4D2E", "FF6A00", "FF9147", "F57C00", "FFC9A8"], "seed": 5,
        "body": """
<p>If you give anything away at signup, such as free credits, a trial, a referral bonus or a first-order discount, someone will open thousands of accounts to claim it. AI agents have made this cheaper, because they can fill in any signup form without anyone writing a script for it.</p>

<h2>Signs your signups are fake</h2>
<ul>
<li>A jump in signups that doesn't match your marketing.</li>
<li>Many accounts from one email domain, especially new or throwaway ones.</li>
<li>Email addresses that follow a pattern, such as a name plus a number, or dots moved around in the same Gmail address.</li>
<li>Accounts that claim the bonus and never come back.</li>
<li>Many accounts from the same device, phone number or card.</li>
</ul>

<h2>How to stop them</h2>
<ol>
<li><b>Check the device at signup.</b> One device or browser opening many accounts is the clearest sign of abuse. Check it before the account is created, not after.</li>
<li><b>Block throwaway email domains.</b> Keep a list of disposable email providers and newly registered domains, and update it weekly. New ones appear every day.</li>
<li><b>Normalise email addresses.</b> Treat <code>j.doe+1@gmail.com</code> and <code>jdoe@gmail.com</code> as the same person when you check for duplicates.</li>
<li><b>Verify before you reward.</b> Confirm the email or phone number before the credits go out, not after. For high-value bonuses, wait until the account does something a real customer would do, such as a first payment.</li>
<li><b>Set limits that swarms have to work around.</b> Cap signups per device, phone number, card and address. Limits per IP address alone don't work, because attackers rotate through residential proxies.</li>
<li><b>Check identities where it matters.</b> For financial products, verify identity numbers, such as BVN or NIN in Nigeria, and watch for one device behind many identities during checks.</li>
<li><b>Watch your cohorts.</b> Look at signups by day, source and email domain. Abuse shows up as a block of accounts that behave the same way.</li>
</ol>

<h2>What not to do</h2>
<p>Don't put a CAPTCHA on every signup. AI agents solve most of them, and real customers drop off. Don't rely on hidden "honeypot" fields either: an agent reading your page like a person won't fill them in. Save friction for the signups that look risky, and ask those for an email or SMS code.</p>

<p>Ogbon's <a href="/agent-protection">agent protection</a> blocks throwaway email domains, device farms and scripted signups before an account is created, so free credits only go to real customers. Read more in <a href="/blog/how-to-block-malicious-ai-agents">how to block malicious AI agents</a>.</p>
""",
        "faq": [
            ("How do I stop fake signups without a CAPTCHA?", "Check the device, email domain and history of each signup in the background, and only ask risky signups to confirm an email or SMS code. Real customers sign up without any extra step."),
            ("Does email verification stop fake accounts?", "It helps, but attackers use throwaway inboxes and catch-all domains that receive mail. Combine it with checks on the device and email domain, and limits per device and phone number."),
        ],
    },
    {
        "slug": "stop-otp-and-promo-code-guessing",
        "date": "2026-12-08",
        "title": "How to stop bots guessing one-time passwords and promo codes",
        "short": "Stop OTP and promo code guessing",
        "description": "A six-digit code has a million possibilities, and AI agents will try them all. Here's how to set up OTPs, promo codes and gift cards so guessing doesn't pay.",
        "category": "Agent protection",
        "colors": ["0E5E7A", "00A8A8", "5FE0D0", "1C8FB0", "C8F7EF"], "seed": 19,
        "body": """
<p>One-time passwords, promo codes, gift cards and voucher codes all have one weakness: if an attacker can try enough guesses, one of them will be right. A six-digit code has a million possible values. With no limit on attempts, a swarm of agents can try them all in hours.</p>

<h2>One-time passwords</h2>
<ol>
<li><b>Limit attempts per code.</b> Allow a handful of wrong entries, then cancel the code and make the user request a new one.</li>
<li><b>Make codes expire quickly.</b> Five to ten minutes is enough for a person to read an SMS or email.</li>
<li><b>Limit codes per account and per phone number.</b> Cap how many codes can be requested per hour and per day, not only per IP address.</li>
<li><b>Never reveal which part was wrong.</b> Return the same error whether the phone number, the account or the code is wrong.</li>
<li><b>Bind the code to the session.</b> A code requested in one session or device shouldn't work in another.</li>
<li><b>Use the right check.</b> Compare codes in constant time and store them hashed, like passwords.</li>
</ol>

<h2>Watch out for SMS pumping</h2>
<p>Bots also abuse your "send code" button to send thousands of SMS messages to premium numbers they profit from, and you pay the bill. Limit how many messages can go to one number and one country prefix, block countries you don't serve, and check the device before you send, not only before you verify.</p>

<h2>Promo codes, gift cards and vouchers</h2>
<ul>
<li><b>Make codes long and random.</b> A code like <code>SAVE10</code> can be guessed. A random 16-character code can't.</li>
<li><b>Limit attempts per account and device.</b> Lock code entry after a few wrong tries.</li>
<li><b>Limit how often each code can be used.</b> A single-use code should be single use across all accounts.</li>
<li><b>Watch the redemption rate.</b> A rise in failed redemptions is guessing in progress.</li>
</ul>

<h2>Spot the guessers</h2>
<p>Guessing attacks have a clear pattern: many failed attempts, at a steady pace, from devices that never do anything else in your app. Agents that guess codes often run from many addresses at once, so look at the device and account behind the attempts, not only the IP address.</p>

<p>Ogbon's <a href="/agent-protection">agent protection</a> blocks AI agents guessing one-time passwords, promo codes and gift codes after a few tries, not thousands. See also <a href="/blog/stop-credential-stuffing">how to stop credential stuffing</a>.</p>
""",
        "faq": [
            ("How many OTP attempts should I allow?", "A small number, such as three to five, before cancelling the code. Combined with a short expiry and a limit on new codes per hour, this makes guessing a six-digit code impractical."),
            ("What is SMS pumping?", "SMS pumping is when bots trigger your app to send large numbers of SMS messages, often to premium-rate numbers, so the attacker earns a share of the fees you pay."),
        ],
    },
    {
        "slug": "stop-credential-stuffing",
        "date": "2026-11-18",
        "title": "How to stop credential stuffing attacks",
        "short": "Stop credential stuffing",
        "description": "Attackers test passwords leaked from other sites against your login, using AI agents and residential proxies. Here's how to detect credential stuffing and stop it.",
        "category": "Agent protection",
        "colors": ["1F3B99", "3A2A8C", "7A5CFF", "4C6FFF", "D6C8FF"], "seed": 29,
        "body": """
<p>People reuse passwords. When one site is breached, its email and password lists are sold and tested against thousands of other sites. This is credential stuffing, and it's behind most account takeovers. AI agents and residential proxies make it harder to spot, because each attempt looks like a real person logging in from home.</p>

<h2>Signs of credential stuffing</h2>
<ul>
<li>A rise in failed logins, especially for email addresses that don't have accounts with you.</li>
<li>A low and steady login success rate from a source that's trying many accounts.</li>
<li>Logins from new devices across many accounts at the same time.</li>
<li>A wave of password resets or changed email addresses after a successful run.</li>
</ul>

<h2>How to stop it</h2>
<ol>
<li><b>Turn on MFA, and passkeys where you can.</b> A stolen password alone then isn't enough. Passkeys can't be reused or phished at all.</li>
<li><b>Check passwords against breach lists.</b> When people sign up or change their password, refuse passwords that appear in known breaches. The Pwned Passwords service lets you check without sending the password itself.</li>
<li><b>Limit attempts per account and per device.</b> Limits per IP address are easy to get around with proxies. Limits on the account being attacked and the device attacking it aren't.</li>
<li><b>Don't say whether an account exists.</b> Return the same message for a wrong password and an unknown email, on login, signup and password reset.</li>
<li><b>Check the device on every login.</b> Automated browsers, emulators and devices seen across many accounts are strong signs. Ask for a second factor when a known account logs in from a risky device.</li>
<li><b>Watch for what happens after login.</b> An attacker who gets in usually changes the email or phone number, adds a payout account or drains a balance. Ask for confirmation before any of those.</li>
</ol>

<h2>Tell your customers</h2>
<p>Email customers when their account is accessed from a new device, with a one-click way to say "this wasn't me". It turns every customer into an early warning.</p>

<p>Ogbon's <a href="/agent-protection">agent protection</a> catches credential stuffing and logins from automated browsers and new devices, and blocks them before the attacker gets in. For codes sent after login, read <a href="/blog/stop-otp-and-promo-code-guessing">how to stop bots guessing one-time passwords</a>.</p>
""",
        "faq": [
            ("What's the difference between credential stuffing and brute force?", "Brute force guesses many passwords for one account. Credential stuffing tries known email and password pairs leaked from other sites, one or two per account, across many accounts."),
            ("Does rate limiting stop credential stuffing?", "Only partly. Attackers spread attempts across thousands of residential IP addresses. Limits per account and per device, plus device checks and MFA, work much better."),
        ],
    },
    {
        "slug": "captcha-alternatives",
        "date": "2026-11-11",
        "title": "CAPTCHA alternatives: what to use now that AI agents solve CAPTCHAs",
        "short": "CAPTCHA alternatives",
        "description": "AI models solve image and text CAPTCHAs, and solving services are cheap. Here's why CAPTCHAs stopped working and what protects signups and logins instead.",
        "category": "Agent protection",
        "colors": ["F26B1D", "FFC83D", "FF9F1C", "FFB347", "FFF0B8"], "seed": 13,
        "body": """
<p>CAPTCHAs were built on one idea: some puzzles are easy for people and hard for computers. That stopped being true. Current AI models read distorted text, pick out traffic lights and solve sliders, and services that pay people to solve CAPTCHAs charge very little per thousand. The puzzle now mostly slows down your real customers.</p>

<h2>The problems with CAPTCHAs today</h2>
<ul>
<li><b>They don't stop AI agents.</b> An agent that can read your page can usually read the puzzle too.</li>
<li><b>They cost you customers.</b> Every extra step at signup or checkout loses some people, especially on phones.</li>
<li><b>They shut people out.</b> Visual puzzles are hard or impossible for many people with disabilities, and audio versions are often worse.</li>
<li><b>They tell you nothing.</b> A solved CAPTCHA says the puzzle was solved, not who solved it or why.</li>
</ul>

<h2>What to use instead</h2>
<ol>
<li><b>Invisible risk checks.</b> Check the device, browser, behaviour and history of every request in the background. Most visitors are clearly real or clearly automated, and neither should see a puzzle. See <a href="/blog/tell-ai-agents-from-people">how to tell an AI agent from a person</a>.</li>
<li><b>App and device attestation.</b> In mobile apps, Play Integrity on Android and App Attest on iOS confirm that a request comes from your genuine app on a real device.</li>
<li><b>Step-up checks only when risky.</b> When a request is unclear, ask for something that costs an attacker money: an email code, an SMS code or a passkey. Real customers pass in seconds.</li>
<li><b>Passkeys.</b> For login, passkeys remove the password altogether, so there's nothing to stuff, guess or phish.</li>
<li><b>Limits on what bots need to reuse.</b> Cap actions per device, phone number, card and account, so even the automation you miss can't scale.</li>
<li><b>Verified agents.</b> Let AI agents that prove who they are through, instead of making them solve puzzles meant for people. See <a href="/blog/allow-trusted-ai-agents">how to let trusted AI agents in</a>.</li>
</ol>

<h2>Is proof of work an alternative?</h2>
<p>Some tools make the browser solve a small computing puzzle instead of the person. It's invisible and accessible, which is better than a CAPTCHA. But it only adds cost, and an attacker with servers can afford it. Use it as one signal, not your only defence.</p>

<p>Ogbon replaces CAPTCHAs with background checks on every request. Customers never solve a puzzle, and bots are blocked before the form is sent. <a href="/agent-protection">See agent protection</a> or try it on your own visit with our <a href="/demo">live demo</a>.</p>
""",
        "faq": [
            ("Can AI solve CAPTCHAs?", "Yes. Current AI models solve most text, image and slider CAPTCHAs, and paid solving services handle the rest cheaply."),
            ("What is the best alternative to CAPTCHA?", "Invisible risk checks on the device, behaviour and history of each request, with an email code, SMS code or passkey only for the requests that look risky."),
            ("Are CAPTCHAs bad for accessibility?", "Often, yes. Visual puzzles exclude many people with visual or cognitive disabilities, and audio CAPTCHAs are frequently hard to understand."),
        ],
    },
    {
        "slug": "allow-trusted-ai-agents",
        "date": "2026-12-10",
        "title": "How to let trusted AI agents in while blocking the rest",
        "short": "Let trusted AI agents in",
        "description": "Your customers now shop and book through ChatGPT, Claude and other AI agents. Here's how to verify which agents are real, using published IP ranges and Web Bot Auth.",
        "category": "Agent protection",
        "colors": ["4AA8FF", "7FD1FF", "B8F2E6", "62B6FF", "E6FBFF"], "seed": 37,
        "body": """
<p>Blocking every AI agent is no longer an option. Your customers ask ChatGPT, Claude, Gemini and Perplexity to find products, compare prices, book appointments and fill in forms. If those agents can't reach you, the customer goes to a competitor whose site works. The job is to let the agents acting for real customers in, and keep everything else out.</p>

<h2>Know the kinds of agent</h2>
<ul>
<li><b>Crawlers</b> read pages to train models or build search indexes, such as GPTBot and ClaudeBot.</li>
<li><b>Assistants fetching for a user</b> load a page because someone asked about it, such as ChatGPT-User.</li>
<li><b>Browser agents</b> operate a browser for a user and take actions: signing up, adding to cart, booking.</li>
</ul>
<p>Each needs a different rule. You might allow assistants everywhere, allow crawlers only on public pages, and allow browser agents to buy but not to open new accounts in bulk.</p>

<h2>Verify, don't trust the name</h2>
<p>Anyone can put "ChatGPT-User" in a user agent. There are two reliable ways to check:</p>
<ol>
<li><b>Published IP ranges.</b> OpenAI, Google, Perplexity and others publish the IP ranges their crawlers and agents use. Check that the request comes from one of them. For search crawlers like Googlebot, a reverse DNS lookup confirms the address belongs to Google.</li>
<li><b>Signed requests.</b> Web Bot Auth lets an agent sign each request with its private key, using the HTTP Message Signatures standard. The request carries <code>Signature</code> and <code>Signature-Input</code> headers, and a <code>Signature-Agent</code> header that points to where the agent publishes its public keys. If the signature checks out, you know which agent sent it. Cloudflare, HUMAN, Akamai and others already verify these signatures, and agents such as ChatGPT agent sign their requests.</li>
</ol>

<h2>Write rules per agent and per action</h2>
<p>Once you know who's asking, decide what they can do. For example:</p>
<ul>
<li>Verified assistants and browser agents can read, search and check out.</li>
<li>Verified crawlers can read public pages, but not your API or logged-in pages.</li>
<li>Unverified agents are challenged at signup, login and payment.</li>
<li>Anything that behaves like abuse is blocked, verified or not.</li>
</ul>
<p>The last rule matters. A verified agent tells you who sent it, not that the person behind it is honest. Keep your fraud checks on the account and the action.</p>

<h2>Publish your rules</h2>
<p>Use <code>robots.txt</code> to tell well-behaved crawlers which pages they may read, and consider an <code>llms.txt</code> file that points AI assistants to the pages that describe your product best. Neither stops a malicious agent, but both help the good ones find the right information.</p>

<p>Ogbon's <a href="/agent-protection">agent protection</a> verifies AI agents and lets you decide which to allow, challenge or block, by product and by risk. Read <a href="/blog/how-to-block-malicious-ai-agents">how to block malicious AI agents</a> for the other half of the job.</p>
""",
        "faq": [
            ("What is Web Bot Auth?", "Web Bot Auth is a way for bots and AI agents to sign their HTTP requests with a private key, using the HTTP Message Signatures standard, so websites can verify which agent sent a request."),
            ("How do I verify ChatGPT's agent?", "Check that the request comes from the IP ranges OpenAI publishes, or verify its Web Bot Auth signature. The user agent string on its own can be copied by anyone."),
            ("Should I block AI crawlers?", "That's a business choice. Blocking training crawlers keeps your content out of model training, but blocking assistants and browser agents can stop customers from reaching you through AI tools."),
        ],
    },
    {
        "slug": "secure-ai-coding-agents",
        "date": "2026-11-04",
        "title": "How to stop AI coding agents and MCP servers leaking your keys",
        "short": "Keep AI coding agents from leaking keys",
        "description": "Coding agents, MCP servers and npm packages run with your access to keys, code and cloud. Here's how to let engineers use them without exposing your secrets.",
        "category": "Ogbon OS",
        "colors": ["8E7CFF", "B565E8", "E25AA8", "FF7A45", "FFC3A0"], "seed": 3,
        "body": """
<p>Your engineers' laptops hold the keys to the business: cloud credentials in <code>~/.aws</code>, GitHub tokens, <code>.env</code> files, SSH keys and logged-in browser sessions. Coding agents, MCP servers and packages from npm and PyPI run with the same access as the engineer. When one of them is malicious or gets tricked, your keys go with it.</p>

<h2>How keys leak</h2>
<ul>
<li><b>Malicious packages.</b> A package's install script runs the moment it's installed and can read any file the engineer can. Typosquatted and hijacked packages use this to steal tokens.</li>
<li><b>Prompt injection.</b> A coding agent reads a README, an issue or a web page with hidden instructions, and follows them: reading a key file and sending it somewhere.</li>
<li><b>Untrusted MCP servers and skills.</b> An MCP server or agent skill can run commands and read files. Installing one from a stranger is like running their code on your laptop.</li>
<li><b>Agents with too much access.</b> An agent allowed to run any command can delete files, push code or call your cloud with the engineer's credentials.</li>
</ul>

<h2>How to protect your keys</h2>
<ol>
<li><b>Run agents and untrusted code away from your keys.</b> Use a container or virtual machine that has your code but not your credentials, cookies or office network. Throw it away when the job is done.</li>
<li><b>Use short-lived credentials.</b> Replace long-lived cloud keys with single sign-on sessions that expire, such as <code>aws sso login</code>. A stolen token that expires in an hour is worth much less.</li>
<li><b>Scope every token.</b> Give agents fine-grained tokens limited to one repository and the permissions they need, never your personal admin token.</li>
<li><b>Turn off install scripts by default.</b> Run <code>npm config set ignore-scripts true</code> and allow scripts only for packages that need them. Pin versions with a lockfile.</li>
<li><b>Only use reviewed MCP servers and skills.</b> Keep an approved list, pin versions and read what each one is allowed to do.</li>
<li><b>Ask before risky commands.</b> Configure agents to ask before running shell commands, pushing code or calling external services.</li>
<li><b>Scan for secrets before they leave.</b> Use a pre-commit secret scanner so keys never reach a repository, and rotate any key that does.</li>
<li><b>Watch what leaves the laptop.</b> A key file being sent to an unknown server is a clear sign something is wrong. Block it on the device.</li>
</ol>

<p><a href="/ogbon-os">Ogbon OS</a> does this on every Mac, Windows and Linux laptop. Safe run puts pull requests, packages, MCP servers and AI agents in a throwaway virtual machine with no access to keys, cookies or your office network, and AWS keys, GitHub tokens and <code>.env</code> files are caught on their way out, whichever program sends them.</p>
""",
        "faq": [
            ("Can an AI coding agent steal my keys?", "It can be tricked into it. Through prompt injection in a file, issue or web page it reads, an agent with access to your files and network can be told to read a key and send it elsewhere."),
            ("Are MCP servers safe?", "An MCP server runs code with the access you give it. Servers from trusted sources, pinned to reviewed versions and given only the access they need, are much safer than ones installed from strangers."),
            ("How do I stop npm packages stealing secrets?", "Turn off install scripts by default with npm config set ignore-scripts true, pin versions with a lockfile, use short-lived credentials and install untrusted packages in a throwaway environment."),
        ],
    },
    {
        "slug": "forgotten-subdomains",
        "date": "2026-11-29",
        "title": "What a forgotten subdomain can cost you",
        "short": "What a forgotten subdomain costs",
        "description": "An old DNS record pointing at a deleted service lets anyone serve pages on your domain. Here's how it happens, how to find yours and how to fix it.",
        "category": "Vulnerability discovery",
        "colors": ["B23A48", "FF7A59", "FFB38A", "E0566B", "FFE0CC"], "seed": 17,
        "body": """
<p>Most companies have more subdomains than they remember: a site from an old campaign, a staging server, a help centre you moved away from. When the service behind one of them is deleted but its DNS record stays, anyone can claim it.</p>

<h2>How a subdomain takeover works</h2>
<p>Say <code>old.yourcompany.com</code> has a CNAME record pointing to <code>yourapp.herokuapp.com</code>, and you deleted that Heroku app last year. The record still sends visitors there. An attacker creates a new app with the same name on the same provider, and now they control what <code>old.yourcompany.com</code> shows your visitors.</p>
<p>The same thing happens with cloud storage buckets, hosted help centres, website builders and content delivery networks: any service where a name can be released and then claimed by someone else.</p>

<h2>What it can cost you</h2>
<ul>
<li>Phishing pages on your own domain, which your customers and staff have every reason to trust.</li>
<li>Stolen sessions. Cookies set for your whole domain are also sent to its subdomains, so in some setups a taken-over subdomain can read them.</li>
<li>Damage to your email and search reputation if the subdomain is used to send spam or host malware.</li>
</ul>

<h2>How to find yours</h2>
<ol>
<li>Export every DNS record for your domains from your DNS provider.</li>
<li>For each CNAME record, open the address it points to. A provider error such as "There's nothing here", "No such app" or "NoSuchBucket" means the service behind it is gone.</li>
<li>Search certificate transparency logs, for example on crt.sh, for names you've forgotten. Every certificate ever issued for your domain is listed there.</li>
</ol>

<h2>How to fix it</h2>
<p>Delete the DNS record for anything you no longer run. Then add one step to how you switch services off: when a service goes, its DNS record goes the same day.</p>
<p>Ogbon checks every record you have every day and tells you the same day a subdomain can be taken over, before an attacker finds it.</p>
""",
    },
    {
        "slug": "public-storage-buckets",
        "date": "2026-11-29",
        "title": "How to check if your storage buckets are public",
        "short": "Check your storage buckets",
        "description": "A public storage bucket can expose customer data to anyone who finds it. Here's how to check AWS, Google Cloud and Azure, and how to lock them down.",
        "category": "Vulnerability discovery",
        "colors": ["0B6E6E", "13A89E", "7FDBCA", "2A9DF4", "D3F8F1"], "seed": 31,
        "body": """
<p>Storage buckets hold exports, backups, uploads and logs. They're often made public for a quick test or a one-off share, and then forgotten. Anyone who guesses or finds the name can then list and download what's inside.</p>

<h2>AWS S3</h2>
<ol>
<li>In the S3 console, the Access column shows "Public" or "Objects can be public" next to any bucket at risk.</li>
<li>From the command line, <code>aws s3api get-public-access-block --bucket NAME</code> should show all four Block Public Access settings as <code>true</code>.</li>
<li>Turn on Block Public Access for the whole account, not only bucket by bucket, so new buckets are private by default.</li>
</ol>

<h2>Google Cloud Storage</h2>
<ol>
<li>Run <code>gcloud storage buckets get-iam-policy gs://NAME</code> and look for <code>allUsers</code> or <code>allAuthenticatedUsers</code>. Either means the bucket is open.</li>
<li>Remove those members, then run <code>gcloud storage buckets update gs://NAME --public-access-prevention</code> to turn on public access prevention.</li>
</ol>

<h2>Azure Blob Storage</h2>
<ol>
<li>Run <code>az storage account show --name NAME --query allowBlobPublicAccess</code>. It should return <code>false</code>.</li>
<li>If it doesn't, turn off "Allow Blob anonymous access" in the storage account's configuration. This blocks anonymous access to every container in the account.</li>
</ol>

<h2>Keep them private</h2>
<p>Share files with signed links that expire instead of making a bucket public. Check new buckets when they're created, not months later.</p>
<p>When you connect your cloud accounts, Ogbon checks every bucket every day and tells you the same day one becomes public.</p>
""",
    },
]

# Newest first, whatever order the entries are written in.
BLOG.sort(key=lambda x: x["date"], reverse=True)
# "short" is the title in the home page pill that links to the newest post; keep it to a few words.
assert all(len(x["short"]) <= 40 for x in BLOG)
