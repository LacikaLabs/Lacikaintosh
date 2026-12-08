#include "app_store_metadata.h"

#include <ctype.h>
#include <string.h>

static size_t bounded_length(const char *value, size_t capacity)
{
    size_t length = 0u;

    while (length < capacity && value[length] != '\0') {
        ++length;
    }
    return length;
}

static int valid_bundle_id(const char *value, size_t capacity)
{
    size_t length = bounded_length(value, capacity);
    int segment_has_character = 0;
    int saw_dot = 0;

    if (length == 0u || length == capacity) {
        return 0;
    }

    for (size_t i = 0u; i < length; ++i) {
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

    if (!valid_bundle_id(metadata->bundle_id,
                         sizeof(metadata->bundle_id))) {
        errors |= LACIKA_APP_STORE_ERR_BUNDLE_ID;
    }

    if (bounded_length(metadata->version, sizeof(metadata->version)) == 0u ||
        bounded_length(metadata->version, sizeof(metadata->version)) ==
            sizeof(metadata->version)) {
        errors |= LACIKA_APP_STORE_ERR_VERSION;
    }

    if (bounded_length(metadata->display_name, sizeof(metadata->display_name)) == 0u ||
        bounded_length(metadata->display_name, sizeof(metadata->display_name)) ==
            sizeof(metadata->display_name)) {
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
