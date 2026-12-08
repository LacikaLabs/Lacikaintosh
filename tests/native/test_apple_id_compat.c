#include "../../components/apple-id/apple_id_compat.h"

#include <assert.h>

int main(void)
{
    struct lacika_apple_id_capabilities capabilities = {0u};
    struct lacika_apple_id_report report;

    report = lacika_apple_id_assess(&capabilities);
    assert(report.assessment == LACIKA_APPLE_ID_REQUIREMENTS_MISSING);
    assert(report.missing != 0u);

    capabilities.available = LACIKA_APPLE_ID_ACCOUNT_SERVICE |
                             LACIKA_APPLE_ID_DEVICE_IDENTITY |
                             LACIKA_APPLE_ID_SECURE_KEY_STORAGE |
                             LACIKA_APPLE_ID_TLS_NETWORK |
                             LACIKA_APPLE_ID_TRUSTED_TIME;
    report = lacika_apple_id_assess(&capabilities);
    assert(report.missing == 0u);
    assert(report.assessment == LACIKA_APPLE_ID_INTEGRATION_NOT_IMPLEMENTED);

    report = lacika_apple_id_assess(0);
    assert(report.missing != 0u);
    return 0;
}
