---
title: "Webhooks"
description: "Get told when Ogbon blocks or challenges a session, a device is blocked or a rule changes."
---

Add an endpoint under **Agent protection**, then **Keys and SDK**, then **Webhooks**. It must use `https://`.
Ogbon sends it a signed test event straight away, and shows you the endpoint's signing secret (`whsec_...`) once.

## Events

| Event | Sent when | data |
| --- | --- | --- |
| `session.blocked` | A verdict was `block` | `session_id`, `device_id`, `action`, `verdict`, `who` |
| `session.challenged` | A verdict was `challenge`, or a challenge outcome was reported | `session_id` and `device_id`, `action`, `verdict`, `who`; or `session_id`, `status`, `outcome` |
| `device.blocked` | Someone blocked a device in the dashboard | `device_id`, `name` |
| `rule.changed` | Someone created or changed a rule | `action` (`created` or `updated`), `rule` |
| `attack.started` | Reserved: you can subscribe to it, but Ogbon doesn't send it yet | |
| `webhook.test` | You added the endpoint | `webhook_id` |

Each webhook is a JSON `POST`:

```json
{
  "id": "evt_8QmZ2kWv1aRt",
  "type": "session.blocked",
  "created_at": "2026-12-14T09:21:07Z",
  "data": {
    "session_id": "ses_4Rk8Wq2n",
    "device_id": "dev_Zt81QnVc",
    "action": "signup",
    "verdict": "block",
    "who": "bot"
  }
}
```

## Check the signature

Every webhook has an `Ogbon-Signature` header:

```
Ogbon-Signature: t=1765704067,v1=5f2c8e...
```

`v1` is the hex HMAC-SHA256 of the timestamp, a full stop and the raw body, keyed with your signing secret. Check
it, and refuse webhooks older than five minutes. The SDKs do both:

<CodeGroup>
```ts Node.js
app.post("/webhooks/ogbon", express.raw({ type: "application/json" }), async (req, res) => {
  try {
    const event = await ogbon.webhooks.verify(req.body, req.get("Ogbon-Signature"), process.env.OGBON_WEBHOOK_SECRET!);
    if (event.type === "session.blocked") await flagSession(event.data.session_id);
    res.sendStatus(200);
  } catch {
    res.sendStatus(400);
  }
});
```

```python Python
from ogbon import SignatureVerificationError, webhooks

@app.post("/webhooks/ogbon")
def ogbon_webhook():
    try:
        event = webhooks.verify(request.get_data(), request.headers.get("Ogbon-Signature"), os.environ["OGBON_WEBHOOK_SECRET"])
    except SignatureVerificationError:
        return "", 400
    return "", 200
```

```go Go
func webhook(w http.ResponseWriter, r *http.Request) {
	body, _ := io.ReadAll(r.Body)
	event, err := ogbon.VerifyWebhook(body, r.Header.Get(ogbon.SignatureHeader), os.Getenv("OGBON_WEBHOOK_SECRET"), 0)
	if err != nil {
		http.Error(w, "bad signature", http.StatusBadRequest)
		return
	}
	_ = event
	w.WriteHeader(http.StatusOK)
}
```

```php PHP
try {
    $event = Ogbon\Webhook::verify(
        file_get_contents('php://input'),
        $_SERVER['HTTP_OGBON_SIGNATURE'] ?? null,
        getenv('OGBON_WEBHOOK_SECRET'),
    );
} catch (Ogbon\Exception\SignatureVerificationException) {
    http_response_code(400);
    exit;
}
```
</CodeGroup>

<Warning>
  Check the signature against the raw body, exactly as it arrived. If your framework parses JSON first and you
  serialise it again, the bytes change and the signature won't match. In Express use `express.raw()` for this
  route.
</Warning>

## Without an SDK

```ts
import crypto from "node:crypto";

const [t, v1] = header.split(",").map((part) => part.split("=")[1]);
const expected = crypto.createHmac("sha256", secret).update(`${t}.${rawBody}`).digest("hex");
const fresh = Math.abs(Date.now() / 1000 - Number(t)) < 300;
const valid = v1.length === expected.length && crypto.timingSafeEqual(Buffer.from(v1), Buffer.from(expected));
```

## Delivery

Answer with any `2xx` within five seconds. The dashboard shows each endpoint's last status code and response time.
Do slow work after you answer, and use the event's `id` to ignore an event you've already handled.
