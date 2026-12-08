# Apple ID compatibility research

**Status: RESEARCH — NO AUTHENTICATION IMPLEMENTED OR TESTED**

## Native C implementation

- `apple_id_compat.h`: capability flags and assessment result types.
- `apple_id_compat.c`: reports missing platform prerequisites and explicitly returns `INTEGRATION_NOT_IMPLEMENTED` even when all prerequisites are marked present.
- `Makefile`: compiles and runs the native C test.

This is a requirements assessor, not an Apple Account client. It does not collect credentials, create tokens, contact Apple, or claim sign-in support.

## Research questions

- Which public platform frameworks and system services are required?
- Which device identity and hardware-backed trust features are required?
- What Secure Enclave, key-management and attestation capabilities are expected?
- Which behaviors can be tested without connecting to real accounts?

## Security boundaries

- Never collect or store Apple Account credentials, session cookies, tokens or private keys.
- Never attempt to impersonate another device or bypass account security.
- Do not claim sign-in works based only on an App Store download demonstration.
- GitHub Actions validates our source and metadata; it cannot enable Apple Account authentication on HANOIP.

Run `make check-native` from the repository root to compile and execute this module's host-side test.
