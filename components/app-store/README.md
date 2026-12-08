# App Store compatibility research

**Status: RESEARCH — NO HANOIP TEST**

## Native C implementation

- `app_store_metadata.h`: package metadata structure, architecture flags and validation result codes.
- `app_store_metadata.c`: bounded validation of bundle identifiers, version/name fields, architecture flags and evidence labels.
- `Makefile`: compiles and runs the native C test.

The validator handles descriptive metadata only. It does not query Apple's storefront, download packages, verify code signatures, install apps, or launch them. A metadata record marked as externally verified is only a declaration supplied by the caller, not cryptographic proof.

## Research tracks

1. Storefront/catalog behavior and metadata.
2. App discovery and legitimate download transport.
3. Package validation and installation compatibility.
4. App launch, signing and runtime dependencies.
5. Account, entitlement, purchase and device-trust dependencies.

Keep catalog browsing, downloading, installing, launching, account sign-in, purchases and device trust as separate capabilities. A successful installation of one app does not prove that every App Store feature works.

## Boundaries

- Do not store Apple account credentials, proprietary app packages, signing keys or private service tokens in this repository.
- Do not bypass Apple's security, signing or payment controls.
- GitHub Actions can test our parser and compatibility logic; it cannot make the App Store work on the phone by itself.

Run `make check-native` from the repository root to compile and execute this module's host-side test.
