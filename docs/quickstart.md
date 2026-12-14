---
title: "Quickstart"
description: "Protect a sign-up form with Ogbon: add the browser SDK, send the token, check it on your server."
---

This guide protects a sign-up form. The same steps work for logins, password resets and payments: only the
action name changes.

<Steps>
  <Step title="Get your keys">
    Sign up free at [my.ogbon.com/signup](https://my.ogbon.com/signup), then open **Agent Protection** → **Keys and
    SDK** in the [dashboard](https://my.ogbon.com). API keys are created per asset, each with a public key and a
    secret key:

    | Key | Starts with | Where it goes |
    | --- | --- | --- |
    | Public key | `ogb_pub_` | Your frontend or mobile app. Safe to ship. |
    | Secret key | `ogb_sec_` | Your server only, as `OGBON_SECRET_KEY`. Shown once on creation. |

    Use a **test** key pair (`ogb_pub_test_...` / `ogb_sec_test_...`) while you build. Test keys are stateless and
    let you pick the verdict by email so you can test every branch without writing to your live sessions. See
    [Testing](/guides/testing).
  </Step>

  <Step title="Add the browser SDK">
    <Tabs>
      <Tab title="npm">
        ```bash
        npm install @ogbon/protect
        ```

        ```ts main.ts
        import { Protect } from "@ogbon/protect";

        Protect.start({ publicKey: import.meta.env.VITE_OGBON_PUBLIC_KEY });
        ```
      </Tab>
      <Tab title="Script tag">
        ```html
        <script src="https://cdn.ogbon.com/protect.js" data-public-key="ogb_pub_test_..." async></script>
        ```

        The script starts itself and sets `window.OgbonProtect`.
      </Tab>
      <Tab title="React">
        ```tsx App.tsx
        import { OgbonProvider } from "@ogbon/protect/react";

        export default function App() {
          return (
            <OgbonProvider publicKey={import.meta.env.VITE_OGBON_PUBLIC_KEY}>
              <Routes />
            </OgbonProvider>
          );
        }
        ```
      </Tab>
    </Tabs>
  </Step>

  <Step title="Send a token with the form">
    Before you submit, ask for a token for the `signup` action and send it in the `X-Ogbon-Token` header.

    ```ts signup.ts
    import { getProtectToken } from "@ogbon/protect";

    async function signUp(form: HTMLFormElement, email: string, password: string) {
      const check = await getProtectToken("signup", { email, form });

      // Ogbon shows its block screen itself. Stop here so the request isn't sent.
      if (check?.verdict === "block") return;

      return fetch("/api/signup", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          ...(check ? { "X-Ogbon-Token": check.token } : {}),
        },
        body: JSON.stringify({ email, password }),
      });
    }
    ```

    <Note>
      The verdict in the browser is an early answer you can use to stop a request. Never use it to let one through:
      anyone can change code in their browser. Only the verdict your server gets counts.
    </Note>
  </Step>

  <Step title="Check the token on your server">
    Install the server SDK and ask Ogbon for a verdict before you create the account.

    <CodeGroup>
    ```ts Node.js
    import Ogbon from "@ogbon/node";

    const ogbon = new Ogbon(); // reads OGBON_SECRET_KEY

    app.post("/api/signup", express.json(), async (req, res) => {
      const verdict = await ogbon.check({
        token: req.get("X-Ogbon-Token"),
        action: "signup",
        email: req.body.email,
        ip: req.ip,
      });

      if (verdict.verdict !== "allow") {
        return res.status(403).json({ error: "Sign up could not be completed" });
      }
      // Create the account
    });
    ```

    ```python Python
    from ogbon import Ogbon

    ogbon = Ogbon()  # reads OGBON_SECRET_KEY

    @app.post("/api/signup")
    def signup():
        verdict = ogbon.check(
            token=request.headers.get("X-Ogbon-Token"),
            action="signup",
            email=request.json["email"],
            ip=request.remote_addr,
        )
        if not verdict.allowed:
            return {"error": "Sign up could not be completed"}, 403
        # Create the account
    ```

    ```go Go
    client, _ := ogbon.NewClient("") // reads OGBON_SECRET_KEY

    verdict := client.Check(r.Context(), ogbon.CheckParams{VerdictParams: ogbon.VerdictParams{
        Token:  r.Header.Get("X-Ogbon-Token"),
        Action: "signup",
        Email:  body.Email,
        IP:     clientIP(r),
    }})
    if !verdict.Allowed() {
        http.Error(w, "Sign up could not be completed", http.StatusForbidden)
        return
    }
    // Create the account
    ```

    ```php PHP
    $ogbon = new Ogbon\Ogbon(); // reads OGBON_SECRET_KEY

    $verdict = $ogbon->check(
        token: $request->header('X-Ogbon-Token'),
        action: 'signup',
        email: $request->input('email'),
        ip: $request->ip(),
    );
    if (!$verdict->isAllowed()) {
        return response()->json(['error' => 'Sign up could not be completed'], 403);
    }
    // Create the account
    ```

    ```bash curl
    curl https://api.ogbon.com/v1/protect/verdicts \
      -H "Authorization: Bearer $OGBON_SECRET_KEY" \
      -H "Content-Type: application/json" \
      -d '{"token": "otk_9Hq2...", "action": "signup", "email": "amaka.obi@gmail.com", "ip": "102.89.23.4"}'
    ```
    </CodeGroup>

    `check()` never throws. If the token is missing, or Ogbon hasn't answered within two seconds, it returns
    `challenge`, so a person can still get through with a one-time code and a bot can't get through by blocking
    the script.
  </Step>

  <Step title="Try each verdict">
    With your test keys, sign up as `you+block@example.com` and `you+challenge@example.com`. You should get a
    `block` and a `challenge`, and any other email gets `allow`. Test keys are stateless (up to 60 requests/minute)
    and don't write to your live dashboard; once you switch to live keys, every real check appears under **Agent
    Protection** → **Sessions**.
  </Step>
</Steps>

## Next steps

<CardGroup cols={2}>
  <Card title="Handle challenges" icon="key" href="/guides/challenges">
    Ask for a one-time code instead of turning people away.
  </Card>
  <Card title="Protect logins" icon="right-to-bracket" href="/guides/login">
    Stop credential stuffing and report failed logins.
  </Card>
  <Card title="Content Security Policy" icon="shield-halved" href="/guides/csp">
    The three allowances the SDK needs.
  </Card>
  <Card title="Go live" icon="flag-checkered" href="/guides/go-live">
    Switch to live keys without locking anyone out.
  </Card>
</CardGroup>
