---
title: "Report events"
description: "Tell Ogbon what happened after you allowed a request, so it catches attacks that look fine one request at a time."
---

Some attacks only show up afterwards: a login that passed Ogbon but had the wrong password, a promo code that
didn't exist, a card that was declined. Report these, and Ogbon counts them per device, IP address and email.

| Event | Report it when | What it catches |
| --- | --- | --- |
| `login_failed` | The password was wrong | Credential stuffing, brute-force logins |
| `code_wrong` | A one-time code or promo code was wrong | Code guessing |
| `card_tried` | A card was tried at checkout | Card testing |
| `card_declined` | Your payment provider declined a card | Card testing |
| `signup_completed` | An account was created | Many accounts on one device |

<CodeGroup>
```ts Node.js
await ogbon.reportEvent({ event: "login_failed", sessionId: req.ogbon.sessionId, email: req.body.email });
```

```python Python
ogbon.report_event("login_failed", session_id=verdict.session_id, email=email)
```

```go Go
client.ReportEvent(ctx, ogbon.EventParams{Event: ogbon.EventLoginFailed, SessionID: verdict.SessionID, Email: email})
```

```php PHP
$ogbon->reportEvent('login_failed', sessionId: $verdict->sessionId, email: $email);
```
</CodeGroup>

Pass the `session_id` from the verdict when you have it: Ogbon fills in the device, IP address and email from the
session. Without a session, pass `ip` and `email`, or `card_hash` for card events.

Reporting events doesn't change the verdict of the request you already allowed. It makes the next request from that
device, address or account more likely to be challenged or blocked.

Don't let a failed report break your request. Send events in the background, or catch errors:

```ts
ogbon.reportEvent({ event: "login_failed", sessionId }).catch(() => {});
```
