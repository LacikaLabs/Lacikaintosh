#!/usr/bin/env python3
"""Offline validation of Lacikaintosh's pinned XNU metadata and patch series."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = ROOT / "kernel" / "UPSTREAM"
SERIES = ROOT / "kernel" / "patches" / "series"


def fail(message: str) -> None:
    print(f"kernel metadata: FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def assignments() -> dict[str, str]:
    values: dict[str, str] = {}
    for raw in UPSTREAM.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            fail(f"invalid UPSTREAM line: {raw}")
        key, value = line.split("=", 1)
        if key in values:
            fail(f"duplicate UPSTREAM key: {key}")
        values[key] = value
    return values


def main() -> None:
    if not UPSTREAM.is_file():
        fail("kernel/UPSTREAM is missing")
    if not SERIES.is_file():
        fail("kernel/patches/series is missing")

    values = assignments()
    required = {"UPSTREAM_URL", "UPSTREAM_TAG", "UPSTREAM_COMMIT"}
    if set(values) != required:
        fail(f"UPSTREAM keys must be exactly: {', '.join(sorted(required))}")
    if values["UPSTREAM_URL"] != "https://github.com/apple-oss-distributions/xnu.git":
        fail("unexpected upstream URL")
    if not re.fullmatch(r"xnu-[A-Za-z0-9._-]+", values["UPSTREAM_TAG"]):
        fail("invalid XNU tag")
    if not re.fullmatch(r"[0-9a-f]{40}", values["UPSTREAM_COMMIT"]):
        fail("commit must be a full lowercase 40-character SHA")

    seen: set[str] = set()
    patches_dir = ROOT / "kernel" / "patches"
    for raw in SERIES.read_text(encoding="utf-8").splitlines():
        entry = raw.split("#", 1)[0].strip()
        if not entry:
            continue
        candidate = Path(entry)
        if candidate.is_absolute() or ".." in candidate.parts or candidate.suffix != ".patch":
            fail(f"unsafe or non-patch series entry: {entry}")
        if entry in seen:
            fail(f"duplicate patch in series: {entry}")
        seen.add(entry)
        if not (patches_dir / candidate).is_file():
            fail(f"listed patch does not exist: {entry}")

    print(
        "kernel metadata: PASS "
        f"({values['UPSTREAM_TAG']} @ {values['UPSTREAM_COMMIT']}; "
        f"{len(seen)} patch(es) in series)"
    )


if __name__ == "__main__":
    main()
