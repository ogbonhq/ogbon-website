---
title: "Next.js"
description: "Add Ogbon to a Next.js app router project, and check tokens in route handlers and server actions."
---

## In the browser

Add the script to your root layout:

```tsx app/layout.tsx
import Script from "next/script";

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        {process.env.NEXT_PUBLIC_OGBON_PUBLIC_KEY && (
          <Script
            src="https://cdn.ogbon.com/protect.js"
            data-public-key={process.env.NEXT_PUBLIC_OGBON_PUBLIC_KEY}
            strategy="afterInteractive"
          />
        )}
        {children}
      </body>
    </html>
  );
}
```

Or use the React provider in a client component:

```tsx app/providers.tsx
"use client";
import { OgbonProvider } from "@ogbon/protect/react";

export function Providers({ children }: { children: React.ReactNode }) {
  return <OgbonProvider publicKey={process.env.NEXT_PUBLIC_OGBON_PUBLIC_KEY!}>{children}</OgbonProvider>;
}
```

Set `NEXT_PUBLIC_OGBON_PUBLIC_KEY` in your environment and in your hosting provider's build settings. Next.js
inlines `NEXT_PUBLIC_` variables at build time, so redeploy after you set it.

## In a route handler

```ts app/api/signup/route.ts
import Ogbon from "@ogbon/node";

const ogbon = new Ogbon();

export async function POST(request: Request) {
  const body = await request.json();
  const verdict = await ogbon.checkRequest(request, { action: "signup", email: body.email });
  if (verdict.verdict !== "allow") {
    return Response.json({ error: "Sign up could not be completed" }, { status: 403 });
  }
  // Create the account
  return Response.json({ ok: true }, { status: 201 });
}
```

`checkRequest` reads the token from `X-Ogbon-Token` and the IP from `cf-connecting-ip`, `x-real-ip` or the first
`x-forwarded-for` address. On Vercel those headers are set by the platform. Elsewhere, only trust them behind a
proxy that sets them, or pass `ip` yourself.

## In a server action

Server actions can't read custom headers from `fetch`, so pass the token as an argument:

```tsx app/signup/form.tsx
"use client";
import { getProtectToken } from "@ogbon/protect";
import { signUp } from "./actions";

export function SignupForm() {
  async function action(formData: FormData) {
    const check = await getProtectToken("signup", { email: String(formData.get("email")) });
    await signUp(formData, check?.token ?? null);
  }
  return <form action={action}>{/* fields */}</form>;
}
```

```ts app/signup/actions.ts
"use server";
import { headers } from "next/headers";
import Ogbon from "@ogbon/node";

const ogbon = new Ogbon();

export async function signUp(formData: FormData, ogbonToken: string | null) {
  const h = await headers();
  const verdict = await ogbon.check({
    token: ogbonToken,
    action: "signup",
    email: String(formData.get("email")),
    ip: h.get("x-forwarded-for")?.split(",")[0]?.trim(),
  });
  if (verdict.verdict !== "allow") throw new Error("Sign up could not be completed");
  // Create the account
}
```

`getProtectToken` works with either setup: the script tag in the layout or the provider.
