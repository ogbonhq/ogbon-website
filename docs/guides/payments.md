---
title: "Protect payments"
description: "Stop card testing and payments from tampered devices, and prove a person approved a transfer."
---

## Check the payment

```ts
// Browser
const check = await getProtectToken("payment", { detail: "/checkout" });

// Server
const verdict = await ogbon.check({
  token: req.get("X-Ogbon-Token"),
  action: "payment",
  email: customer.email,
  ip: req.ip,
  cardHash: card.bin, // or your own card fingerprint
});
```

`cardHash` lets Ogbon see the same card tried across devices and accounts, and many cards tried from one device.
Send the card's BIN (first six or eight digits) or your own fingerprint. Ogbon hashes it again before storing it.
Never send a full card number.

## Report declines

When your payment provider declines a card, tell Ogbon. Declines are how card testing shows up.

```ts
if (charge.status === "declined") {
  await ogbon.reportEvent({ event: "card_declined", sessionId: verdict.sessionId, cardHash: card.bin });
}
```

Report `card_tried` for every attempt if you want Ogbon to count attempts as well as declines.

## Transfers and payouts

For money leaving an account, prove a person approved this exact transfer, not an AI agent acting alone. Ask for a
passkey or device biometric with the amount and recipient, then send the same details to your server:

```ts
const params = { amount: 50000, currency: "NGN", to: "0123456789" };
const proof = await Protect.proveIntent("payment", { params });
if (!proof.ok) return showError("Confirm the transfer to continue.");

const check = await getProtectToken("payment");
await api.transfer(params, check?.token);
```

```ts
const verdict = await ogbon.check({ token, action: "payment", ip: req.ip, params: req.body });
if (verdict.verdict !== "allow" || verdict.provenance !== "proven_human") return res.status(403).end();
// Save verdict.intentReceipt with the transfer
```

If the details your server sends don't match what the person approved, Ogbon doesn't count the proof. See
[Proving human intent](/guides/human-intent).
