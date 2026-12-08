# Lacikaintosh: safe host-side validation only.
# No kernel compilation, firmware download, flashing, or device writes.

.DEFAULT_GOAL := help
PYTHON ?= python3

.PHONY: help check check-configs check-hanoip check-native test status

help:
	@echo "Lacikaintosh development targets"
	@echo "  make check          Run all available host-side checks"
	@echo "  make test           Run Python unit tests"
	@echo "  make check-configs  Validate iOS 26/27 research templates"
	@echo "  make check-hanoip   Validate the HANOIP inventory metadata"
	@echo "  make check-native   Compile and run native C component tests"
	@echo "  make status         Print the current research status"

check: check-configs check-hanoip check-native test

check-configs:
	$(PYTHON) scripts/check-configs.py

check-hanoip:
	$(PYTHON) tools/validate_hanoip.py

check-native:
	$(MAKE) -C components/apple-id check
	$(MAKE) -C components/app-store check

test:
	$(PYTHON) -m unittest discover -s tests -v

status:
	@echo "Lacikaintosh: RESEARCH"
	@echo "Target: Motorola Moto G60 (HANOIP)"
	@echo "iOS boot: NOT CONFIRMED"
	@echo "Checks are host-side metadata tests only."
	@echo "No device or firmware changes are performed by these targets."
