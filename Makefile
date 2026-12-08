# Lacikaintosh: safe host-side repository checks only.
# No kernel compilation, firmware download, flashing, or device writes.

.DEFAULT_GOAL := help
PYTHON ?= python3

.PHONY: help check check-configs status

help:
	@echo "Lacikaintosh development targets"
	@echo "  make check          Run all currently available host-side checks"
	@echo "  make check-configs  Validate iOS 26/27 research templates"
	@echo "  make status         Print the current research status"

check: check-configs

check-configs:
	$(PYTHON) scripts/check-configs.py

status:
	@echo "Lacikaintosh: RESEARCH"
	@echo "Target: Motorola Moto G60 (HANOIP)"
	@echo "iOS boot: NOT CONFIRMED"
	@echo "No device or firmware changes are performed by this target."
