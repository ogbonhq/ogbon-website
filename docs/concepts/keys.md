---
title: "Keys"
description: "Public and secret keys, live and test modes, and where each key is allowed to work."
---

API keys are created **per asset** in **Agent Protection** → **Keys and SDK** in the
[dashboard](https://my.ogbon.com/agent/keys). Each key pair is linked to an asset from your Attack Surface (a domain,
web app, API, Android app or iOS app) and can be created in **live** or **test** mode.

| Key | Format | Use it in | Can it leak? |
| --- | --- | --- | --- |
| Public key | `ogb_pub_live_...`, `ogb_pub_test_...` | The browser and mobile SDKs | Yes. It only makes tokens and intent proofs. |
| Secret key | `ogb_sec_live_...`, `ogb_sec_test_...` | Your server, as `OGBON_SECRET_KEY` | No. It reads verdicts and reports outcomes. Shown once on creation. |
| SDK download token | `ogb_pkg_...` | Gradle / CI for pulling private mobile SDK binaries | No. Read-only access to `pkg.ogbon.com`. |

Secret keys are encrypted at rest and displayed **once** when a key pair is created or rolled — copy it straight into
your secret manager.

<Warning>
  Never put a secret key in frontend code, a mobile app or a public repository. If a secret key leaks, **revoke** the
  key pair in the dashboard right away (revoking stops both the public and secret key immediately with no grace
  period), then create a fresh key pair.
</Warning>

## Test keys

Test keys (`ogb_pub_test_...` and `ogb_sec_test_...`) are completely stateless: they return `otk_test_...` tokens,
write zero live sessions or database rows, run zero DNS/MX email probes, and don't count towards your plan's usage.
They are rate-limited to **60 requests per minute** per key (returning HTTP `429` with code `test_rate_limited`).

With a test secret key, the email chooses the verdict deterministically:

| Email contains | Verdict |
| --- | --- |
| `+block@` | `block`, with `who: bot` and a `throwaway` signal |
| `+challenge@` | `challenge`, with a `new_device` signal |
| anything else | `allow` |

Use them in development, CI and staging. See [Testing](/guides/testing).

## Where a public key works

When you create a key for an asset, Ogbon seeds its allowed origins from that asset. You can customize them per key
under **Keys and SDK**:

- **Web:** your domains. Subdomains are included, so `example.com` covers `app.example.com`. `localhost` always
  works, so you can develop with your live key if you need to.
- **Android:** package names, such as `com.example.app`.
- **iOS:** bundle IDs, such as `com.example.App`.

An empty list allows everywhere. Once you add an entry, tokens from anywhere else are refused with HTTP `403`
(`origin_not_allowed`).

## Rolling vs. revoking a key

- **Roll** generates a new secret (shown once) while keeping the **previous secret valid for 24 hours**, so you can
  update `OGBON_SECRET_KEY` across all your servers with zero downtime.
- **Revoke** immediately invalidates the entire key pair — including the public key, the active secret and any
  previous secret still in its 24-hour rotation window. Use **Revoke** if a key is compromised.

## Private SDK registry tokens

For Android assets, **Keys and SDK** also includes a **Private SDK registry** card where you can generate and revoke
read-only download tokens (`ogb_pkg_...`) for pulling `com.ogbon:protect-android` from `https://pkg.ogbon.com/maven`.
See [Android SDK](/sdks/android).
