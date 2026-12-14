---
title: "Challenges"
description: "Ask for a one-time code or a passkey when Ogbon isn't sure, and tell Ogbon how it went."
---

A `challenge` verdict means Ogbon isn't sure. Most of the time it's a real person on a new device, a VPN or a
shared network. Ask them to prove it, then go ahead.

## 1. Let the route see the challenge

By default the server middlewares answer `challenge` with HTTP 403. To challenge instead, let it through and
handle it in the route:

<CodeGroup>
```ts Node.js
app.post("/api/login", express.json(), ogbon.protect({ action: "login", onChallenge: "next" }), async (req, res) => {
  const user = await checkPassword(req.body);
  if (req.ogbon.verdict === "challenge") {
    await sendCode(user.email); // your own email or SMS code
    return res.status(202).json({ challenge: "email_otp", sessionId: req.ogbon.sessionId, hint: maskEmail(user.email) });
  }
  res.json({ token: await startSession(user) });
});
```

```python FastAPI
@app.post("/api/login")
async def login(body: LoginBody, verdict: Verdict = Depends(OgbonProtect(ogbon, action="login", allow_challenge=True))):
    user = await check_password(body)
    if verdict.challenged:
        await send_code(user.email)
        return JSONResponse({"challenge": "email_otp", "session_id": verdict.session_id}, status_code=202)
    return {"token": await start_session(user)}
```

```go Go
client.Protect(ogbon.ProtectOptions{Action: "login", OnChallenge: ogbon.ChallengeNext})(loginHandler)
```

```php Laravel
Route::post('/api/login', LoginController::class)->middleware('ogbon:login,next');
```
</CodeGroup>

## 2. Show the code screen

Ogbon's browser SDK has a challenge screen for email codes, SMS codes, passkeys and an invisible proof of work. It
calls your `onVerify` to check the code on your server, and `onOutcome` when it's done.

```ts
import { Protect } from "@ogbon/protect";

const res = await login(email, password);
if (res.status === 202) {
  const { sessionId, hint } = await res.json();
  await Protect.challenge({
    sessionId,
    kind: "email_otp",
    targetHint: hint, // "a•••@gmail.com"
    onVerify: async ({ code }) => {
      const r = await fetch("/api/login/verify-code", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sessionId, code }),
      });
      return { ok: r.ok, error: r.ok ? undefined : "That code didn't match. Please try again." };
    },
    onOutcome: (outcome) =>
      fetch("/api/login/challenge-outcome", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(outcome),
      }),
  });
}
```

You can use your own code screen instead. Ogbon only needs the outcome.

## 3. Report the outcome

When the challenge ends, report it from your server. The session in the dashboard shows how it ended, and Ogbon
learns which challenges people pass and which bots abandon.

<CodeGroup>
```ts Node.js
await ogbon.reportOutcome(sessionId, { status: "passed", kind: "email_otp", attempts: 1, elapsedMs: 8400 });
```

```python Python
ogbon.report_outcome(session_id, status="passed", kind="email_otp", attempts=1, elapsed_ms=8400)
```

```go Go
client.ReportOutcome(ctx, sessionID, ogbon.OutcomeParams{Status: ogbon.OutcomePassed, Kind: "email_otp", Attempts: 1, ElapsedMs: 8400})
```

```php PHP
$ogbon->reportOutcome($sessionId, 'passed', kind: 'email_otp', attempts: 1, elapsedMs: 8400);
```
</CodeGroup>

| status | When |
| --- | --- |
| `passed` | The code or passkey was right. |
| `failed` | Too many wrong codes, or the passkey failed. |
| `abandoned` | The person closed the screen or never entered a code. |

`kind` is `email_otp`, `sms_otp`, `passkey` or `pow`. Report a wrong code as an event too (`code_wrong`), so Ogbon
can spot code guessing.

<Note>
  Check the code on your server, and keep track of which session it belongs to. Report the outcome from your
  server, not the browser: only your server holds the secret key.
</Note>
