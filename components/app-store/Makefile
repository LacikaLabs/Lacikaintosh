CC ?= cc
CFLAGS ?= -std=c11 -Wall -Wextra -Werror -pedantic -O2

.PHONY: check
check:
	@set -eu; bin=$$(mktemp); trap 'rm -f "$$bin"' EXIT; \
	$(CC) $(CFLAGS) app_store_metadata.c ../../tests/native/test_app_store_metadata.c -o "$$bin"; \
	"$$bin"
