---
title: "Android"
description: "Protect Android apps with hardware-attested device integrity, sealed X25519 telemetry and BiometricPrompt Intent Proofs."
---

The Ogbon Android SDK (`com.ogbon:protect-android`) adds native Rust anti-tamper checks, Google Play Integrity, sealed
`OGB4` telemetry and hardware-backed Proof of Human Intent (`BiometricPrompt` + Android Keystore / StrongBox) to your
app.

- **Requirements:** Android 7.0+ (`minSdk = 24`), `compileSdk = 35`, Kotlin 1.9+ / Java 17
- **Sample app & issue tracker:** [github.com/ogbonhq/protect-android](https://github.com/ogbonhq/protect-android)

## Install

The compiled `.aar` (including the native Rust anti-tamper core) is served from Ogbon's private Maven registry at
`https://pkg.ogbon.com/maven`.

<Steps>
  <Step title="Generate a read-only SDK download token">
    In the [dashboard](https://my.ogbon.com/agent/keys), open **Agent Protection** → **Keys and SDK** (with an
    Android asset added to your Attack Surface). Under **Private SDK registry**, click **Generate SDK token** to create
    a read-only `ogb_pkg_...` pull token.
  </Step>
  <Step title="Add the Ogbon Maven repository">
    In `settings.gradle.kts`:

    ```kotlin settings.gradle.kts
    dependencyResolutionManagement {
        repositories {
            google()
            mavenCentral()
            maven {
                url = uri("https://pkg.ogbon.com/maven")
                credentials {
                    username = "ogbon"
                    password = providers.gradleProperty("ogbonPkgToken")
                        .orElse(providers.environmentVariable("OGBON_PKG_TOKEN"))
                        .get()
                }
            }
        }
    }
    ```

    Store `ogbonPkgToken=ogb_pkg_...` in `~/.gradle/gradle.properties` (or `OGBON_PKG_TOKEN` in CI secrets). Never
    commit the token to source control.
  </Step>
  <Step title="Add the dependency">
    In your app module's `build.gradle.kts`:

    ```kotlin app/build.gradle.kts
    dependencies {
        implementation("com.ogbon:protect-android:1.1.0")
    }
    ```
  </Step>
</Steps>

## Initialise

Start `OgbonProtect` once in `Application.onCreate()` with your Android asset's public key (`ogb_pub_live_...` or
`ogb_pub_test_...`):

```kotlin MyApp.kt
import android.app.Application
import com.ogbon.protect.OgbonProtect
import com.ogbon.protect.core.OgbonConfig

class MyApp : Application() {
    override fun onCreate() {
        super.onCreate()
        OgbonProtect.init(
            application = this,
            publicKey = "ogb_pub_live_...",
            config = OgbonConfig(
                autoEnforce = true,
                autoTrackLifecycle = true,
                autoLaunchCheck = true,
            ),
        )
    }
}
```

### Configuration options (`OgbonConfig`)

<ParamField path="autoEnforce" type="Boolean" default="true">
  Automatically handles block responses using Ogbon's built-in quarantine UI.
</ParamField>
<ParamField path="autoTrackLifecycle" type="Boolean" default="true">
  Tracks foreground presence with 25-second heartbeats (`POST /v1/protect/stream`) and instant background `leave`
  events, plus privacy-safe screen breadcrumbs.
</ParamField>
<ParamField path="autoLaunchCheck" type="Boolean" default="true">
  Runs an initial background check when the app launches.
</ParamField>
<ParamField path="enablePlayIntegrity" type="Boolean" default="true">
  Includes Google Play Integrity signals alongside native Rust probes (Magisk, KernelSU, Zygisk, Frida, Xposed/LSPosed,
  emulators, cloned containers and debugger attachment).
</ParamField>
<ParamField path="cloudProjectNumber" type="Long?">
  Optional Google Cloud project number for Play Integrity Standard/Classic requests.
</ParamField>
<ParamField path="expectedApkCertSha256" type="String?">
  Optional pinned SHA-256 hex digest of your release APK signing certificate to catch repackaged or cloned APKs.
</ParamField>
<ParamField path="strictAdbCheck" type="Boolean" default="false">
  When `false` (default), developer options or USB debugging alone won't trigger a hard block without corroborating
  automation or debugger signals.
</ParamField>
<ParamField path="fetchRemoteConfig" type="Boolean" default="true">
  Fetches `GET /v1/protect/config` on startup to hydrate your org's **Protected by Ogbon** badge settings.
</ParamField>
<ParamField path="badgeOverride" type="OgbonBadgeConfig?">
  Optional local override for the native badge (`enabled`, `theme`, `position`, `aboveChat`).
</ParamField>

## Check a sensitive action

Call `OgbonProtect.check()` before a sign-up, login, promo claim or payment, then send `verdict.token` to your backend
in the `X-Ogbon-Token` header:

```kotlin SignupViewModel.kt
import com.ogbon.protect.OgbonProtect
import com.ogbon.protect.core.OgbonUser

val verdict = OgbonProtect.check(
    action = "signup",
    user = OgbonUser(emailDomain = "gmail.com"), // domain-only, zero PII
)

if (verdict.isAllowed) {
    api.submitSignup(payload, ogbonToken = verdict.token)
}
```

`OgbonProtect.getToken(action, user)` is a shorthand that returns just the `otk_...` token string.

### Automatic OkHttp header attachment

For Retrofit or OkHttp clients, add `OgbonProtectInterceptor` to attach a fresh `X-Ogbon-Token` header automatically:

```kotlin
import com.ogbon.protect.interceptor.OgbonProtectInterceptor
import okhttp3.OkHttpClient

val okHttp = OkHttpClient.Builder()
    .addInterceptor(OgbonProtectInterceptor(hostFilter = { it == "api.yourapp.com" }))
    .build()
```

## Hardware Proof of Human Intent

For transfers, payouts or loan applications, use `OgbonProtect.checkWithIntentProof()` inside a `FragmentActivity`.
When your Intent Policy requires human confirmation (`challenge.kind == "intent_proof"`), it automatically invokes
`BiometricPrompt` backed by an Android Keystore / StrongBox ECDSA P-256 hardware key (`UV=true`) and re-issues a
token bound to the verified proof:

```kotlin TransferActivity.kt
val verdict = OgbonProtect.checkWithIntentProof(
    activity = this,
    action = "transfer",
    params = mapOf("amount" to 25000, "currency" to "USD"),
    promptTitle = "Confirm $250.00 transfer",
)

if (verdict.isAllowed && verdict.uvVerified) {
    // verdict.provenance == "proven_human"
    // verdict.intentReceipt is an offline-verifiable Ed25519 JWS receipt
    api.executeTransfer(payload, ogbonToken = verdict.token)
}
```

You can also run the biometric ceremony directly with `OgbonProtect.proveIntent(activity, action, params)` and pass
`proof.intentProofToken` into `OgbonProtect.check(..., intentProofToken = proof.intentProofToken, params = params)`.

On your server, pass the exact same `params` to `POST /v1/protect/verdicts` so Ogbon verifies parameter parity before
returning `provenance: "proven_human"`.

## Native "Protected by Ogbon" badge

Attach the native trust badge in any `Activity` with one line — it hydrates theme, corner position and enabled state
live from your dashboard settings:

```kotlin MainActivity.kt
override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    setContentView(R.layout.activity_main)
    OgbonProtect.attachBadge(this)
}
```

You can also embed `OgbonProtectedBadgeView` directly in XML or Compose (`AndroidView`).

## Screen breadcrumbs and diagnostics

- Call `OgbonProtect.recordScreen("CheckoutScreen")` from your navigation graph (for example Jetpack Compose `NavHost`)
  to record privacy-safe route transitions.
- Call `OgbonProtect.inspect(action)` to run local probes and `OGB4` sealing without making a network request — useful
  for QA and diagnostics.
