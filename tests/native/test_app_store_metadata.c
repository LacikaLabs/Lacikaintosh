#include "../../components/app-store/app_store_metadata.h"

#include <assert.h>
#include <string.h>

int main(void)
{
    struct lacika_app_store_metadata metadata;

    memset(&metadata, 0, sizeof(metadata));
    strcpy(metadata.bundle_id, "org.lacika.demo");
    strcpy(metadata.version, "1.0.0");
    strcpy(metadata.display_name, "Lacika Demo");
    metadata.architectures = LACIKA_APP_STORE_ARCH_ARM64;
    metadata.package_evidence = LACIKA_APP_STORE_SYNTHETIC_FIXTURE;

    assert(lacika_app_store_validate_metadata(&metadata) == LACIKA_APP_STORE_OK);

    strcpy(metadata.bundle_id, "not-valid");
    assert((lacika_app_store_validate_metadata(&metadata) &
            LACIKA_APP_STORE_ERR_BUNDLE_ID) != 0u);

    strcpy(metadata.bundle_id, "org.lacika.demo");
    metadata.architectures = 0u;
    assert((lacika_app_store_validate_metadata(&metadata) &
            LACIKA_APP_STORE_ERR_ARCH) != 0u);

    assert(lacika_app_store_validate_metadata(0) == LACIKA_APP_STORE_ERR_NULL);
    return 0;
}
