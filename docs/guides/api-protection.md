---
title: "Protect APIs"
description: "Check server-to-server and API requests that don't come from a browser with Ogbon's SDK."
---

Some requests never pass through a page with Ogbon's SDK on it: your public API, webhooks from partners, or a
mobile backend you don't control. You can still ask Ogbon for a verdict without a token. Ogbon then decides from
the IP address, the user agent, the email and the request rate.

```ts
const verdict = await ogbon.check({
  action: "api",
  ip: req.ip,
  userAgent: req.get("user-agent"),
  path: req.path,
  email: apiKeyOwner.email,
  requireToken: false, // ask Ogbon even with no token
});
```

In Express:

```ts
app.use("/v1", ogbon.protect({ action: "api", requireToken: false }));
```

Without a token Ogbon has less to go on, so verdicts lean on network signals such as `datacentre`, `tor` and
`request_rate`. The `api` action starts with a rule that blocks request floods.

<Warning>
  Only use `requireToken: false` on routes that never come from your own pages. On a sign-up or login route, a
  missing token should be a `challenge`, or blocking Ogbon's script becomes a way around it.
</Warning>

## Verified AI agents

AI agents that act for your customers can sign their requests (HTTP Message Signatures, RFC 9421). Ogbon checks
the signature and returns `who: "verified_agent"`. Allow them with the rule **Allow verified AI agents acting for
customers**, which is on by default, and challenge or block agents that don't identify themselves.
