---
title: "How it works"
description: "Tokens, verdicts, sessions, and what happens when Ogbon is slow or blocked."
---

## The flow

```mermaid
sequenceDiagram
    participant B as Browser (Ogbon SDK)
    participant S as Your server
    participant O as Ogbon API
    B->>O: check("signup"): device, network and behaviour signals
    O-->>B: one-time token (and an early verdict)
    B->>S: POST /api/signup with X-Ogbon-Token
    S->>O: POST /v1/protect/verdicts with token and secret key
    O-->>S: allow, challenge or block
    S-->>B: create the account, ask for a code, or refuse
```

1. **The SDK watches the page.** From the moment it starts, Ogbon's browser SDK records how the page is used:
   typing rhythm, pointer movement, page order, and signs of automation such as headless browsers or an AI agent
   in control. It doesn't read what people type into your form. If you pass `email` to `check()`, Ogbon gets the
   address; if you pass only the form, it reads just the email's domain.
2. **`check()` makes a token.** When the person submits, `check(action)` sends a sealed summary to Ogbon and gets a
   one-time token back, plus an early verdict.
3. **Your server redeems the token.** It sends the token to `POST /v1/protect/verdicts` with your secret key, plus
   the email and the end user's IP. Ogbon matches the token to the browser session, runs your rules and answers.

## Tokens

- A token works **once**, for **two minutes**. Ask for a new one for every submit, not once per page.
- A token belongs to one action. A `login` token sent to your sign-up route is still checked, but your sign-up
  rules use the action you send from the server, so always send `action`.
- Never cache verdicts against a token, and never accept a token you already used: Ogbon treats a replayed token
  as a new request with no browser evidence behind it.

## Verdicts

| Verdict | What your server does |
| --- | --- |
| `allow` | Go ahead: create the account, log them in, take the payment. |
| `challenge` | Ask for a one-time code by email or SMS, or a passkey, and go ahead once it's right. See [Challenges](/guides/challenges). |
| `block` | Stop. Show a plain error that doesn't say why, so attackers learn nothing. |

Read more in [Verdicts](/concepts/verdicts).

## The two-second rule

If Ogbon hasn't answered your server within **two seconds**, treat the request as a `challenge`. The server SDKs
do this for you: `check()` returns `challenge` with a `fallback` reason (`timeout`, `network_error` and so on) and
never throws.

Treat a request **without a token** as a `challenge` too, unless the route is meant for server-to-server calls.
A missing token usually means the script was blocked, and blocking the script must not be a way around Ogbon.

## Sessions and devices

Each live verdict creates or continues a **session** (`ses_...`) on a **device** (`dev_...`). Use the `session_id` to
[report how a challenge ended](/guides/challenges) and to [report events](/guides/events) such as a failed login.
In the dashboard under **Agent Protection**, **Sessions** shows every live check with its timeline, **Intent Proofs**
tracks hardware-confirmed actions and signed receipts, and **Fingerprints** shows devices, their tampering flags and
the accounts made on each one.

## Rules

Rules are scoped **per asset** and run in order from the top; the first one that matches decides the verdict. For each
asset, Ogbon seeds baseline rules for common attacks — blocking throwaway email domains on sign-up, challenging
unknown AI agents, blocking brute-force logins, code guessing, card testing, automated bots and more — enabled by
default (with *new device in a new country* starting in **monitor only**). Any new custom rule you create starts in
**monitor only**, recording what it would have done without changing any verdict until you switch it on. When no rule
matches, Ogbon decides from the risk score: `allow` below 60, `challenge` from 60, `block` from 90.
