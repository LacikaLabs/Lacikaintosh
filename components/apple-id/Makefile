CC ?= cc
CFLAGS ?= -std=c11 -Wall -Wextra -Werror -pedantic -O2

.PHONY: check
check:
	@set -eu; bin=$$(mktemp); trap 'rm -f "$$bin"' EXIT; \
	$(CC) $(CFLAGS) apple_id_compat.c ../../tests/native/test_apple_id_compat.c -o "$$bin"; \
	"$$bin"
