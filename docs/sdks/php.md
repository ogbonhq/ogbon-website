---
title: "PHP"
description: "Check Ogbon tokens from PHP, with Laravel middleware."
---

```bash
composer require ogbon/ogbon-php
```

PHP 8.1 or later with the curl extension. [Source on GitHub](https://github.com/ogbonhq/ogbon-php).

## Set up

```php
$ogbon = new Ogbon\Ogbon(); // reads OGBON_SECRET_KEY
```

The constructor takes `secretKey`, `baseUrl`, `timeout` (seconds, default `2.0`) and `httpClient` (anything that
implements `Ogbon\Http\HttpClient`).

## check()

```php
$verdict = $ogbon->check(token: $token, action: 'signup', email: $email, ip: $ip);

$verdict->verdict;        // "allow", "challenge" or "block"
$verdict->isAllowed();    // also isChallenged() and isBlocked()
$verdict->sessionId;
$verdict->signals;        // [['key' => 'headless', 'level' => 'high']]
$verdict->fallback;       // set when Ogbon couldn't be asked
```

Never throws. Pass `requireToken: false` to ask Ogbon even without a token, for
[server-to-server routes](/guides/api-protection). `verdict()` takes the same arguments and throws instead.

Exceptions: `AuthenticationException` (401), `InvalidRequestException` (400), `NotFoundException` (404),
`RateLimitException` (429), `ApiException` (5xx or a bad answer), `ConnectionException`, `TimeoutException`, all
in `Ogbon\Exception` and extending `OgbonException`, with `errorCode` and `status`.

## Laravel

```php bootstrap/app.php
->withMiddleware(function (Middleware $middleware) {
    $middleware->alias(['ogbon' => \Ogbon\Laravel\ProtectRequest::class]);
})
```

```php routes/web.php
Route::post('/signup', SignupController::class)->middleware('ogbon:signup');
Route::post('/login', LoginController::class)->middleware('ogbon:login,next'); // let challenges through
```

The verdict is on `$request->attributes->get('ogbon')`. The middleware builds its client from
`OGBON_SECRET_KEY`; bind `Ogbon\Ogbon` in a service provider to configure it yourself. Configure trusted proxies
so `$request->ip()` is the end user's IP.

## Outcomes, events and webhooks

```php
$ogbon->reportOutcome($sessionId, 'passed', kind: 'email_otp', attempts: 1, elapsedMs: 8400);
$ogbon->reportEvent('login_failed', sessionId: $sessionId, email: $email);

$event = Ogbon\Webhook::verify($request->getContent(), $request->header('Ogbon-Signature'), config('services.ogbon.webhook_secret'));
```

`Webhook::verify` throws `SignatureVerificationException` when the webhook isn't from Ogbon.
