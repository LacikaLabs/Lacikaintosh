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
| HANOIP inventory | IN PROGRESS | Source inventory pinned to `moto-hanoip/android_kernel_motorola_msm-4.14` commit `ab5687e4937cbfaddc1bfa768e32c84472f20074`; CPU, PSCI, GICv3/PDC, timer and board-overlay IDs documented. Physical handset revision, live memory map and boot handoff remain unknown |
| XNU source integration | IN PROGRESS | First Lacikaintosh-owned ARM64 descriptor helper exists; real XNU patch application, full kernel build and boot remain unverified |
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
