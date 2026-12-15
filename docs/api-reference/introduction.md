---
title: "API reference"
sidebarTitle: "Introduction"
description: "Ogbon's server API: get a verdict, report a challenge outcome, report an event."
---

Your server talks to Ogbon with three calls. The [server SDKs](/sdks/overview) wrap them, so you only need this
page if you're using another language.

| Call | Use it to |
| --- | --- |
| [`POST /v1/protect/verdicts`](/api-reference/get-a-verdict) | Redeem a token and get `allow`, `challenge` or `block` |
| [`POST /v1/protect/sessions/{session_id}/outcome`](/api-reference/report-a-challenge-outcome) | Report how a challenge ended |
| [`POST /v1/protect/events`](/api-reference/report-an-event) | Report a failed login, wrong code or declined card |

## Base URL

```
https://api.ogbon.com
```

## Authentication

Send your secret key as a bearer token:

```
Authorization: Bearer ogb_sec_live_...
```

Secret keys start with `ogb_sec_`. Use a test key (`ogb_sec_test_...`) to choose verdicts by email while you
build. See [Keys](/concepts/keys).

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
