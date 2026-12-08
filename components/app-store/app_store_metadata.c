#include "app_store_metadata.h"

#include <ctype.h>
#include <string.h>

static int valid_bundle_id(const char *value)
{
    int segment_has_character = 0;
    int saw_dot = 0;

    if (value == 0 || value[0] == '\0') {
        return 0;
    }

    for (size_t i = 0; value[i] != '\0'; ++i) {
        unsigned char ch = (unsigned char)value[i];

        if (ch == '.') {
            if (!segment_has_character) {
                return 0;
            }
            segment_has_character = 0;
            saw_dot = 1;
            continue;
        }

        if (!(isalnum(ch) || ch == '-')) {
            return 0;
        }
        segment_has_character = 1;
    }

    return segment_has_character && saw_dot;
}

uint32_t lacika_app_store_validate_metadata(
    const struct lacika_app_store_metadata *metadata)
{
    uint32_t errors = LACIKA_APP_STORE_OK;

    if (metadata == 0) {
        return LACIKA_APP_STORE_ERR_NULL;
    }

    if (!valid_bundle_id(metadata->bundle_id) ||
        strlen(metadata->bundle_id) > LACIKA_APP_STORE_BUNDLE_ID_MAX) {
        errors |= LACIKA_APP_STORE_ERR_BUNDLE_ID;
    }

    if (metadata->version[0] == '\0' ||
        strlen(metadata->version) > LACIKA_APP_STORE_VERSION_MAX) {
        errors |= LACIKA_APP_STORE_ERR_VERSION;
    }

    if (metadata->display_name[0] == '\0' ||
        strlen(metadata->display_name) > LACIKA_APP_STORE_NAME_MAX) {
        errors |= LACIKA_APP_STORE_ERR_NAME;
    }

    if (metadata->architectures == 0u ||
        (metadata->architectures &
         ~(LACIKA_APP_STORE_ARCH_ARM64 | LACIKA_APP_STORE_ARCH_ARM64E)) != 0u) {
        errors |= LACIKA_APP_STORE_ERR_ARCH;
    }

    if (metadata->package_evidence != LACIKA_APP_STORE_SYNTHETIC_FIXTURE &&
        metadata->package_evidence != LACIKA_APP_STORE_PACKAGE_NOT_VERIFIED &&
        metadata->package_evidence != LACIKA_APP_STORE_PACKAGE_VERIFIED_EXTERNALLY) {
        errors |= LACIKA_APP_STORE_ERR_EVIDENCE;
    }

    return errors;
}
