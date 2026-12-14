---
title: "Verdicts"
description: "What allow, challenge and block mean, and the rest of the verdict object."
---

Every call to `POST /v1/protect/verdicts` returns a verdict object:

```json
{
  "verdict": "block",
  "session_id": "ses_4Rk8Wq2n",
  "device_id": "dev_Zt81QnVc",
  "who": "bot",
  "action": "signup",
  "platform": "web",
  "trust_tier": "wasm-verified",
  "provenance": "hostile_automation",
  "uv_verified": false,
  "hardware_key_id": null,
  "intent_receipt": "eyJhbGciOiJFZERTQSIsInR5cCI6Im9nYm9uLWludGVudCtqd3Qi...",
  "intent_chain": [
    { "step": "silicon", "label": "Verified SDK telemetry", "detail": "Encrypted session from web", "verified": true },
    { "step": "unverified", "label": "No human confirmation", "detail": "Unverified AI agent or automated traffic", "verified": false },
    { "step": "action", "label": "Action: signup", "detail": "Standard route check", "verified": false },
    { "step": "receipt", "label": "Signed receipt (block)", "detail": "Tamper-proof audit record · rcpt_...", "verified": false }
  ],
  "rule": { "id": "rul_throwaway", "name": "Block throwaway email domains" },
  "signals": [
    { "key": "throwaway", "level": "high" },
    { "key": "headless", "level": "high" }
  ],
  "email_domain": ["mailinator.com", "Throwaway"]
}
```

## verdict

<ResponseField name="verdict" type="'allow' | 'challenge' | 'block'" required>
  - `allow`: go ahead.
  - `challenge`: ask for a one-time code or a passkey, then go ahead if it's right. If you can't challenge on this
    route, refuse the request like a block.
  - `block`: stop. Return a plain error such as "Sign up could not be completed". Don't say why.
</ResponseField>

## who

<ResponseField name="who" type="string">
  - `person`: a person using a normal browser or app.
  - `bot`: a script, headless browser or automation tool.
  - `ai_agent`: an AI agent is in control of the browser.
  - `verified_agent`: an AI agent that signed its requests and that you allow, such as an assistant acting for
    your customer.
</ResponseField>

## The other fields

<ResponseField name="session_id" type="string">
  The session in your dashboard. Keep it to [report a challenge outcome](/guides/challenges) or
  [events](/guides/events).
</ResponseField>
<ResponseField name="device_id" type="string">The device Ogbon recognised.</ResponseField>
<ResponseField name="action" type="string">The action Ogbon recorded. See [Actions](/concepts/actions).</ResponseField>
<ResponseField name="platform" type="'web' | 'android' | 'ios' | 'api'">Where the request came from.</ResponseField>
<ResponseField name="trust_tier" type="string">
  How much Ogbon could verify about the device, from strongest to weakest: `hardware-attested`, `native-verified`,
  `sdk-verified`, `wasm-verified`, `ts-fallback`, `unverified`.
</ResponseField>
<ResponseField name="rule" type="object | null">
  The rule that decided the verdict, as `{ id, name }`. `null` means no rule matched and Ogbon decided from the
  risk score.
</ResponseField>
<ResponseField name="signals" type="array">
  What Ogbon noticed, as `{ key, level }`. `level` is `high`, `medium`, `low` or `good`. See
  [Signals](/concepts/signals).
</ResponseField>
<ResponseField name="uv_verified" type="boolean">
  True when the person confirmed this action with a passkey or device biometric. See
  [Proving human intent](/guides/human-intent).
</ResponseField>
<ResponseField name="provenance" type="string">
  Whether a person stands behind the action: `proven_human`, `delegated_human`, `likely_human`,
  `unproven_agent` or `hostile_automation`.
</ResponseField>
<ResponseField name="hardware_key_id" type="string | null">
  The ID (`hwk_...`) of the registered hardware key that signed the action when `uv_verified` is true.
</ResponseField>
<ResponseField name="intent_receipt" type="string | null">
  A signed Ed25519 JWS (`alg: "EdDSA"`, `typ: "ogbon-intent+jwt"`) audit record of the verdict and provenance.
  Verify offline against `https://api.ogbon.com/.well-known/jwks.json`.
</ResponseField>
<ResponseField name="intent_chain" type="array">
  Ordered list of evidence hops for this decision (`silicon`, `human_uv`/`delegation`/`passive`/`unverified`,
  `action`, `receipt`), each with `{ step, label, detail, verified }`.
</ResponseField>
<ResponseField name="email_domain" type="[string, string]">
  Present when `email` or `email_domain` was evaluated, as `[domain, classification]` (for example
  `["mailinator.com", "Throwaway"]`).
</ResponseField>
<ResponseField name="challenge" type="object">
  Present when the rule or intent policy asks for a particular challenge, as `{ kind, prompt }`.
</ResponseField>
<ResponseField name="env" type="'test'">
  Present and set to `"test"` when called with a test secret key (`ogb_sec_test_...`).
</ResponseField>
<ResponseField name="quota_exceeded" type="boolean">
  Present and `true` when your plan's monthly sessions are used up. Ogbon then answers `allow` without checking,
  so your app keeps working. Upgrade in the dashboard to turn checks back on.
</ResponseField>

## fallback (SDKs only)

When a server SDK's `check()` couldn't get an answer, it returns `challenge` and sets `fallback` to the reason:

| fallback | Meaning |
| --- | --- |
| `missing_token` | The request had no `X-Ogbon-Token`. |
| `timeout` | Ogbon didn't answer within two seconds. |
| `network_error` | Ogbon couldn't be reached. |
| `server_error` | Ogbon answered with an error. |
| `invalid_secret_key` | The secret key is missing, revoked or wrong. |
| `invalid_request` | Ogbon refused the request as invalid. |
| `rate_limited` | Too many requests. |
| `bad_response` | The answer wasn't a verdict. |

Log `fallback` with the request. A steady stream of `invalid_secret_key` or `missing_token` usually means a
configuration problem, not an attack.
