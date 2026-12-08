#!/usr/bin/env python3
"""Validate the public, non-secret Apple ID compatibility research inventory."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

ALLOWED_STATUS = {"unknown", "not_implemented", "research", "implemented", "tested"}
REQUIRED_IDS = {"account-authentication", "device-trust", "secure-key-storage"}


def validate(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["root must be an object"]
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if data.get("component") != "apple-id":
        errors.append("component must be 'apple-id'")
    if data.get("overall_status") != "research":
        errors.append("overall_status must remain 'research' until verified")

    entries = data.get("capabilities")
    if not isinstance(entries, list):
        return errors + ["capabilities must be an array"]

    seen: set[str] = set()
    for index, entry in enumerate(entries):
        prefix = f"capabilities[{index}]"
        if not isinstance(entry, dict):
            errors.append(f"{prefix} must be an object")
            continue
        capability_id = entry.get("id")
        if not isinstance(capability_id, str) or not capability_id:
            errors.append(f"{prefix}.id must be a non-empty string")
        elif capability_id in seen:
            errors.append(f"duplicate capability id: {capability_id}")
        else:
            seen.add(capability_id)
        if entry.get("status") not in ALLOWED_STATUS:
            errors.append(f"{prefix}.status is not recognized")
        if not isinstance(entry.get("evidence"), list):
            errors.append(f"{prefix}.evidence must be an array")
        if not isinstance(entry.get("security_boundary"), str) or not entry["security_boundary"].strip():
            errors.append(f"{prefix}.security_boundary must be documented")

    missing = REQUIRED_IDS - seen
    if missing:
        errors.append("missing required capability ids: " + ", ".join(sorted(missing)))
    return errors


def main() -> int:
    path = Path(__file__).with_name("capabilities.json")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Apple ID capability inventory: FAIL: {exc}")
        return 1
    errors = validate(data)
    if errors:
        print("Apple ID capability inventory: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Apple ID capability inventory: PASS")
    print("Research metadata is valid; no account authentication was attempted.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
