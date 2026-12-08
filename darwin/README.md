# Darwin integration

This area is for research into the Darwin operating-system layer above XNU: system libraries, launch services, process startup, filesystem integration and platform services.

## First implemented subsystem

- `tools/validate_service.py` parses and validates a conservative, host-testable subset of launch-style service property lists.
- `services/README.md` documents the accepted fields and limitations.
- `../tests/test_darwin_services.py` covers valid and invalid manifests.

This is a manifest validation tool, **not** an implementation of Apple's `launchd` and not proof of iOS compatibility. It never starts or installs a service.

XNU alone is not iOS. Keep proprietary Apple userspace and firmware out of this repository. Document source provenance and compatibility constraints for every experiment.
