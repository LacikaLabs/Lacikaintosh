# Lacikaintosh: host-side validation and explicit source-integrity checks.
# No firmware download, flashing, or device writes are performed.

.DEFAULT_GOAL := help
PYTHON ?= python3
BASH ?= bash

.PHONY: help check check-configs check-hanoip check-kernel-metadata check-shell kernel-verify check-native test status

help:
	@echo "Lacikaintosh development targets"
	@echo "  make check                 Run offline host-side checks"
	@echo "  make test                  Run Python unit tests"
	@echo "  make check-configs         Validate iOS 26/27 research templates"
	@echo "  make check-hanoip          Validate the HANOIP inventory metadata"
	@echo "  make check-kernel-metadata Validate the pinned XNU metadata and patch series"
	@echo "  make check-shell           Syntax-check kernel workflow scripts"
	@echo "  make kernel-verify         Fetch pinned XNU and verify source assembly"
	@echo "  make check-native          Compile and run native C component tests"
	@echo "  make status                Print the current research status"

check: check-configs check-hanoip check-kernel-metadata check-shell check-native test

check-configs:
	$(PYTHON) scripts/check-configs.py

check-hanoip:
	$(PYTHON) tools/validate_hanoip.py

check-kernel-metadata:
	$(PYTHON) scripts/check-kernel-metadata.py

check-shell:
	$(BASH) -n kernel/lib.sh kernel/assemble.sh kernel/verify.sh kernel/export.sh kernel/import-patch.sh

# Network operation; intentionally separate from the default offline checks.
kernel-verify:
	bash kernel/verify.sh

check-native:
	$(MAKE) -C components/apple-id check
	$(MAKE) -C components/app-store check

test:
	$(PYTHON) -m unittest discover -s tests -v

status:
	@echo "Lacikaintosh: RESEARCH"
	@echo "Target: Motorola Moto G60 (HANOIP)"
	@echo "iOS boot: NOT CONFIRMED"
	@echo "Kernel source assembly is not a kernel build."
	@echo "No device or firmware changes are performed by these targets."
