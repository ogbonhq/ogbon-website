---
title: "Intent Proofs"
sidebarTitle: "Intent Proofs"
description: "Ask for a passkey or device biometric so your server knows a person approved an action, not an AI agent acting alone."
---

AI agents can now fill in forms and click buttons for people. For most actions that's fine. For a few, such as
sending money, changing an account's email or deleting data, you want cryptographic proof that the person approved
this exact action.

**Intent Proofs** (`ogbon-intent-v1`) bind the exact action and canonical parameter digest inside the device's hardware
authenticator (`UV=true` — Face ID, Touch ID, Windows Hello, Android StrongBox/Keystore or iOS Secure Enclave) and
return an offline-verifiable Ed25519 JWS receipt. Manage protected-action policies (`require_human`, `human_or_mandate`,
`adaptive`, `monitor`, `off`), registered hardware keys and receipts in the dashboard under **Agent Protection** →
**Intent Proofs** (`/agent/intent`).

## In the browser (WebAuthn UV)

```ts
import { Protect, getProtectToken } from "@ogbon/protect";

const params = { amount: 24900, currency: "NGN", target: "acct_8821" };

const proof = await Protect.proveIntent("payment", { params });
if (!proof.ok) {
  // proof.errorCode: "user_cancelled", "webauthn_unsupported", ...
  return showError("Confirm the payment to continue.");
}

// proof.intentProofToken (short-lived proof token) & proof.intentReceipt (Ed25519 JWS)
const check = await getProtectToken("payment");
await submitPayment(params, check?.token);
```

The first time, the person is asked to create a platform passkey for your site (`navigator.credentials.create` with
`userVerification: "required"`). After that, one tap confirms (`navigator.credentials.get`).

## On Android (StrongBox / Keystore)

On Android, `OgbonProtect.checkWithIntentProof()` automatically runs `BiometricPrompt` + `CryptoObject` (hardware
ECDSA P-256) when your Intent Policy returns `challenge.kind == "intent_proof"` and attaches `intentProofToken` to the
re-issued token:

```kotlin
val verdict = OgbonProtect.checkWithIntentProof(
    activity = this,
    action = "transfer",
    params = mapOf("amount" to 25000, "currency" to "USD"),
    promptTitle = "Confirm $250.00 transfer",
)
```

See [Android SDK](/sdks/android#hardware-proof-of-human-intent). iOS Secure Enclave signatures (`ios_secure_enclave_uv`)
are also verified natively by `POST /v1/protect/intent/verify`.

## On the server

Send the exact same `params` you're about to act on. Ogbon checks the canonical JSON parameter hash matches what the
person signed (any mismatch invalidates `uv_verified`).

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
| `proven_human` | The person confirmed this exact action with a hardware passkey or device biometric (`uv_verified: true`). |
| `delegated_human` | A verified AI agent acting under a valid signature or customer mandate. |
| `likely_human` | Passive checks passed with no signs of automation, and no biometric step-up was required. |
| `unproven_agent` | An AI agent with no valid signature or human approval. |
| `hostile_automation` | Blocked automation, bot, headless browser, emulator, hooking tool or hostile signal. |

## Offline receipt verification (Ed25519 JWKS)

`intent_receipt` is a compact Ed25519 JWS (`alg: "EdDSA"`, `typ: "ogbon-intent+jwt"`) signed by Ogbon. Store it with
the order or transfer for audits and chargeback disputes. You can verify any receipt offline using Ogbon's RFC 7517
JWKS endpoint:

```
GET https://api.ogbon.com/.well-known/jwks.json
```

(Also available at `GET https://api.ogbon.com/v1/protect/jwks`, and verifiable directly in the dashboard under
**Agent Protection** → **Intent Proofs**.)

## Browser support

Passkeys work in current versions of Chrome, Safari, Edge and Firefox. When they aren't available, `proof.ok` is
false with `errorCode: "webauthn_unsupported"`: fall back to a one-time code with [Challenges](/guides/challenges).
