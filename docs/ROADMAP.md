# Development roadmap

All milestones begin as research tasks. A milestone changes to complete only when its acceptance criteria are met and evidence is recorded.

## M0 — Repository foundation

- [x] Establish project identity.
- [x] Add version-specific research configuration examples.
- [x] Document evidence labels and repository boundaries.

## M1 — Source and hardware inventory

- [ ] Record the exact HANOIP kernel source repository, branch, and commit.
- [ ] Inventory device-tree files and their provenance.
- [ ] Record verified SoC, CPU, memory, interrupt, timer, and boot facts.
- [ ] Separate observed hardware facts from inferred platform assumptions.

**Acceptance:** inventory documents include exact source references and clearly label unknowns.

## M2 — Build-system audit

- [ ] Inspect HakiOS build scripts and patch workflow.
- [ ] Record licenses and provenance for candidate reusable components.
- [ ] Identify host dependencies and supported build targets.
- [ ] Design a clean Lacikaintosh adapter rather than assuming HakiOS-specific settings apply.

**Acceptance:** a written reuse decision exists for every imported component. No code is copied before review.

## M3 — XNU feasibility

- [ ] Identify the selected XNU source revision and license.
- [ ] Determine the actual supported ARM64 platform assumptions.
- [ ] Document required platform-specific kernel work.
- [ ] Run only reproducible host-side source and configuration checks initially.

**Acceptance:** build results include exact commands, tool versions, source revision, and logs.

## M4 — HANOIP platform research

- [ ] Map boot handoff and memory layout from trustworthy source evidence.
- [ ] Document interrupt controller and timer requirements.
- [ ] Map power, storage, display, touch, audio, Wi-Fi, and other peripherals.
- [ ] Track each driver as verified, observed, hypothesis, unknown, or not working.

**Acceptance:** every claimed capability has a test method and evidence.

## M5 — iOS platform compatibility research

- [ ] Document the distinction between XNU and complete iOS userspace.
- [ ] Identify platform services and framework dependencies at a high level.
- [ ] Record version-specific differences between iOS 26 and iOS 27.
- [ ] Document security and boot-chain constraints without claiming they are solved.

**Acceptance:** a compatibility matrix lists known requirements, blockers, and unknowns.

## M6 — Validation gates

- [ ] Host checks pass.
- [ ] Build artifacts are reproducible and identified by hash.
- [ ] Emulator results are clearly separated from physical-device results.
- [ ] Any physical-device test has a safe, documented recovery plan.
- [ ] Boot is marked confirmed only after repeatable evidence from HANOIP.

## Current release statement

**Research only. Boot not confirmed. No public working release.**
