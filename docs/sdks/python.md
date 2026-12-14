---
title: "Python"
description: "Check Ogbon tokens from Python, with helpers for Flask, Django and FastAPI."
---

```bash
pip install ogbon
```

Python 3.10 or later. [Source on GitHub](https://github.com/ogbonhq/ogbon-python).

## Set up

```python
from ogbon import Ogbon, AsyncOgbon

ogbon = Ogbon()  # reads OGBON_SECRET_KEY
aogbon = AsyncOgbon()  # for asyncio apps
```

Both take `secret_key`, `base_url`, `timeout` (seconds, default `2.0`) and `http_client` (an `httpx.Client` or
`httpx.AsyncClient`). Make one client and share it.

## check()

```python
verdict = ogbon.check(token=token, action="signup", email=email, ip=ip)

verdict.verdict      # "allow", "challenge" or "block"
verdict.allowed      # also .challenged and .blocked
verdict.session_id
verdict.who
verdict.signals      # [{"key": "headless", "level": "high"}]
verdict.fallback     # set when Ogbon couldn't be asked
```

Never raises. Pass `require_token=False` to ask Ogbon even without a token, for
[server-to-server routes](/guides/api-protection). `verdict()` takes the same arguments and raises instead.

Errors: `AuthenticationError` (401), `InvalidRequestError` (400), `NotFoundError` (404), `RateLimitError` (429),
`APIError` (5xx or a bad answer), `APIConnectionError`, `APITimeoutError`. All extend `OgbonError`, with `code`
and `status`.

## Flask

```python
from flask import g
from ogbon.integrations.flask import protect

@app.post("/signup")
@protect(ogbon, action="signup")
def signup():
    verdict = g.ogbon
```

Options: `on_challenge` (`"reject"`, `"next"` or a function that takes the verdict and returns a response),
`email` and `ip` (functions of the request), `require_token`, `on_verdict`, `reject_status`, `reject_message`.
Behind a proxy, use Werkzeug's `ProxyFix` so `request.remote_addr` is the end user's IP.

## Django

```python
# settings.py
OGBON_SECRET_KEY = os.environ["OGBON_SECRET_KEY"]

# views.py
from ogbon.integrations.django import ogbon_protect

@ogbon_protect(action="signup")
def signup(request):
    verdict = request.ogbon
```

For class-based views: `@method_decorator(ogbon_protect(action="signup"), name="post")`. The IP comes from
`REMOTE_ADDR`; pass `ip=lambda request: ...` if your proxy puts it elsewhere.

## FastAPI

```python
from fastapi import Depends
from ogbon import AsyncOgbon, Verdict
from ogbon.integrations.fastapi import OgbonProtect

ogbon = AsyncOgbon()
protect_signup = OgbonProtect(ogbon, action="signup")

@app.post("/signup")
async def signup(body: SignupBody, verdict: Verdict = Depends(protect_signup)):
    ...
```

Raises `HTTPException(403)` unless Ogbon allows the request. `allow_challenge=True` returns challenges to the
route. Run Uvicorn with `--proxy-headers` behind a proxy.

## Outcomes, events and webhooks

```python
ogbon.report_outcome(session_id, status="passed", kind="email_otp", attempts=1, elapsed_ms=8400)
ogbon.report_event("code_wrong", session_id=session_id)

from ogbon import webhooks
event = webhooks.verify(raw_body, signature_header, os.environ["OGBON_WEBHOOK_SECRET"])
```

`webhooks.verify` raises `SignatureVerificationError` when the webhook isn't from Ogbon.
