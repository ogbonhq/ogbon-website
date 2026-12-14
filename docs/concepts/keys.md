---
title: "Keys"
description: "Public and secret keys, live and test modes, and where each key is allowed to work."
---

Each Ogbon account has two key pairs, **live** and **test**, in **Agent protection**, then **Keys and SDK**.

| Key | Format | Use it in | Can it leak? |
| --- | --- | --- | --- |
| Public key | `ogb_pub_live_...`, `ogb_pub_test_...` | The browser and mobile SDKs | Yes. It only makes tokens. |
| Secret key | `ogb_sec_live_...`, `ogb_sec_test_...` | Your server, as `OGBON_SECRET_KEY` | No. It reads verdicts and reports outcomes. |

<Warning>
  Never put a secret key in frontend code, a mobile app or a public repository. If one leaks, roll it in the
  dashboard: the old secret stops working at once.
</Warning>

## Test keys

Test keys never touch your live sessions or your plan's usage, and they let you choose the verdict by email:

| Email contains | Verdict |
| --- | --- |
| `+block@` | `block`, with `who: bot` and a `throwaway` signal |
| `+challenge@` | `challenge`, with a `new_device` signal |
| anything else | `allow` |

Use them in development, CI and staging. See [Testing](/guides/testing).

## Where a public key works

Under **Keys and SDK**, list where your public key may be used:

- **Web:** your domains. Subdomains are included, so `example.com` covers `app.example.com`. `localhost` always
  works, so you can develop with your live key if you need to.
- **Android:** package names, such as `com.example.app`.
- **iOS:** bundle IDs, such as `com.example.App`.

An empty list allows everywhere. Once you add an entry, tokens from anywhere else are refused.

## Rolling a secret key

**Roll** gives you a new secret and shows it once. Update `OGBON_SECRET_KEY` everywhere your servers run before you
roll, or plan a short window where checks fall back to `challenge` with the reason `invalid_secret_key`.
