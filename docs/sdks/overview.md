---
title: "SDKs"
description: "One SDK in the browser makes tokens. One on your server checks them."
---

<CardGroup cols={3}>
  <Card title="Web" icon="js" href="/sdks/web">
    `@ogbon/protect` or a script tag
  </Card>
  <Card title="React" icon="react" href="/sdks/react">
    `OgbonProvider` and `useOgbon()`
  </Card>
  <Card title="Next.js" icon="n" href="/sdks/nextjs">
    App router, server actions and route handlers
  </Card>
</CardGroup>

<CardGroup cols={2}>
  <Card title="Android" icon="android" href="/sdks/android">
    `com.ogbon:protect-android` via `pkg.ogbon.com/maven`
  </Card>
</CardGroup>

<CardGroup cols={4}>
  <Card title="Node.js" icon="node-js" href="/sdks/node">
    `@ogbon/node`
  </Card>
  <Card title="Python" icon="python" href="/sdks/python">
    `ogbon`
  </Card>
  <Card title="Go" icon="golang" href="/sdks/go">
    `ogbon-go`
  </Card>
  <Card title="PHP" icon="php" href="/sdks/php">
    `ogbon/ogbon-php`
  </Card>
</CardGroup>

Using another language? The server side is one HTTP call: see [Get a verdict](/api-reference/get-a-verdict).

## What every server SDK does

| | Node.js | Python | Go | PHP |
| --- | --- | --- | --- | --- |
| Get a verdict, throwing on errors | `verdict()` | `verdict()` | `Verdict()` | `verdict()` |
| Get a verdict, never failing | `check()` | `check()` | `Check()` | `check()` |
| Report a challenge outcome | `reportOutcome()` | `report_outcome()` | `ReportOutcome()` | `reportOutcome()` |
| Report an event | `reportEvent()` | `report_event()` | `ReportEvent()` | `reportEvent()` |
| Check a webhook | `webhooks.verify()` | `webhooks.verify()` | `VerifyWebhook()` | `Webhook::verify()` |
| Framework helpers | Express, Fetch API | Flask, Django, FastAPI | `net/http` | Laravel |

All of them:

- read `OGBON_SECRET_KEY` from the environment if you don't pass a key, and refuse a public key;
- wait two seconds for Ogbon, then treat the request as a `challenge`;
- treat a missing token as a `challenge`, unless you turn that off for server-to-server routes;
- answer rejected requests with HTTP 403 and a message that doesn't say why.

## Source and distribution

The web and server SDKs plus the Android sample app are open source under the MIT licence at
[github.com/ogbonhq](https://github.com/ogbonhq). The compiled Android SDK (`.aar` with native Rust anti-tamper core)
is distributed through Ogbon's private Maven registry at `https://pkg.ogbon.com/maven` using a read-only download token
(`ogb_pkg_...`) from **Keys and SDK**.
