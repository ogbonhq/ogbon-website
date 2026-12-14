---
title: "Protect password resets"
description: "Stop bots from flooding inboxes with reset emails and from taking over accounts through the reset flow."
---

A password reset has two requests, and both need a check:

| Request | Action | What it stops |
| --- | --- | --- |
| Asking for the reset email | `forgot_password` | Bots sending thousands of reset emails, and finding out which emails have accounts. |
| Setting the new password | `reset_password` | Automated account takeover with stolen reset links. |

## In the browser

```ts
// Forgot password
const check = await getProtectToken("forgot_password", { email, form });
if (check?.verdict === "block") return showError("We can't reset the password from this device.");
await api.forgotPassword({ email }, check?.token);

// Reset password, on the page the email links to
const check2 = await getProtectToken("reset_password", { form });
if (check2?.verdict === "block") return showError("We can't reset the password from this device.");
await api.resetPassword({ token: resetToken, password }, check2?.token);
```

## On the server

```ts
app.post("/api/forgot-password", express.json(), ogbon.protect({ action: "forgot_password" }), sendResetEmail);
app.post("/api/reset-password", express.json(), ogbon.protect({ action: "reset_password" }), setNewPassword);
```

<Tip>
  Answer the forgot-password request the same way whether or not the email has an account, so the route can't be
  used to find out who your customers are. Ogbon's 403 message is the same for every rejected request for the
  same reason.
</Tip>

`forgot_password` and `reset_password` are your own action names, so Ogbon has no rules for them until you add
some. Start with a copy of your login rules in monitor only, check **Sessions** for a few days, then switch them on.
