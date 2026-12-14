---
title: "Content Security Policy"
description: "The three allowances the browser SDK needs if your site sends a Content Security Policy."
---

If your site sends a `Content-Security-Policy` header, add these:

| Directive | Add | Why |
| --- | --- | --- |
| `script-src` | `https://cdn.ogbon.com` `'wasm-unsafe-eval'` | Loads the SDK and runs its WebAssembly core |
| `connect-src` | `https://api.ogbon.com` | Sends checks and gets tokens |
| `worker-src` | `'self' blob:` | Runs the SDK's background worker |

For example:

```
Content-Security-Policy:
  default-src 'self';
  script-src 'self' https://cdn.ogbon.com 'wasm-unsafe-eval';
  connect-src 'self' https://api.ogbon.com;
  worker-src 'self' blob:;
```

<Note>
  If your policy already has `'unsafe-eval'`, it covers `'wasm-unsafe-eval'`. If it already has `blob:` in
  `worker-src`, you only need `https://api.ogbon.com` in `connect-src`.
</Note>

If your policy uses nonces, pass the nonce to the SDK so its script tag carries it:

```ts
Protect.start({ publicKey, nonce: window.__CSP_NONCE__ });
```

## Check it worked

Open your sign-up page, open the browser's console, and look for `Refused to` errors mentioning `cdn.ogbon.com`,
`api.ogbon.com`, `wasm` or `blob:`. Then call `await Protect.check("signup")`: `live` should be `true`.

If the SDK can't load, `check()` returns `live: false` with no token, and your server gets a request without
one. Your server treats that as a `challenge`, so a broken policy won't let bots through, but it will send real
people to challenges. Watch for a rise in `missing_token` fallbacks after you deploy a policy change.
