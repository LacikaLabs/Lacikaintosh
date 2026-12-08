# Patch management

This directory is reserved for reviewed, project-owned patches and patch-series metadata.

## Rules

1. Keep iOS 26 and iOS 27 patch series separate when their targets differ.
2. Every patch must state its upstream source, license, author/provenance, purpose, and target revision.
3. Never import a patch solely because it exists in HakiOS; inspect its contents and license first.
4. Do not apply patches automatically to an unknown source revision.
5. Keep generated binaries and proprietary Apple components out of patch series.
6. A patch is not validated until its application and relevant tests are recorded.

## Planned layout

```text
patches/
├── ios26/
│   └── series
└── ios27/
    └── series
```

The version directories and series files will be added when there are reviewed patches to track. Empty placeholder patches are intentionally avoided.
