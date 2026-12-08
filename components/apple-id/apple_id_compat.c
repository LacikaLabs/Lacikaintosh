#include "apple_id_compat.h"

#define LACIKA_APPLE_ID_REQUIRED                                                   \
    (LACIKA_APPLE_ID_ACCOUNT_SERVICE | LACIKA_APPLE_ID_DEVICE_IDENTITY |          \
     LACIKA_APPLE_ID_SECURE_KEY_STORAGE | LACIKA_APPLE_ID_TLS_NETWORK |           \
     LACIKA_APPLE_ID_TRUSTED_TIME)

struct lacika_apple_id_report
lacika_apple_id_assess(const struct lacika_apple_id_capabilities *capabilities)
{
    struct lacika_apple_id_report report;

    report.missing = LACIKA_APPLE_ID_REQUIRED;
    report.assessment = LACIKA_APPLE_ID_REQUIREMENTS_MISSING;

    if (capabilities == 0) {
        return report;
    }

    report.missing &= ~capabilities->available;
    if (report.missing == 0u) {
        /*
         * Even if every prerequisite is reported present, this project has
         * no legitimate Apple Account authentication implementation yet.
         */
        report.assessment = LACIKA_APPLE_ID_INTEGRATION_NOT_IMPLEMENTED;
    }

    return report;
}
