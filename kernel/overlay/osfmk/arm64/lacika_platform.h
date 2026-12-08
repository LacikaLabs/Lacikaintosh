/*
 * Portions Copyright (c) 2026 LacikaLabs. All Rights Reserved.
 *
 * This file contains Original Code and/or Modifications of Original Code
 * as defined in and that are subject to the Apple Public Source License
 * Version 2.0 (the 'License'). You may not use this file except in
 * compliance with the License. Please obtain a copy of the License at
 * http://www.opensource.apple.com/apsl/ and read it before using this
 * file.
 *
 * The Original Code and all software distributed under the License are
 * distributed on an 'AS IS' basis, WITHOUT WARRANTY OF ANY KIND, EITHER
 * EXPRESS OR IMPLIED, AND APPLE HEREBY DISCLAIMS ALL SUCH WARRANTIES,
 * INCLUDING WITHOUT LIMITATION, ANY WARRANTIES OF MERCHANTABILITY,
 * FITNESS FOR A PARTICULAR PURPOSE, QUIET ENJOYMENT OR NON-INFRINGEMENT.
 * Please see the License for the specific language governing rights and
 * limitations under the License.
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
