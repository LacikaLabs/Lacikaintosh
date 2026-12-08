#!/usr/bin/env bash
# Run deterministic local-fixture tests for patch import/export round trips.
set -euo pipefail
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(cd -- "$SCRIPT_DIR/.." && pwd)"
PYTHON="${PYTHON:-python3}"
command -v "$PYTHON" >/dev/null 2>&1 || {
  echo "lacikaintosh-roundtrip: required tool not found: $PYTHON" >&2
  exit 1
}
"$PYTHON" -m unittest discover -s "$REPO_DIR/tests" -p 'test_kernel_workflows.py' -v
