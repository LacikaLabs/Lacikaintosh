# App Store and Apple account research

## Why these are separate questions

A report that an app was installed through an App Store interface is useful evidence of an installation path, but it does not by itself prove that Apple ID sign-in, activation, purchases, subscriptions, entitlement checks, updates or every storefront operation work.

HakiOS public material has described Apple account services and the App Store as unsupported/not a project goal, while a later community post reported a first App Store installation. Lacikaintosh treats this as a lead to investigate, not proof of complete service support.

## Workstreams

| Workstream | What must be demonstrated | Current status |
|---|---|---|
| Storefront/catalog | Browse and retrieve app metadata | NOT TESTED |
| Download | Legitimate app download completes and validates | NOT TESTED |
| Installation | Package installs through the intended system path | NOT TESTED |
| Launch | Installed app launches and runs correctly | NOT TESTED |
| Apple ID | Legitimate account sign-in and session handling | NOT TESTED |
| Purchases/entitlements | Legitimate authorization and entitlement checks | NOT TESTED |
| Activation/device trust | Required device identity and hardware trust | NOT TESTED |

## HANOIP constraints to investigate

- Secure Enclave / hardware-backed key availability and compatibility
- Device identity and platform attestation requirements
- Darwin framework and service dependencies
- Code signing, package validation and entitlement behavior
- Network, certificate and time synchronization requirements

Do not bypass authentication, payment, code-signing or device-security controls. Do not store credentials, tokens, proprietary application packages or private keys.

## Evidence standard

Every future result must include the date, device model/build, software revision, exact test scope, reproducible steps at a safe high level, and an unambiguous result. Distinguish a community demonstration from a result reproduced by Lacikaintosh.
