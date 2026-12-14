---
title: "Node.js"
description: "Check Ogbon tokens from Node.js, Bun, Deno and edge runtimes."
---

```bash
npm install @ogbon/node
```

Node.js 20 or later. No dependencies. [Source on GitHub](https://github.com/ogbonhq/ogbon-node).

## Set up

```ts
import Ogbon from "@ogbon/node";

const ogbon = new Ogbon(); // reads OGBON_SECRET_KEY
```

<ParamField path="secretKey" type="string">Your secret key. Defaults to `OGBON_SECRET_KEY`.</ParamField>
<ParamField path="timeoutMs" type="number" default="2000">How long to wait for Ogbon.</ParamField>
<ParamField path="baseUrl" type="string" default="https://api.ogbon.com/v1">Defaults to `OGBON_API_URL`, then Ogbon's API.</ParamField>
<ParamField path="fetch" type="typeof fetch">A fetch implementation to use instead of the global one.</ParamField>

Make one client and share it.

## check()

```ts
const verdict = await ogbon.check({
  token: req.get("X-Ogbon-Token"),
  action: "signup",
  email: req.body.email,
  ip: req.ip,
});
// { verdict: "allow", sessionId: "ses_...", deviceId: "dev_...", who: "person", signals: [], rule: null, ... }
```

Never throws. Returns `challenge` with `fallback` set when there's no token or Ogbon doesn't answer in time. Pass
`requireToken: false` to ask Ogbon even without a token, for [server-to-server routes](/guides/api-protection).

Fields are camelCase (`sessionId`, `trustTier`, `uvVerified`, `intentReceipt`). `verdict.raw` has the answer as
Ogbon sent it.

## verdict()

The same call, but it throws instead of falling back:

```ts
import { OgbonAuthenticationError, OgbonTimeoutError } from "@ogbon/node";

try {
  const verdict = await ogbon.verdict({ token, action: "login" });
} catch (error) {
  if (error instanceof OgbonTimeoutError) { /* ... */ }
}
```

Errors: `OgbonAuthenticationError` (401), `OgbonInvalidRequestError` (400), `OgbonNotFoundError` (404),
`OgbonRateLimitError` (429), `OgbonAPIError` (5xx or a bad answer), `OgbonConnectionError`, `OgbonTimeoutError`.
All extend `OgbonError`, with `code` and `status`.

## Express

```ts
app.post("/api/signup", express.json(), ogbon.protect({ action: "signup" }), (req, res) => {
  req.ogbon; // the verdict
});
```

<ParamField path="action" type="string" required>The action this route protects.</ParamField>
<ParamField path="onChallenge" type="'reject' | 'next' | function" default="'reject'">
  `next` lets challenges reach the route. A function `(req, res, next, verdict)` handles them yourself.
</ParamField>
<ParamField path="onReject" type="(req, res, verdict) => void">Send your own response for rejected requests.</ParamField>
<ParamField path="email" type="(req) => string">Read the email. Defaults to `req.body.email`.</ParamField>
<ParamField path="ip" type="(req) => string">Read the end user's IP. Defaults to `req.ip`.</ParamField>
<ParamField path="requireToken" type="boolean" default="true">Reject requests without a token without calling Ogbon.</ParamField>
<ParamField path="onVerdict" type="(verdict, req) => void">Called with every verdict, for logging.</ParamField>

The token comes from `X-Ogbon-Token`, or the `ogbonToken` body field for forms the browser SDK protected. Behind a
load balancer, set `app.set("trust proxy", ...)` so `req.ip` is the end user's address. The middleware also works
with Connect and plain `http` servers.

## Fetch API: Next.js, Hono, Bun, Deno, Workers

```ts
const verdict = await ogbon.checkRequest(request, { action: "signup", email });
```

Reads the token, path and user agent from the `Request`, and the IP from `cf-connecting-ip`, `x-real-ip` or
`x-forwarded-for`. Pass `ip` yourself if your platform doesn't set those headers.

## Outcomes, events and webhooks

```ts
await ogbon.reportOutcome(sessionId, { status: "passed", kind: "email_otp", attempts: 1, elapsedMs: 8400 });
await ogbon.reportEvent({ event: "card_declined", sessionId, cardHash: card.bin });
const event = await ogbon.webhooks.verify(rawBody, signatureHeader, process.env.OGBON_WEBHOOK_SECRET!);
```

`webhooks.verify` throws `OgbonSignatureError` when the webhook isn't from Ogbon. It's also exported on its own as
`verifyWebhook`.
