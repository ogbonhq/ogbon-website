---
title: "Errors"
description: "Error codes the API returns, and what to do about each."
---

| HTTP | code | Meaning | What to do |
| --- | --- | --- | --- |
| 400 | `invalid_json` | The body isn't JSON. | Send a JSON object with `Content-Type: application/json`. |
| 400 | `invalid_status` | An outcome's `status` isn't `passed`, `failed` or `abandoned`. | Fix the value. |
| 400 | `invalid_event` | An event's name isn't one Ogbon knows. | Use an [event name](/guides/events). |
| 400 | `invalid_or_expired_challenge` | The Intent Proof challenge expired (60s TTL) or was already used. | Request a fresh challenge via `POST /v1/protect/intent/challenge`. |
| 401 | `invalid_secret_key` | The secret key is missing, revoked, expired or not a secret key. | Check `OGBON_SECRET_KEY`. A public key (`ogb_pub_`) won't work here. |
| 401 | `invalid_public_key` | The public key is missing, unknown, revoked or doesn't start with `ogb_pub_`. | Check the `publicKey` passed to the client SDK. |
| 403 | `origin_not_allowed` | The request's web domain, Android package or iOS bundle ID isn't in this key's allowed list. | Add the domain or app ID under **Agent Protection → Keys and SDK**. |
| 403 | `intent_proof_failed:<reason>` | Hardware WebAuthn or Android/iOS signature verification failed (e.g. `user_verification_required`, `signature_invalid`). | Re-run the hardware verification prompt with `UV=true`. |
| 404 | `not_found` | No session with that ID belongs to your account, or the path is wrong. | Use the `session_id` from a live verdict made with the same key pair. |
| 404 | `unknown_hardware_key` | Assertion referenced a `credentialId` not registered for this org. | Fall back to hardware registration (`mode: "register"`). |
| 429 | `test_rate_limited` | Test key exceeded **60 requests/minute**. | Slow down test requests or switch to a live key for production traffic. |
| 5xx | | Ogbon had a problem. | Treat the request as a `challenge`. |

The verdicts endpoint answers `200` for every token, including used, expired or made-up ones: Ogbon checks those
without browser evidence, which usually ends in `challenge` or `block`. A bad token is never an error.

## In the SDKs

| | Node.js | Python | Go | PHP |
| --- | --- | --- | --- | --- |
| 401 | `OgbonAuthenticationError` | `AuthenticationError` | `ErrAuthentication` | `AuthenticationException` |
| 400 | `OgbonInvalidRequestError` | `InvalidRequestError` | `ErrInvalidRequest` | `InvalidRequestException` |
| 404 | `OgbonNotFoundError` | `NotFoundError` | `ErrNotFound` | `NotFoundException` |
| 429 | `OgbonRateLimitError` | `RateLimitError` | `ErrRateLimit` | `RateLimitException` |
| 5xx, bad answer | `OgbonAPIError` | `APIError` | `ErrAPI` | `ApiException` |
| Can't connect | `OgbonConnectionError` | `APIConnectionError` | `ErrConnection` | `ConnectionException` |
| Timed out | `OgbonTimeoutError` | `APITimeoutError` | `ErrTimeout` | `TimeoutException` |

`check()` in every SDK turns these into a `challenge` verdict with a `fallback` reason, so you only meet them if you
call `verdict()`, `reportOutcome()` or `reportEvent()`.
