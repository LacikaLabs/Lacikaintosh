# App Store compatibility research

**Status: RESEARCH — NO HANOIP TEST**

## Code in this directory

- `catalog.json`: synthetic catalog fixture; it is not a real App Store response.
- `validate_catalog.py`: validates catalog metadata and rejects claims that fixture entries are downloadable.

The validator is covered by `tests/test_apple_components.py` and runs through `make check`.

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
