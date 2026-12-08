#ifndef LACIKA_APP_STORE_METADATA_H
#define LACIKA_APP_STORE_METADATA_H

#include <stddef.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

#define LACIKA_APP_STORE_BUNDLE_ID_MAX 127u
#define LACIKA_APP_STORE_VERSION_MAX 31u
#define LACIKA_APP_STORE_NAME_MAX 95u

enum lacika_app_store_arch {
    LACIKA_APP_STORE_ARCH_ARM64 = 1u << 0,
    LACIKA_APP_STORE_ARCH_ARM64E = 1u << 1
};

enum lacika_app_store_package_evidence {
    LACIKA_APP_STORE_SYNTHETIC_FIXTURE = 0,
    LACIKA_APP_STORE_PACKAGE_NOT_VERIFIED = 1,
    LACIKA_APP_STORE_PACKAGE_VERIFIED_EXTERNALLY = 2
};

enum lacika_app_store_error {
    LACIKA_APP_STORE_OK = 0,
    LACIKA_APP_STORE_ERR_NULL = 1u << 0,
    LACIKA_APP_STORE_ERR_BUNDLE_ID = 1u << 1,
    LACIKA_APP_STORE_ERR_VERSION = 1u << 2,
    LACIKA_APP_STORE_ERR_NAME = 1u << 3,
    LACIKA_APP_STORE_ERR_ARCH = 1u << 4,
    LACIKA_APP_STORE_ERR_EVIDENCE = 1u << 5
};

struct lacika_app_store_metadata {
    char bundle_id[LACIKA_APP_STORE_BUNDLE_ID_MAX + 1u];
    char version[LACIKA_APP_STORE_VERSION_MAX + 1u];
    char display_name[LACIKA_APP_STORE_NAME_MAX + 1u];
    uint32_t architectures;
    enum lacika_app_store_package_evidence package_evidence;
};

/* Validates descriptive metadata only; it never downloads, installs, or
 * verifies a package signature. */
uint32_t lacika_app_store_validate_metadata(
    const struct lacika_app_store_metadata *metadata);

#ifdef __cplusplus
}
#endif

#endif
