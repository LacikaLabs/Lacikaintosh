#!/usr/bin/env python3
"""Validate the source-backed HANOIP inventory; never probes or modifies a phone."""
from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "devices" / "hanoip" / "hardware.json"


def validate(data: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["root must be a JSON object"]
    if data.get("schema_version") != 2:
        errors.append("schema_version must be 2")
    device = data.get("device")
    if not isinstance(device, dict):
        return errors + ["device must be an object"]

    expected = {
        "manufacturer": "Motorola",
        "product": "Moto G60",
        "model": "XT2135-2",
        "codename": "hanoip",
        "architecture": "arm64",
        "android_version": "12",
        "android_build": "S2RIS32.32-20-9-9-2-3",
    }
    for key, value in expected.items():
        if device.get(key) != value:
            errors.append(f"device.{key} must equal {value!r}")

    platform = device.get("soc_platform")
    if not isinstance(platform, dict):
        errors.append("device.soc_platform must be an object")
    else:
        if platform.get("value") != "Qualcomm SDM Magpie":
            errors.append("device.soc_platform.value must identify SDM Magpie")
        if platform.get("evidence_status") != "source_confirmed":
            errors.append("SDM Magpie platform must remain source_confirmed")
        if not isinstance(platform.get("source"), str) or "sdmmagpie.dtsi" not in platform["source"]:
            errors.append("SDM Magpie evidence must cite sdmmagpie.dtsi")

    revision = device.get("board_revision")
    if not isinstance(revision, dict) or revision.get("value") is not None:
        errors.append("board revision must remain unresolved until live handset evidence exists")
    elif revision.get("evidence_status") != "unresolved":
        errors.append("board revision evidence_status must remain unresolved")

    cpu = device.get("cpu")
    if not isinstance(cpu, dict) or cpu.get("logical_cpu_nodes") != 8:
        errors.append("CPU inventory must record eight source-defined CPU nodes")
    elif cpu.get("evidence_status") != "source_confirmed":
        errors.append("CPU node count must remain source_confirmed")

    memory = device.get("memory")
    if not isinstance(memory, dict) or memory.get("total_ram_bytes") is not None:
        errors.append("total RAM must remain unknown until live memory evidence exists")

    policy = data.get("project_policy")
    if not isinstance(policy, dict) or policy.get("bluetooth") != "intentionally_unsupported_and_disabled":
        errors.append("Bluetooth must remain intentionally unsupported and disabled")

    if data.get("support_status") != "research":
        errors.append("support_status must remain 'research' until support is demonstrated")
    if data.get("boot_confirmed") is not False:
        errors.append("boot_confirmed must remain false until reproducible boot evidence exists")
    if not isinstance(data.get("warning"), str) or not data["warning"].strip():
        errors.append("warning must explain that this is source-backed preliminary inventory only")
    if data.get("inventory_document") != "HARDWARE-INVENTORY.md":
        errors.append("inventory_document must reference HARDWARE-INVENTORY.md")
    return errors


def main() -> int:
    try:
        data = json.loads(PROFILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"HANOIP inventory check: FAIL: {exc}")
        return 1
    errors = validate(data)
    if errors:
        print("HANOIP inventory check: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("HANOIP inventory check: PASS")
    print("Source-backed platform facts are separated from unresolved live-device facts.")
    print("No phone was probed or modified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
