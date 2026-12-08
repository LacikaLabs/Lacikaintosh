/*
 * Copyright (c) 2026 LacikaLabs. All rights reserved.
 *
 * Lacikaintosh-owned addition for the Apple XNU source integration.
 * Distributed as a modification under the Apple Public Source License 2.0.
 */

#ifndef _ARM64_LACIKA_PLATFORM_H_
#define _ARM64_LACIKA_PLATFORM_H_

#define LACIKA_PLATFORM_DESCRIPTOR_VERSION 1U
#define LACIKA_PLATFORM_NAME_MAX 32U
#define LACIKA_PLATFORM_SUPPORTED_FLAGS 0U

enum lacika_platform_status {
	LACIKA_PLATFORM_OK = 0,
	LACIKA_PLATFORM_INVALID_ARGUMENT = 1,
	LACIKA_PLATFORM_UNSUPPORTED_VERSION = 2,
	LACIKA_PLATFORM_INVALID_NAME = 3,
	LACIKA_PLATFORM_NAME_TOO_LONG = 4,
	LACIKA_PLATFORM_UNSUPPORTED_FLAGS = 5
};

struct lacika_platform_descriptor {
	unsigned int version;
	const char *name;
	unsigned int flags;
};

/*
 * Validate metadata supplied by a future platform package.
 * This routine performs no hardware access and accepts no unknown flags.
 */
int lacika_platform_validate_descriptor(
    const struct lacika_platform_descriptor *descriptor);

#endif /* _ARM64_LACIKA_PLATFORM_H_ */
