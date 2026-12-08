# Project status

**Overall:** RESEARCH  
**Target:** Motorola Moto G60 (HANOIP)  
**OS targets:** iOS 26 and iOS 27  
**Boot:** NOT CONFIRMED  
**Public working release:** NONE

## Repository milestones

| Area | Status | Notes |
|---|---|---|
| Repository foundation | COMPLETE | Initial documentation and configuration templates committed |
| HANOIP inventory | IN PROGRESS | Initial reported device identity recorded; source verification remains |
| HakiOS build-system audit | NOT STARTED | No code has been imported |
| Patch infrastructure | DOCUMENTED | Policy exists; no patches are claimed as validated |
| XNU platform compatibility | NOT STARTED | Requires source-revision and platform audit |
| iOS userspace compatibility | NOT STARTED | Kernel alone is not the complete iOS platform |
| Physical boot validation | NOT CONFIRMED | No successful HANOIP boot evidence |

## Current host-side check

Run:

```sh
python3 scripts/check-configs.py
```

This validates only the two example configuration files. A passing result is not an XNU build or an iOS boot test.

## Change control

Update this page only when a result has supporting evidence. Include the exact source revision, command, environment, and output for technical claims.
