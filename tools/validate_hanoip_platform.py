#!/usr/bin/env python3
"""Validate the evidence-labelled HANOIP platform inventory."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "devices" / "hanoip" / "platform.json"


def validate(profile: dict) -> list[str]:
    errors: list[str] = []
    if profile.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    device = profile.get("device", {})
    if device.get("codename") != "hanoip":
        errors.append("device codename must be hanoip")
    evidence = profile.get("evidence", {})
    if evidence.get("classification") != "reference_device_tree":
        errors.append("evidence must be labelled reference_device_tree")
    if not evidence.get("source_url") or not evidence.get("source_files"):
        errors.append("device-tree source provenance is required")
    commit = evidence.get("source_commit", "")
    if not isinstance(commit, str) or len(commit) != 40 or any(ch not in "0123456789abcdef" for ch in commit):
        errors.append("evidence.source_commit must be a full lowercase Git commit SHA")
    if evidence.get("source_branch") != "14" or evidence.get("repository_archived") is not True:
        errors.append("source branch/archive provenance must be explicit")
    if isinstance(commit, str) and commit and commit not in str(evidence.get("source_url", "")):
        errors.append("source_url must point to the pinned source commit")
    cpu = profile.get("cpu_topology", {})
    if cpu.get("cpu_count") != 8 or len(cpu.get("affinity_ids", [])) != 8:
        errors.append("expected eight documented CPU affinity IDs")
    if cpu.get("cluster_counts") != [6, 2]:
        errors.append("expected documented 6+2 CPU cluster grouping")
    if cpu.get("enable_method") != "psci":
        errors.append("CPU enable method must remain evidence-backed PSCI")
    psci = profile.get("psci", {})
    if psci.get("compatible") != "arm,psci-1.0" or psci.get("method") != "smc":
        errors.append("PSCI compatible/method mismatch")
    gic = profile.get("interrupt_controllers", {}).get("gic", {})
    if gic.get("compatible") != "arm,gic-v3":
        errors.append("expected GICv3 from reference device tree")
    timer = profile.get("architectural_timer", {})
    if timer.get("compatible") != "arm,armv8-timer":
        errors.append("architectural timer compatible is missing")
    if profile.get("installed_phone_board_revision") != "unknown_not_read_from_user_device":
        errors.append("do not infer the individual phone's board revision")
    if profile.get("implementation_status") != "inventory_only":
        errors.append("platform profile must remain inventory_only until implemented")
    if profile.get("boot_confirmed") is not False:
        errors.append("boot_confirmed must remain false")
    bluetooth = profile.get("subsystem_evidence", {}).get("bluetooth", {})
    if bluetooth.get("status") != "disabled_by_project_policy":
        errors.append("Bluetooth must remain disabled by project policy")
    return errors


def main() -> int:
    try:
        profile = json.loads(PROFILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"HANOIP platform inventory: FAIL: {exc}")
        return 1
    errors = validate(profile)
    if errors:
        print("HANOIP platform inventory: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("HANOIP platform inventory: PASS")
    print("Reference metadata only; no phone probing, kernel integration, or boot is claimed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
