# Platform components

This directory tracks research into higher-level platform features and their dependencies.

Each component must have its own README, evidence log, tests where practical, and an explicit status. A directory is not evidence that a feature works.

Initial research areas:
- `apple-id/`: account sign-in dependencies and platform trust requirements
- `app-store/`: catalog, download, installation and app-launch compatibility
- `audio/`, `brightness/`, `camera/`, `location/`: platform-facing hardware services
- `metal/`: graphics API and GPU compatibility research
- `sep/`: Secure Enclave dependency research

Do not store Apple credentials, tokens, private keys, proprietary binaries or extracted service secrets here.
