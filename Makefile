# Lacikaintosh: host-side validation and explicit source-integrity checks.
# No firmware download, flashing, or device writes are performed.

.DEFAULT_GOAL := help
PYTHON ?= python3
BASH ?= bash
CC ?= cc

.PHONY: help check check-configs check-hanoip check-kernel-metadata check-shell check-toolchain kernel-verify kernel-roundtrip toolchain-report check-native test status

help:
	@echo "Lacikaintosh development targets"
	@echo "  make check                 Run offline host-side checks"
	@echo "  make test                  Run Python unit tests"
	@echo "  make check-configs         Validate iOS 26/27 research templates"
	@echo "  make check-hanoip          Validate the HANOIP inventory metadata"
	@echo "  make check-kernel-metadata Validate the pinned XNU metadata and patch series"
	@echo "  make check-shell           Syntax-check kernel workflow scripts"
	@echo "  make check-toolchain       Emit machine-readable host capability inventory"
	@echo "  make kernel-verify         Fetch pinned XNU and verify source assembly"
	@echo "  make kernel-roundtrip      Test patch import/export with local Git fixtures"
	@echo "  make toolchain-report      Inventory compiler, linker, SDK and ARM64 capabilities"
	@echo "  make check-native          Compile and run native C component tests"
	@echo "  make status                Print the current research status"

check: check-configs check-hanoip check-kernel-metadata check-shell check-toolchain check-native test

check-configs:
	$(PYTHON) scripts/check-configs.py

check-hanoip:
	$(PYTHON) tools/validate_hanoip.py
	$(PYTHON) tools/validate_hanoip_platform.py

check-kernel-metadata:
	$(PYTHON) scripts/check-kernel-metadata.py

check-shell:
	$(BASH) -n kernel/lib.sh kernel/assemble.sh kernel/verify.sh kernel/export.sh kernel/import-patch.sh kernel/roundtrip.sh

# Network operation; intentionally separate from the default offline checks.
kernel-verify:
	bash kernel/verify.sh

# Uses isolated temporary Git repositories; does not download upstream XNU.
kernel-roundtrip:
	bash kernel/roundtrip.sh

toolchain-report:
	$(PYTHON) tools/detect-toolchain.py

check-native:
	$(MAKE) -C components/apple-id check
	$(MAKE) -C components/app-store check
	@set -eu; bin=$$(mktemp); trap 'rm -f "$$bin"' EXIT; \
	$(CC) -std=c11 -Wall -Wextra -Werror -pedantic -O2 \
	  -Ikernel/overlay/osfmk kernel/overlay/osfmk/arm64/lacika_platform.c \
	  tests/native/test_lacika_platform.c -o "$$bin"; \
	"$$bin"
	@set -eu; bin=$$(mktemp); trap 'rm -f "$$bin"' EXIT; \
	$(CC) -std=c11 -Wall -Wextra -Werror -pedantic -O2 \
	  -Ikernel/overlay/osfmk kernel/overlay/osfmk/arm64/lacika_hanoip_platform.c \
	  tests/native/test_lacika_hanoip_platform.c -o "$$bin"; \
	"$$bin"

test:
	$(PYTHON) -m unittest discover -s tests -v

status:
	@echo "Lacikaintosh: RESEARCH"
	@echo "Target: Motorola Moto G60 (HANOIP)"
	@echo "iOS boot: NOT CONFIRMED"
	@echo "Kernel source assembly is not a kernel build."
	@echo "No device or firmware changes are performed by these targets."
