#include <assert.h>
#include <stddef.h>

#include "../../kernel/overlay/osfmk/arm64/lacika_platform.h"

int
main(void)
{
	const struct lacika_platform_descriptor valid = {
		LACIKA_PLATFORM_DESCRIPTOR_VERSION, "generic-arm64", 0U
	};
	const struct lacika_platform_descriptor empty_name = {
		LACIKA_PLATFORM_DESCRIPTOR_VERSION, "", 0U
	};
	const struct lacika_platform_descriptor invalid_name = {
		LACIKA_PLATFORM_DESCRIPTOR_VERSION, "HANOIP", 0U
	};
	const struct lacika_platform_descriptor long_name = {
		LACIKA_PLATFORM_DESCRIPTOR_VERSION,
		"abcdefghijklmnopqrstuvwxyz1234567", 0U
	};
	const struct lacika_platform_descriptor unknown_flags = {
		LACIKA_PLATFORM_DESCRIPTOR_VERSION, "generic-arm64", 1U
	};
	const struct lacika_platform_descriptor wrong_version = {
		99U, "generic-arm64", 0U
	};

	assert(lacika_platform_validate_descriptor(&valid) == LACIKA_PLATFORM_OK);
	assert(lacika_platform_validate_descriptor(0) == LACIKA_PLATFORM_INVALID_ARGUMENT);
	assert(lacika_platform_validate_descriptor(&empty_name) == LACIKA_PLATFORM_INVALID_NAME);
	assert(lacika_platform_validate_descriptor(&invalid_name) == LACIKA_PLATFORM_INVALID_NAME);
	assert(lacika_platform_validate_descriptor(&long_name) == LACIKA_PLATFORM_NAME_TOO_LONG);
	assert(lacika_platform_validate_descriptor(&unknown_flags) == LACIKA_PLATFORM_UNSUPPORTED_FLAGS);
	assert(lacika_platform_validate_descriptor(&wrong_version) == LACIKA_PLATFORM_UNSUPPORTED_VERSION);

	return 0;
}
