---
title: "Errors"
description: "Error codes the API returns, and what to do about each."
---

| HTTP | code | Meaning | What to do |
| --- | --- | --- | --- |
| 400 | `invalid_json` | The body isn't JSON. | Send a JSON object with `Content-Type: application/json`. |
| 400 | `invalid_status` | An outcome's `status` isn't `passed`, `failed` or `abandoned`. | Fix the value. |
| 400 | `invalid_event` | An event's name isn't one Ogbon knows. | Use an [event name](/guides/events). |
| 401 | `invalid_secret_key` | The secret key is missing, revoked, rolled or not a secret key. | Check `OGBON_SECRET_KEY`. A public key (`ogb_pub_`) won't work here. |
| 404 | `not_found` | No session with that ID belongs to your account, or the path is wrong. | Use the `session_id` from a verdict made with the same key pair. |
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
