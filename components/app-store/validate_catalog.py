#!/usr/bin/env python3
"""Validate synthetic App Store catalog metadata; no downloads or installation."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

_BUNDLE_ID = re.compile(r"^[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+$")


def validate(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["root must be an object"]
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if data.get("component") != "app-store":
        errors.append("component must be 'app-store'")
    if data.get("catalog_status") != "research":
        errors.append("catalog_status must remain 'research'")
    if data.get("source") != "synthetic-fixture":
        errors.append("source must identify synthetic-fixture data")
    items = data.get("items")
    if not isinstance(items, list):
        return errors + ["items must be an array"]

    seen: set[str] = set()
    for index, item in enumerate(items):
        prefix = f"items[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{prefix} must be an object")
            continue
        for key in ("id", "name", "version", "bundle_id", "minimum_platform", "minimum_version"):
            if not isinstance(item.get(key), str) or not item[key].strip():
                errors.append(f"{prefix}.{key} must be a non-empty string")
        bundle_id = item.get("bundle_id")
        if isinstance(bundle_id, str) and bundle_id and not _BUNDLE_ID.fullmatch(bundle_id):
            errors.append(f"{prefix}.bundle_id must use reverse-DNS-style notation")
        item_id = item.get("id")
        if isinstance(item_id, str):
            if item_id in seen:
                errors.append(f"duplicate item id: {item_id}")
            seen.add(item_id)
        if item.get("availability") != "fixture_only":
            errors.append(f"{prefix}.availability must remain 'fixture_only'")
    return errors


def main() -> int:
    path = Path(__file__).with_name("catalog.json")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"App Store catalog metadata: FAIL: {exc}")
        return 1
    errors = validate(data)
    if errors:
        print("App Store catalog metadata: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("App Store catalog metadata: PASS")
    print("Synthetic catalog metadata is valid; no Apple service was contacted.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
