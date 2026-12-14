---
title: "Protect sign-ups"
description: "Stop fake accounts, throwaway emails and sign-up bots before the account exists."
---

Fake accounts are where most abuse starts: promo and referral fraud, spam, mule accounts and scraping. Check every
sign-up before you create the account.

## In the browser

Pass the email and the form, so Ogbon can check the email's domain and how the form was filled in.

```tsx SignupForm.tsx
import { useRef, useState } from "react";
import { getProtectToken } from "@ogbon/protect";

export function SignupForm() {
  const formRef = useRef<HTMLFormElement>(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function onSubmit(event: React.FormEvent) {
    event.preventDefault();
    setBusy(true);
    const data = new FormData(formRef.current!);
    const email = String(data.get("email"));

    const check = await getProtectToken("signup", { email, form: formRef.current });
    if (check?.verdict === "block") {
      setError("We can't create an account with this email or device.");
      setBusy(false);
      return;
    }

    const res = await fetch("/api/signup", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        ...(check ? { "X-Ogbon-Token": check.token } : {}),
      },
      body: JSON.stringify(Object.fromEntries(data)),
    });
    setBusy(false);
    if (!res.ok) setError("Sign up could not be completed.");
  }

  return (
    <form ref={formRef} onSubmit={onSubmit}>
      <input name="email" type="email" required />
      <input name="password" type="password" required />
      <button disabled={busy}>{busy ? "Checking..." : "Create account"}</button>
      {error && <p role="alert">{error}</p>}
    </form>
  );
}
```

## On the server

Check the token before you write anything to your database.

<CodeGroup>
```ts Express
app.post(
  "/api/signup",
  express.json(),
  ogbon.protect({ action: "signup" }), // 403 unless Ogbon allows it
  async (req, res) => {
    const user = await createUser(req.body);
    res.status(201).json({ id: user.id });
  },
);
```

```python Django
from ogbon.integrations.django import ogbon_protect

@ogbon_protect(action="signup")
def signup(request):
    user = create_user(request)
    return JsonResponse({"id": user.id}, status=201)
```

```go Go
mux.Handle("POST /api/signup", client.Protect(ogbon.ProtectOptions{Action: "signup"})(signupHandler))
```

```php Laravel
Route::post('/api/signup', SignupController::class)->middleware('ogbon:signup');
```
</CodeGroup>

The middleware reads the token from `X-Ogbon-Token`, the email from the body's `email` field and the IP from the
request, and answers anything but `allow` with HTTP 403.

## After the account is created

Report `signup_completed` with the session, so Ogbon can link the new account to the device and spot one device
making many accounts.

```ts
await ogbon.reportEvent({ event: "signup_completed", sessionId: req.ogbon.sessionId, email: user.email });
```

## Invite and other sign-up routes

Every route that creates an account needs the same check: invite acceptance, social sign-in that creates a new user,
and any API your mobile app uses. Use the `signup` action on all of them, so one set of rules covers them.
