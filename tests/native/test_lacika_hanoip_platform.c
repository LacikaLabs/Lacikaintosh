#include <assert.h>

#include "../../kernel/overlay/osfmk/arm64/lacika_hanoip_platform.h"

int
main(void)
{
	struct lacika_hanoip_platform_info invalid =
	    lacika_hanoip_reference_platform;

	assert(lacika_hanoip_platform_validate(
	    &lacika_hanoip_reference_platform) == 1);
	assert(lacika_hanoip_platform_validate(0) == 0);

	invalid.msm_id = 0U;
	assert(lacika_hanoip_platform_validate(&invalid) == 0);

	invalid = lacika_hanoip_reference_platform;
	invalid.gic_distributor_base = 0ULL;
	assert(lacika_hanoip_platform_validate(&invalid) == 0);

	return 0;
}
