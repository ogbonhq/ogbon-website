---
title: "Proving human intent"
description: "Ask for a passkey or device biometric so your server knows a person approved an action, not an AI agent acting alone."
---

AI agents can now fill in forms and click buttons for people. For most actions that's fine. For a few, such as
sending money, changing an account's email or deleting data, you want proof that the person approved this exact
action.

`proveIntent` asks for a one-tap passkey or device biometric (Face ID, Touch ID, Windows Hello, a fingerprint)
locked to the action and its details. An AI agent can't complete it alone.

## In the browser

```ts
import { Protect, getProtectToken } from "@ogbon/protect";

const params = { amount: 24900, currency: "NGN", target: "acct_8821" };

const proof = await Protect.proveIntent("payment", { params });
if (!proof.ok) {
  // proof.errorCode: "user_cancelled", "webauthn_unsupported", ...
  return showError("Confirm the payment to continue.");
}

const check = await getProtectToken("payment");
await submitPayment(params, check?.token);
```

The first time, the person is asked to create a passkey for your site. After that, one tap confirms.

## On the server

Send the same details you're about to act on. Ogbon checks they match what the person approved.

```ts
const verdict = await ogbon.check({
  token: req.get("X-Ogbon-Token"),
  action: "payment",
  ip: req.ip,
  params: { amount: req.body.amount, currency: req.body.currency, target: req.body.target },
});

if (verdict.verdict !== "allow" || verdict.provenance !== "proven_human") {
  return res.status(403).json({ error: "Payment could not be completed" });
}

await savePayment({ ...req.body, ogbonReceipt: verdict.intentReceipt });
```

| provenance | Meaning |
| --- | --- |
| `proven_human` | The person confirmed with a passkey or biometric. |
| `delegated_human` | An AI agent acting under a mandate the person gave. |
| `likely_human` | No proof, but nothing suggests an agent. |
| `unproven_agent` | An agent, with no proof a person approved. |

## Receipts

`intent_receipt` is a signed record of what was approved. Store it with the order or transfer for audits and
disputes. You can check it at any time with Ogbon's public keys at
`https://api.ogbon.com/.well-known/jwks.json`.

## Browser support

Passkeys work in current versions of Chrome, Safari, Edge and Firefox. When they aren't available, `proof.ok` is
false with `errorCode: "webauthn_unsupported"`: fall back to a one-time code with [Challenges](/guides/challenges).
