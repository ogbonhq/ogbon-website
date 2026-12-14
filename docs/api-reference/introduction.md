---
title: "API reference"
sidebarTitle: "Introduction"
description: "Ogbon's Protect API: server verdict, outcome and event endpoints, plus public SDK, Intent Proofs and JWKS endpoints."
---

### Server endpoints (`Authorization: Bearer ogb_sec_...`)

Your server talks to Ogbon with three authenticated calls. The [server SDKs](/sdks/overview) wrap them, so you only
need raw HTTP if you're using another language.

| Call | Use it to |
| --- | --- |
| [`POST /v1/protect/verdicts`](/api-reference/get-a-verdict) | Redeem a token and get `allow`, `challenge` or `block` |
| [`POST /v1/protect/sessions/{session_id}/outcome`](/api-reference/report-a-challenge-outcome) | Report how a challenge ended |
| [`POST /v1/protect/events`](/api-reference/report-an-event) | Report a failed login, wrong code or declined card |

### Client, Intent Proofs & JWKS endpoints (`publicKey: ogb_pub_...` or public)

Called by Ogbon's Web, Android and iOS SDKs (or directly when building custom clients or verifying receipts offline):

| Call | Auth | Use it to |
| --- | --- | --- |
| `POST /v1/protect/tokens` | `publicKey` (`ogb_pub_...`) | Mint a single-use token (`otk_...`) and get an early verdict |
| `POST /v1/protect/intent/challenge` | `publicKey` (`ogb_pub_...`) | Issue a single-use 60s action-bound intent digest |
| `POST /v1/protect/intent/verify` | `publicKey` (`ogb_pub_...`) | Verify WebAuthn UV or native Android/iOS hardware signatures |
| `GET /.well-known/jwks.json` | Public | Fetch Ogbon's RFC 7517 Ed25519 JWKS for offline receipt verification (alias: `/v1/protect/jwks`) |
| `GET /v1/protect/config` | `publicKey` query param | Fetch org-level SDK UI config (Protected badge settings) |
| `GET /v1/protect/seed` | Public | Fetch a platform-aware signed ephemeral challenge seed |
| `POST /v1/protect/stream` | `publicKey` (`ogb_pub_...`) | Send rolling behavioral cadence & live presence heartbeat/leave beacons |
| `POST /v1/protect/breadcrumbs` | `publicKey` (`ogb_pub_...`) | Append privacy-safe journey breadcrumbs to a session |

## Base URL

```
https://api.ogbon.com
```

## Authentication

- **Server endpoints** require your secret key as a bearer token:

```
Authorization: Bearer ogb_sec_live_...
```

- **Client SDK & Intent Proof endpoints** pass your public key (`ogb_pub_live_...` or `ogb_pub_test_...`) in the JSON
  request body (`publicKey`) or query string (`?publicKey=...` on `/v1/protect/config`).

Use a test key pair (`ogb_pub_test_...` / `ogb_sec_test_...`) to choose verdicts deterministically by email while you
build (rate-limited to 60 req/min, zero live session writes). See [Keys](/concepts/keys).

## Requests and responses

Send JSON with `Content-Type: application/json`. Answers are JSON. Errors look like this:

```json
{ "error": { "code": "invalid_secret_key", "message": "Invalid, revoked, or expired secret key." } }
```

See [Errors](/api-reference/errors).

## Timeouts

Give up on Ogbon after **two seconds** and treat the request as a `challenge`. Don't retry a verdict call: the token
may already be used, and a second call can't use the browser's evidence again.

## Example

```bash
curl https://api.ogbon.com/v1/protect/verdicts \
  --max-time 2 \
  -H "Authorization: Bearer $OGBON_SECRET_KEY" \
  -H "Content-Type: application/json" \
  -d '{"token": "otk_9Hq2...", "action": "signup", "email": "amaka.obi@gmail.com", "ip": "102.89.23.4"}'
```

```json
{
  "verdict": "allow",
  "session_id": "ses_4Rk8Wq2n",
  "device_id": "dev_Zt81QnVc",
  "who": "person",
  "action": "signup",
  "platform": "web",
  "trust_tier": "wasm-verified",
  "rule": null,
  "signals": []
}
```
