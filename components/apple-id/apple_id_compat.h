#ifndef LACIKA_APPLE_ID_COMPAT_H
#define LACIKA_APPLE_ID_COMPAT_H

#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

/*
 * Requirements inventory only. This module does not perform Apple Account
 * authentication, create tokens, or communicate with Apple services.
 */
enum lacika_apple_id_requirement {
    LACIKA_APPLE_ID_ACCOUNT_SERVICE = 1u << 0,
    LACIKA_APPLE_ID_DEVICE_IDENTITY = 1u << 1,
    LACIKA_APPLE_ID_SECURE_KEY_STORAGE = 1u << 2,
    LACIKA_APPLE_ID_TLS_NETWORK = 1u << 3,
    LACIKA_APPLE_ID_TRUSTED_TIME = 1u << 4
};

enum lacika_apple_id_assessment {
    LACIKA_APPLE_ID_REQUIREMENTS_MISSING = 0,
    LACIKA_APPLE_ID_INTEGRATION_NOT_IMPLEMENTED = 1
};

struct lacika_apple_id_capabilities {
    uint32_t available;
};

struct lacika_apple_id_report {
    uint32_t missing;
    enum lacika_apple_id_assessment assessment;
};

struct lacika_apple_id_report
lacika_apple_id_assess(const struct lacika_apple_id_capabilities *capabilities);

#ifdef __cplusplus
}
#endif

#endif
