---
title: "Webhooks"
description: "The events Ogbon sends, their payloads and how they're signed."
---

Ogbon sends a signed `POST` to your endpoint for the events you choose. Set endpoints up under **Agent
protection**, then **Keys and SDK**.

## Payload

```json
{
  "id": "evt_8QmZ2kWv1aRt",
  "type": "session.blocked",
  "created_at": "2026-12-14T09:21:07Z",
  "data": { "session_id": "ses_4Rk8Wq2n", "device_id": "dev_Zt81QnVc", "action": "signup", "verdict": "block", "who": "bot" }
}
```

<ResponseField name="id" type="string">The event's ID. Use it to ignore an event you've already handled.</ResponseField>
<ResponseField name="type" type="string">
  `session.blocked`, `session.challenged`, `device.blocked`, `rule.changed` or `webhook.test`.
  `attack.started` is reserved.
</ResponseField>
<ResponseField name="created_at" type="string">When the event happened, in ISO 8601.</ResponseField>
<ResponseField name="data" type="object">The event's details. See [Webhooks](/guides/webhooks) for each type.</ResponseField>

## Signature

```
Ogbon-Signature: t=1765704067,v1=5f2c8e...
```

- `t` is when Ogbon sent it, in Unix seconds.
- `v1` is the hex HMAC-SHA256 of `t`, a full stop and the raw body, keyed with the endpoint's signing secret
  (`whsec_...`).

Compute the signature yourself, compare it in constant time, and refuse webhooks where `t` is more than five
minutes from your clock. The SDKs' `verify` functions do all three: see [Webhooks](/guides/webhooks#check-the-signature).

## Answering

Answer with any `2xx` within five seconds.
