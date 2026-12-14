---
title: "Actions"
description: "Name what each request does, so the right rules run."
---

An action names what a request does. Rules in your dashboard apply to actions, so a rule for `payment` never
blocks a login.

| Action | Use it for | Rules Ogbon starts you with |
| --- | --- | --- |
| `signup` | Creating an account, accepting an invite | Throwaway and new email domains, many accounts on one device |
| `login` | Signing in, refreshing a session | Brute-force logins, new device in a new country |
| `payment` | Checkout, transfers, payouts, adding a card | Card testing, rooted phones |
| `otp` | Checking a one-time code | Code guessing |
| `promo` | Redeeming a promo code, referral or reward | Code guessing |
| `loan` | Loan and credit applications | Emulators |
| `api` | Server-to-server or API requests | Request floods |

Any other short tag works too, up to 40 characters, such as `forgot_password`, `reset_password` or
`change_email`. Write rules for them in the dashboard like any other action.

## Where to set it

Send the action in both places:

```ts
// Browser
const check = await getProtectToken("signup", { email, form });
```

```ts
// Server
await ogbon.check({ token, action: "signup", email, ip });
```

The server's action is the one your rules use. If you leave it out, Ogbon uses the token's action, then works it
out from `path`: `/signup`, `/register` and `/join` become `signup`; `/login`, `/signin` and `/auth` become
`login`; `/checkout`, `/pay` and `/transfer` become `payment`, and so on.
