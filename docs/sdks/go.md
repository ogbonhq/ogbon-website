---
title: "Go"
description: "Check Ogbon tokens from Go, with net/http middleware."
---

```bash
go get github.com/ogbonhq/ogbon-go
```

Go 1.21 or later. Standard library only. [Source on GitHub](https://github.com/ogbonhq/ogbon-go).

## Set up

```go
import ogbon "github.com/ogbonhq/ogbon-go"

client, err := ogbon.NewClient("") // reads OGBON_SECRET_KEY
```

Options: `ogbon.WithTimeout(d)` (default two seconds), `ogbon.WithBaseURL(u)`, `ogbon.WithHTTPClient(h)`. The
client is safe to share between goroutines.

## Check

```go
verdict := client.Check(ctx, ogbon.CheckParams{VerdictParams: ogbon.VerdictParams{
	Token:  r.Header.Get(ogbon.TokenHeader),
	Action: "signup",
	Email:  email,
	IP:     ip,
}})

verdict.Verdict   // ogbon.Allow, ogbon.Challenge or ogbon.Block
verdict.Allowed() // also Challenged() and Blocked()
verdict.SessionID
verdict.Fallback  // set when Ogbon couldn't be asked
```

`Check` never fails. Set `AllowMissingToken: true` to ask Ogbon even without a token, for
[server-to-server routes](/guides/api-protection). `client.Verdict(ctx, params)` returns `(*Verdict, error)`
instead.

Errors are `*ogbon.Error` with `Status`, `Code` and `Message`. Test the kind with `errors.Is`:
`ErrAuthentication`, `ErrInvalidRequest`, `ErrNotFound`, `ErrRateLimit`, `ErrAPI`, `ErrConnection`,
`ErrTimeout`, `ErrSignature`.

## Middleware

```go
mux.Handle("POST /signup", client.Protect(ogbon.ProtectOptions{Action: "signup"})(signupHandler))

func signupHandler(w http.ResponseWriter, r *http.Request) {
	verdict, _ := ogbon.VerdictFromContext(r.Context())
	// ...
}
```

`ProtectOptions`: `Action`, `OnChallenge` (`ogbon.ChallengeReject` or `ogbon.ChallengeNext`), `OnReject`,
`OnVerdict`, `Email`, `IP`, `AllowMissingToken`. The middleware reads the email from a JSON or form body and puts
the body back for your handler. The IP defaults to `r.RemoteAddr`: behind a proxy, set `IP` to read your proxy's
header. It works with any router that takes `func(http.Handler) http.Handler`, such as chi.

## Outcomes, events and webhooks

```go
client.ReportOutcome(ctx, sessionID, ogbon.OutcomeParams{Status: ogbon.OutcomePassed, Kind: "email_otp", Attempts: 1})
client.ReportEvent(ctx, ogbon.EventParams{Event: ogbon.EventCardDeclined, SessionID: sessionID, CardHash: bin})

event, err := ogbon.VerifyWebhook(rawBody, r.Header.Get(ogbon.SignatureHeader), secret, 0)
```

A tolerance of `0` uses five minutes. A negative one turns the age check off.
