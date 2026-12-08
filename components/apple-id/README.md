# Apple ID compatibility research

**Status: NOT IMPLEMENTED — NOT TESTED**

This area documents the dependencies that would be required for Apple account sign-in and related services on an experimental Darwin platform.

Research questions:
- Which public platform frameworks and system services are required?
- Which device identity and hardware-backed trust features are required?
- What Secure Enclave, key-management and attestation capabilities are expected?
- Which behaviors can be tested without connecting to real accounts?

Boundaries:
- Do not collect or store Apple ID credentials, session cookies, tokens or private keys.
- Do not attempt to impersonate another device or bypass account security.
- Do not claim sign-in works based only on an App Store download demonstration.

Any future implementation must use legitimate account flows and document the supported platform requirements.
