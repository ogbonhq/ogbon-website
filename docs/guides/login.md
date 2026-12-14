---
title: "Protect logins"
description: "Stop credential stuffing and brute-force attacks, and tell Ogbon about failed logins."
---

Credential stuffing tries leaked email and password pairs against your login. Each attempt looks valid on its own,
so you need to see the device and behaviour behind it, and count the failures.

## In the browser

```ts api/auth.ts
import { getProtectToken } from "@ogbon/protect";

export async function login(email: string, password: string) {
  const check = await getProtectToken("login", { email });
  return fetch("/api/login", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      ...(check ? { "X-Ogbon-Token": check.token } : {}),
    },
    body: JSON.stringify({ email, password }),
  });
}
```

If your app logs people in straight after another step, such as accepting an invite, get a fresh `login` token for
that request too. Each token works once.

## On the server

Check the token **before** you check the password. That way a blocked attacker learns nothing about whether the
password was right, and your password hashing isn't spent on bots.

```ts
app.post("/api/login", express.json(), ogbon.protect({ action: "login" }), async (req, res) => {
  const user = await findUser(req.body.email);
  const ok = user && (await verifyPassword(user, req.body.password));

  if (!ok) {
    // Tell Ogbon, so it can count failures per device, IP and email
    await ogbon.reportEvent({ event: "login_failed", sessionId: req.ogbon.sessionId, email: req.body.email });
    return res.status(401).json({ error: "Wrong email or password" });
  }
  res.json({ token: await startSession(user) });
});
```

## Challenges on login

A new device in a new country is often the real person travelling. Rather than block, challenge: let the route
see the verdict and send a one-time code to the account's email.

```ts
app.post("/api/login", express.json(), ogbon.protect({ action: "login", onChallenge: "next" }), async (req, res) => {
  const user = await checkPassword(req.body);
  if (req.ogbon.verdict === "challenge") {
    await sendLoginCode(user);
    return res.status(202).json({ challenge: "email_otp", sessionId: req.ogbon.sessionId });
  }
  res.json({ token: await startSession(user) });
});
```

See [Challenges](/guides/challenges) for showing the code screen and reporting the result.

## Refresh tokens and automated tests

- Don't check token refreshes or other calls that happen without the person doing anything. Check the login
  itself.
- End-to-end tests that log in by calling your API directly won't have a token, so they get 403. Run them
  against an environment that uses your test keys and drive the real login form, or give tests their own login
  path that only exists in that environment. See [Testing](/guides/testing).
