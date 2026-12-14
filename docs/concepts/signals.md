---
title: "Signals"
description: "Every signal Ogbon can return, and what it means."
---

Signals are what Ogbon noticed about a request. Each verdict lists them as `{ key, level }`, where `level` is
`high`, `medium`, `low` or `good`. Rules in your dashboard can match on them.

## Device

| Key | Name | Meaning |
| --- | --- | --- |
| `emulator` | Emulator | The app is running in an Android or iOS emulator. |
| `rooted` | Rooted phone | The Android device is rooted. |
| `jailbroken` | Jailbroken iPhone | The iOS device is jailbroken. |
| `cloned_app` | Cloned app | The app was cloned or repackaged. |
| `hooking` | Hooking tool | A tool such as Frida or Xposed is changing the app at runtime. |
| `headless` | Headless browser | The browser has no screen, as automation tools use. |
| `automation` | Automated browser | The browser is driven by Selenium, Playwright, Puppeteer or similar. |
| `location_spoofed` | Location spoofed | The device's location is faked. |
| `many_accounts` | Many accounts on one device | This device has made or used many accounts. |
| `new_device` | New device for this account | The account hasn't been used from this device before. |
| `blocked_evasion` | Blocked device evasion | A device you blocked is trying again with a changed fingerprint. |

## Network

| Key | Name | Meaning |
| --- | --- | --- |
| `vpn` | VPN | The IP address belongs to a VPN. |
| `proxy` | Residential proxy | The IP address is a residential proxy, often rented by attackers. |
| `datacentre` | Data centre address | The IP address belongs to a hosting provider, not a home or mobile network. |
| `tor` | Tor | The request came through Tor. |
| `throwaway` | Throwaway email domain | The email is from a disposable email service. |
| `new_domain` | New email domain | The email's domain was registered recently. |
| `location_mismatch` | Location mismatch | The device's time zone or language doesn't fit the IP address's country. |
| `shared_ip` | Many accounts on one address | Many accounts came from this IP address. |

## Behaviour

| Key | Name | Meaning |
| --- | --- | --- |
| `fast_form` | Form filled too fast | The form was filled in faster than a person types. |
| `request_rate` | Request rate | Too many requests in a short time. |
| `typing` | Typing rhythm | The typing rhythm doesn't look like a person's. |
| `scripted` | Scripted page order | Pages were visited in an order a script would use. |
| `ai_agent` | AI agent in control | An AI agent is operating the browser. |
| `signed_agent` | Signed AI agent | An AI agent identified itself with a signed request. |
| `guessing` | Codes guessed | Many wrong one-time codes or promo codes. |
| `card_testing` | Card testing | Many cards tried in a short time. |

Ogbon adds signals over time. Treat an unknown key as information, not an error.
