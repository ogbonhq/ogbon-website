---
title: "Testing"
description: "Test every verdict with test keys, in development, CI and end-to-end tests."
---

## Test keys

Use a test key pair (`ogb_pub_test_...` and `ogb_sec_test_...`) everywhere except production. Test keys are stateless:

- `POST /v1/protect/tokens` returns stateless `otk_test_...` tokens without writing to your database.
- `POST /v1/protect/verdicts` returns `env: "test"`, synthetic `ses_test_...` / `dev_test_...` IDs, and chooses the
  verdict deterministically from the email:

| Email | Verdict | who | signals |
| --- | --- | --- | --- |
| `amaka+block@example.com` | `block` | `bot` | `throwaway` (high) |
| `amaka+challenge@example.com` | `challenge` | `person` | `new_device` (medium) |
| anything else | `allow` | `person` | none |

- `POST /v1/protect/intent/challenge` and `POST /v1/protect/intent/verify` also support test keys, returning
  `ich_test_...`, `ipt_test_...` and `rcpt_test_...`.
- Test checks don't count towards your plan, make zero database writes or DNS/MX probes, and don't appear in **Agent
  Protection → Sessions**.
- Test keys are rate-limited to **60 requests per minute** per key (HTTP `429` with code `test_rate_limited`). Use a
  live key for production traffic.

## Unit tests

Don't call Ogbon from unit tests. Stub the server SDK and test each branch of your code:

```ts
import { vi } from "vitest";

vi.spyOn(ogbon, "check").mockResolvedValue({ verdict: "block", signals: [], rule: null });
const res = await request(app).post("/api/signup").send({ email: "a@example.com" });
expect(res.status).toBe(403);
```

Also test what happens with no token and when Ogbon times out: `check()` returns `challenge` with
`fallback: "missing_token"` or `"timeout"`.

## End-to-end tests

Tests that drive a real browser through your sign-up or login form get real tokens, so they work as long as the
environment uses test keys. Use the `+block@` and `+challenge@` emails to test your error and challenge screens.

Tests that call your API directly, for example to log in during test setup, send no token and get `challenge`.
Choose one:

- Log in through the form in the browser once, and save the session for the other tests.
- In your test environment only, give test setup its own login route that skips Ogbon. Never deploy it to
  production.

<Warning>
  Ogbon detects AI agents and browser automation, which is what end-to-end test tools are. With live keys, expect
  your tests to be blocked. Always run them against test keys.
</Warning>
