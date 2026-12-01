"""Blog posts and newsroom announcements for ogbon.com. tools/pages.py turns each into a page.

Each entry: slug, date (YYYY-MM-DD), title, description (meta + card text), art (an illustration in
tools/partials/art), and body (HTML: <p>, <h2>, <ul>/<ol>, <code>). Newest first. Copy rules apply: plain
words, no em dashes, no invented statistics. Text in [brackets] shows highlighted as a placeholder."""

AUTHOR = "The Ogbon team"

BLOG = [
    {
        "slug": "forgotten-subdomains",
        "date": "2026-11-29",
        "title": "What a forgotten subdomain can cost you",
        "description": "An old DNS record pointing at a deleted service lets anyone serve pages on your domain. Here's how it happens, how to find yours and how to fix it.",
        "art": "forgotten",
        "body": """
<p>Most companies have more subdomains than they remember: a site from an old campaign, a staging server, a help centre you moved away from. When the service behind one of them is deleted but its DNS record stays, anyone can claim it.</p>

<h2>How a subdomain takeover works</h2>
<p>Say <code>old.yourcompany.com</code> has a CNAME record pointing to <code>yourapp.herokuapp.com</code>, and you deleted that Heroku app last year. The record still sends visitors there. An attacker creates a new app with the same name on the same provider, and now they decide what loads at <code>old.yourcompany.com</code>.</p>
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
        "description": "A storage bucket made public by mistake can expose customer data to anyone who finds it. Here's how to check AWS, Google Cloud and Azure, and how to lock them down.",
        "art": "coverage",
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
<li>Remove those members, then turn on public access prevention: <code>gcloud storage buckets update gs://NAME --public-access-prevention</code>.</li>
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
    {
        "slug": "six-basics-for-cover",
        "date": "2026-11-29",
        "title": "The six basics we ask for before cover starts",
        "description": "Before Ogbon's cover starts, every business puts six basics in place. Here's what each one is and why it matters.",
        "art": "checks",
        "body": """
<p>Ogbon pays for the loss if an attack gets through. Before cover starts, we ask every business to put six basics in place. They're not paperwork: each one stops a common way attacks succeed.</p>

<h2>1. Ogbon is connected to your systems</h2>
<p>We can only warn you about what we can see. Connecting your web and mobile apps, APIs, cloud and code lets us check them every day, from the outside and the inside.</p>

<h2>2. Two-step login on admin and cloud accounts</h2>
<p>Stolen passwords are one of the most common ways in. A second step, such as an authenticator app, stops a stolen password from being enough on the accounts that can do the most damage.</p>

<h2>3. No critical issue left open past its due date</h2>
<p>When we find something critical, we agree a date to fix it. If you can't make it, tell us before the date and we'll agree a new one.</p>

<h2>4. Two approvals for large payments</h2>
<p>If one account can move money on its own, one hacked account can too. Requiring a second person to approve payments above a set amount stops that. You set this up in your bank and payment tools, not in Ogbon.</p>

<h2>5. Backups attackers can't change</h2>
<p>Ransomware often goes after backups first. Keep backups where attackers can't change or delete them, and test every quarter that you can restore from them.</p>

<h2>6. Report incidents within 72 hours</h2>
<p>The sooner we know, the sooner we can stop the damage and start your claim. If you're not sure whether something is an attack, tell us anyway.</p>
""",
    },
]

NEWS = [
    {
        "slug": "cctv-for-cyberattacks",
        "date": "2026-11-29",
        "title": "Introducing CCTV for cyberattacks",
        "description": "Ogbon now records what happens across a business's systems and every pentest it runs, so customers can replay exactly what happened, step by step.",
        "art": "cctv",
        "body": """
<p>Ogbon today introduced CCTV for cyberattacks. It records activity across the systems a business connects, such as logins, admin actions, API calls and cloud changes, along with every pentest Ogbon runs on them.</p>
<p>The recording is kept outside the customer's systems, so an attacker who gets in can't change or delete it. After an incident, the customer, Ogbon's responders, the claims team and auditors can replay what happened minute by minute.</p>
<p>CCTV records activity, not the content of emails, chats or documents. Access to connected systems is read-only.</p>
<p>More at <a href="/cctv">ogbon.com/cctv</a>.</p>
""",
    },
]

PRESS_EMAIL = "press@ogbon.com"

BOILERPLATE = (
    "Ogbon is cybersecurity with insurance built in. It finds what attackers can reach and helps engineering teams fix "
    "it with ogbon-1, its security model. If an attacker still gets through, Ogbon refunds the customer's platform "
    "fees, or pays for the loss if they added insurance. Ogbon was started in Lagos by the team behind Mono and works with businesses in "
    "the US, the UK and across Africa."
)
