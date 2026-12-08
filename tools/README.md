# Development tools

Host-side tools should be deterministic, documented and safe by default.
Planned categories include source inspection, configuration validation, log
parsing, device inventory and test orchestration.

## Toolchain capability report

Run:

    make toolchain-report

This reports discovered host tools (including Clang, LLVM linkers and
utilities), Clang's advertised compilation targets, and common SDK locations.
The JSON form is available with:

    python3 tools/detect-toolchain.py --json

The report is informational only. Tool presence does not establish that the
Apple XNU build prerequisites, compatible SDK, target configuration or
linker behavior are satisfied. It never downloads SDKs or installs packages.

Any tool that communicates with a phone must clearly state whether it is
read-only. No flashing, partition writes or firmware extraction is part of the
current scaffold.
