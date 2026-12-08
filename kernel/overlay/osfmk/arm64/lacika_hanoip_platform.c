/*
 * Copyright (c) 2026 LacikaLabs.
 * Licensed under the Apple Public Source License 2.0.
 *
 * Reference metadata only; this is not an XNU machine-startup implementation.
 */
#include <arm64/lacika_hanoip_platform.h>

const struct lacika_hanoip_platform_info lacika_hanoip_reference_platform = {
	"hanoip-sdmmagpie",
	"qcom,sdmmagpie",
	365U,
	0x17A00000ULL,
	0x17A60000ULL,
	0x0B220000ULL,
	19200000U,
	8U,
	6U,
	2U
};

int
lacika_hanoip_platform_validate(
    const struct lacika_hanoip_platform_info *platform)
{
	if (platform == 0 || platform->name == 0 ||
	    platform->device_tree_compatible == 0) {
		return 0;
	}
	if (platform->msm_id != 365U ||
	    platform->cpu_count != 8U ||
	    platform->performance_cluster_cpu_count != 6U ||
	    platform->efficiency_cluster_cpu_count != 2U) {
		return 0;
	}
	if (platform->gic_distributor_base != 0x17A00000ULL ||
	    platform->gic_redistributor_base != 0x17A60000ULL ||
	    platform->pdc_base != 0x0B220000ULL ||
	    platform->architectural_timer_frequency_hz != 19200000U) {
		return 0;
	}
	return 1;
}
