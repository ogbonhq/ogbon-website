---
title: "Go live"
description: "Switch to live keys and turn on enforcement without locking real people out."
---

## Checklist

<Steps>
  <Step title="Set your live keys">
    Put the live public key in your frontend's build settings and the live secret key in your server's environment
    as `OGBON_SECRET_KEY`. Keep test keys in development and staging.
  </Step>
  <Step title="Limit where each public key works">
    Under **Agent Protection** → **Keys and SDK**, check each per-asset key's allowed domains, Android package names
    and iOS bundle IDs.
  </Step>
  <Step title="Update your Content Security Policy">
    Add the three allowances in [Content Security Policy](/guides/csp) and check the console for errors on your
    protected pages.
  </Step>
  <Step title="Ship the frontend before the server check">
    See the next section.
  </Step>
  <Step title="Watch the first day">
    In the dashboard, check **Sessions** for real people being challenged or blocked, and your server logs for
    `fallback` reasons. Use **Report a wrong verdict** on a session when Ogbon got it wrong.
  </Step>
</Steps>

## Ship in the right order

Your server's check refuses requests without a token. If you deploy the server check first, everyone on the old
frontend is refused. If you deploy the frontend first, nothing changes until the server checks.

1. **Deploy the frontend** with the SDK and the `X-Ogbon-Token` header. Nothing is enforced yet.
2. **Wait** until people have reloaded. For single-page apps, tabs can stay open for days.
3. **Deploy the server check.**

If you're replacing another check such as a CAPTCHA, you can't remove it from both sides at the same moment. For
the changeover, accept either one on the server: a request with an Ogbon token is checked by Ogbon, and a request
without one but with the old CAPTCHA token is checked the old way. Remove the old path once traffic without an Ogbon
token has stopped.

```ts
app.post("/api/signup", async (req, res, next) => {
  if (!req.get("X-Ogbon-Token") && (await legacyCaptchaPasses(req))) return next();
  return ogbon.protect({ action: "signup" })(req, res, next);
}, createAccount);
```

## Start custom rules in monitor only

Rules are configured **per asset** under **Agent Protection** → **Rules**. Ogbon seeds baseline rules enabled for each
asset (with *new device in a new country* in monitor mode), while any new custom rule you create starts in **monitor
only**: it's recorded in **Sessions** without changing any verdict. Leave a new custom rule in monitor only for a few
days, check what it would have done, then switch it on.

## Fail safe, not open

The server SDKs treat a missing token, a timeout or an Ogbon outage as `challenge`, never `allow`. If you can't
challenge on a route, refusing those requests is the safe choice for sign-ups and payments. For logins, you may
prefer to let people through when the reason is `timeout` or `server_error`, so an outage doesn't lock your
customers out:

```ts
const verdict = await ogbon.check({ token, action: "login", email, ip });
const ogbonDown = verdict.fallback === "timeout" || verdict.fallback === "server_error" || verdict.fallback === "network_error";
if (verdict.verdict === "block" || (verdict.verdict === "challenge" && !ogbonDown)) {
  return res.status(403).json({ error: "Login could not be completed" });
}
```

That's a business decision. Make it per route, and log every fallback.
