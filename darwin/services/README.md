# Darwin service-manifest research

This directory defines a small, host-testable subset of property-list fields
used to describe launch-style services.

The validator lives in `darwin/tools/validate_service.py`. It checks manifest
structure only. It is **not** Apple's `launchd`, does not start processes,
does not install services, and does not establish compatibility with iOS.

The accepted subset currently checks:

- reverse-DNS-style `Label`
- non-empty `ProgramArguments` with an absolute executable path
- optional `RunAtLoad` and `KeepAlive` types
- positive `StartInterval`
- absolute stdout/stderr log paths

Run all repository checks with `make check`. The tests use temporary,
synthetic property lists and do not touch the host service manager.
