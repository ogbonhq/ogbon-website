---
title: "Web"
description: "Add Ogbon to any website with npm or a script tag."
---

## Install

<Tabs>
  <Tab title="npm">
    ```bash
    npm install @ogbon/protect
    ```

    ```ts
    import { Protect } from "@ogbon/protect";

    Protect.start({ publicKey: "ogb_pub_live_..." });
    ```

    The package is a small typed loader: it adds Ogbon's runtime from `https://cdn.ogbon.com/protect.js` and waits
    for it. Your app gets detection updates without a new release.
  </Tab>
  <Tab title="Script tag">
    ```html
    <script src="https://cdn.ogbon.com/protect.js" data-public-key="ogb_pub_live_..." async></script>
    ```

    The script starts itself and sets `window.OgbonProtect`:

    ```js
    const { token } = await window.OgbonProtect.check("signup", { email });
    ```

    Script attributes: `data-public-key` (required), `data-debug`, `data-show-block-modal="false"`,
    `data-auto-attach-forms`, `data-auto-check="false"`, `data-capture-email-domain="false"`,
    `data-endpoint`, `data-badge="bottom-right|bottom-left|none"`, `data-theme="dark|light|auto"`,
    `data-above-chat="true|false"`, `data-offset="<px>"`.
  </Tab>
</Tabs>

Start the SDK once, as early as you can, on every page that has a protected form. The earlier it starts, the more
it sees of how the page is used.

## Make a token

```ts
import { getProtectToken } from "@ogbon/protect";

const check = await getProtectToken("signup", { email, form });

await fetch("/api/signup", {
  method: "POST",
  headers: { "Content-Type": "application/json", ...(check ? { "X-Ogbon-Token": check.token } : {}) },
  body: JSON.stringify(payload),
});
```

`getProtectToken` returns `null` instead of throwing when the SDK isn't started or no token could be made. Use
`Protect.check()` to get the full result, including `live: false` when no token was made.

### Check options

<ParamField path="email" type="string">
  The email address typed into the form. Ogbon checks its domain for throwaway and new domains.
</ParamField>
<ParamField path="emailDomain" type="string">The domain alone, if you'd rather not send the address.</ParamField>
<ParamField path="form" type="HTMLFormElement">
  The form being submitted. Ogbon reads how it was filled in, and the email's domain if there's an email field.
</ParamField>
<ParamField path="detail" type="string">A short description shown in the dashboard, such as a path or a promo code.</ParamField>
<ParamField path="timeoutMs" type="number" default="1800">How long to wait for a token.</ParamField>
<ParamField path="showBlockModal" type="boolean" default="true">Show Ogbon's block screen on a `block` verdict.</ParamField>

### Result

<ResponseField name="token" type="string">The one-time token. Empty when `live` is false.</ResponseField>
<ResponseField name="live" type="boolean">Whether a token was made.</ResponseField>
<ResponseField name="expiresIn" type="number">Seconds until the token expires.</ResponseField>
<ResponseField name="verdict" type="'allow' | 'challenge' | 'block'">
  An early verdict. Use it to stop a blocked request, never to let one through.
</ResponseField>
<ResponseField name="sessionId" type="string">The session, for showing a challenge.</ResponseField>

## Start options

<ParamField path="publicKey" type="string" required>Your public key, `ogb_pub_live_...` or `ogb_pub_test_...`.</ParamField>
<ParamField path="autoCheck" type="boolean" default="true">Run a background check for the page as soon as the SDK starts.</ParamField>
<ParamField path="autoAttachForms" type="boolean" default="false">
  Protect forms that have a `data-ogbon-action` attribute: on submit, the token goes into a hidden `ogbonToken`
  field. The server SDKs read that field when there's no header.
</ParamField>
<ParamField path="showBlockModal" type="boolean" default="true">Show Ogbon's block screen on `block`.</ParamField>
<ParamField path="captureEmailDomain" type="boolean" default="true">
  Automatically captures only the email domain (after `@`, never the local part) from email inputs and forms passed to
  `check()`.
</ParamField>
<ParamField path="badge" type="object | false">
  Override the floating **Protected by Ogbon** badge (`{ enabled, theme, position, above_chat, offset }`), or pass
  `false` to hide it. Unset fields inherit from **Settings → General → Protected badge** in the dashboard (fetched via
  `GET /v1/protect/config`).
</ParamField>
<ParamField path="timeoutMs" type="number" default="1800">How long `check()` waits for a token.</ParamField>
<ParamField path="loadTimeoutMs" type="number" default="10000">How long to wait for the runtime script.</ParamField>
<ParamField path="src" type="string">Load the runtime from somewhere else, if you host it yourself.</ParamField>
<ParamField path="nonce" type="string">A CSP nonce for the script tag.</ParamField>
<ParamField path="debug" type="boolean">Log what the SDK does to the console.</ParamField>

## Forms without JavaScript handlers

For plain HTML forms, let the SDK add the token:

```html
<form action="/signup" method="post" data-ogbon-action="signup">
  <input name="email" type="email" />
  <button>Create account</button>
</form>
<script src="https://cdn.ogbon.com/protect.js" data-public-key="ogb_pub_live_..." data-auto-attach-forms></script>
```

## Other calls

| Call | What it does |
| --- | --- |
| `Protect.proveIntent(action, { params })` | Asks for a passkey or biometric. See [Proving human intent](/guides/human-intent). |
| `Protect.challenge(options)` | Shows the code, passkey or proof-of-work screen. See [Challenges](/guides/challenges). |
| `Protect.showBlocked()`, `Protect.hideBlocked()` | Shows or hides the block screen yourself. |
| `window.OgbonProtect.configureBadge(options)`, `hideBadge()` | Overrides or hides the floating **Protected by Ogbon** badge at runtime. |
| `Protect.current()` | The running client, or `null`. |
| `Protect.destroy()` | Stops the SDK and removes its listeners. |

Before your site sends a Content Security Policy, read [Content Security Policy](/guides/csp).
