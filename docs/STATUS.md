# Project status

**Overall:** RESEARCH  
**Target:** Motorola Moto G60 (HANOIP)  
**OS targets:** iOS 26 and iOS 27  
**Boot:** NOT CONFIRMED  
**Public working release:** NONE

## Repository milestones

| Area | Status | Notes |
|---|---|---|
| Repository foundation | COMPLETE | Identity, target profile, version templates and audit documentation exist |
| HakiOS structure audit | COMPLETE | Used as an architectural reference; no code imported |
| Initial architecture scaffold | COMPLETE | ARM64, kernel, driver, Darwin, userland, tools and workbench areas documented |
| Apple ID research | DOCUMENTED | No sign-in implementation or HANOIP test |
| App Store research | DOCUMENTED | Installation, download, account, purchase and activation are tracked separately |
| HANOIP inventory | IN PROGRESS | Initial reported device identity recorded; source verification remains |
| XNU source integration | NOT STARTED | No upstream source is vendored or pinned |
| Driver implementation | NOT STARTED | No complete HANOIP driver is claimed |
| iOS userspace compatibility | NOT STARTED | Kernel alone is not the complete iOS platform |
| Physical boot validation | NOT CONFIRMED | No successful HANOIP boot evidence |

## Available host-side checks

Run:

```sh
make check
```

or:

```sh
python3 scripts/check-configs.py
```

These checks validate only repository configuration templates. They do not compile XNU, build iOS, test hardware, install apps or boot the phone.

## Change control

Update this page only when a result has supporting evidence. Include the exact source revision, command, environment and output for technical claims. Use VERIFIED, OBSERVED, HYPOTHESIS, UNKNOWN, NOT WORKING or NOT TESTED consistently.
