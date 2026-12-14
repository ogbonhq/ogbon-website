---
title: "Ogbon Agent protection"
sidebarTitle: "Introduction"
description: "Tell people apart from bots, automated browsers and AI agents on your sign-ups, logins and payments."
---

Ogbon Agent protection checks each sensitive request in your app and tells your server whether to **allow** it,
**challenge** it or **block** it. It looks at the device, the network, how the form was filled in and who is in
control of the browser, so you can stop fake accounts, credential stuffing, card testing and AI agents acting
without a person's approval.

It replaces CAPTCHAs. People don't solve puzzles: most never see Ogbon at all, and the rest get a one-time code or a
passkey prompt only when something looks wrong.

## How it fits into your app

<Steps>
  <Step title="Your frontend asks for a token">
    Ogbon's browser SDK runs on your pages. Before a sign-up, login or payment, it gives you a one-time token for
    that action.
  </Step>
  <Step title="Your server asks Ogbon for a verdict">
    Your app sends the token to your server in the `X-Ogbon-Token` header. Your server sends it to Ogbon with your
    secret key and gets `allow`, `challenge` or `block`.
  </Step>
  <Step title="Your server acts on it">
    Go ahead, ask for a one-time code, or stop with a plain error. Every check shows up in the dashboard with the
    signals and the rule behind it.
  </Step>
</Steps>

<CardGroup cols={2}>
  <Card title="Quickstart" icon="rocket" href="/quickstart">
    Protect your sign-up form in about fifteen minutes.
  </Card>
  <Card title="How it works" icon="diagram-project" href="/how-it-works">
    Tokens, verdicts, sessions and the two-second rule.
  </Card>
  <Card title="SDKs" icon="cubes" href="/sdks/overview">
    Browser, React, Next.js and Android, plus Node.js, Python, Go and PHP on the server.
  </Card>
  <Card title="API reference" icon="code" href="/api-reference/introduction">
    Server endpoints, client and Intent Proofs endpoints, JWKS and webhooks.
  </Card>
</CardGroup>

## What you need

- An Ogbon account — sign up free at [my.ogbon.com/signup](https://my.ogbon.com/signup). Your keys are in the
  [dashboard](https://my.ogbon.com) under **Agent Protection**, then **Keys and SDK**.
- A frontend or mobile app you can add the SDK to, and a server that handles the request you want to protect.

## Get help

Ask questions and talk to the Ogbon team in the
[Ogbon developers Slack](https://join.slack.com/t/ogbondevelopers/shared_invite/zt-4kjv5drsm-ArZN0CvcNYO3fKpqyDl2dQ).
Anyone can join with the invite link.
