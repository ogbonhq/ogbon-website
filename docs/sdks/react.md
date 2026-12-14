---
title: "React"
description: "Start Ogbon once with a provider and make tokens from any component."
---

```bash
npm install @ogbon/protect
```

## Add the provider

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

`OgbonProvider` starts the SDK when it mounts and stops it when it unmounts. It takes the same options as
[`Protect.start()`](/sdks/web#start-options). It renders nothing on the server, and it's safe under `StrictMode`.

## Make a token

```tsx LoginForm.tsx
import { useOgbon } from "@ogbon/protect/react";

export function LoginForm() {
  const { getToken } = useOgbon();

  async function onSubmit(email: string, password: string) {
    const check = await getToken("login", { email });
    if (check?.verdict === "block") return;
    await fetch("/api/login", {
      method: "POST",
      headers: { "Content-Type": "application/json", ...(check ? { "X-Ogbon-Token": check.token } : {}) },
      body: JSON.stringify({ email, password }),
    });
  }
  // ...
}
```

`useOgbon()` returns:

| Field | |
| --- | --- |
| `ready` | `true` once the runtime has loaded |
| `getToken(action, options)` | A token result, or `null` |
| `check(action, options)` | The full result, with `live: false` when no token was made |
| `proveIntent(action, options)` | Ask for a passkey or biometric |
| `challenge(options)` | Show the challenge screen |

You don't need to wait for `ready` before calling them: they wait for the runtime themselves.

## Preact

`@ogbon/protect/react` works with Preact through `preact/compat`. Or skip the provider and call
`Protect.start()` once in your entry file, then `getProtectToken()` where you need a token.
