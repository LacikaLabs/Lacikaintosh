/*
 * Copyright (c) 2026 LacikaLabs. All rights reserved.
 *
 * Lacikaintosh-owned addition for the Apple XNU source integration.
 * Distributed as a modification under the Apple Public Source License 2.0.
 */

#include <arm64/lacika_platform.h>

static int
lacika_platform_name_character_valid(char character)
{
	return (character >= 'a' && character <= 'z') ||
	       (character >= '0' && character <= '9') ||
	       character == '-' || character == '_';
}

int
lacika_platform_validate_descriptor(
    const struct lacika_platform_descriptor *descriptor)
{
	unsigned int index;

	if (descriptor == 0 || descriptor->name == 0) {
		return LACIKA_PLATFORM_INVALID_ARGUMENT;
	}
	if (descriptor->version != LACIKA_PLATFORM_DESCRIPTOR_VERSION) {
		return LACIKA_PLATFORM_UNSUPPORTED_VERSION;
	}
	if ((descriptor->flags & ~LACIKA_PLATFORM_SUPPORTED_FLAGS) != 0U) {
		return LACIKA_PLATFORM_UNSUPPORTED_FLAGS;
	}

	for (index = 0; index < LACIKA_PLATFORM_NAME_MAX; index++) {
		char character = descriptor->name[index];

		if (character == '\0') {
			return index == 0U ? LACIKA_PLATFORM_INVALID_NAME :
			       LACIKA_PLATFORM_OK;
		}
		if (!lacika_platform_name_character_valid(character)) {
			return LACIKA_PLATFORM_INVALID_NAME;
		}
	}

	return LACIKA_PLATFORM_NAME_TOO_LONG;
}
