# Apple ID compatibility research

**Status: RESEARCH — NO AUTHENTICATION IMPLEMENTED OR TESTED**

## Code in this directory

- `capabilities.json`: non-secret inventory of platform capabilities and evidence status.
- `validate_capabilities.py`: validates the inventory and prevents unsupported status labels.

The validator is exercised by `tests/test_apple_components.py` and runs through `make check`.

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

Any future implementation must use legitimate account flows and document the supported platform requirements.
