/*
 * Copyright (c) 2026 LacikaLabs.
 * Licensed under the Apple Public Source License 2.0.
 *
 * HANOIP reference-platform metadata only. Values are sourced from the
 * pinned public HANOIP device-tree analysis. This file performs no MMIO,
 * memory discovery, interrupt setup, or hardware initialization.
 */
#ifndef _ARM64_LACIKA_HANOIP_PLATFORM_H_
#define _ARM64_LACIKA_HANOIP_PLATFORM_H_

struct lacika_hanoip_platform_info {
	const char *name;
	const char *device_tree_compatible;
	unsigned int msm_id;
	unsigned long long gic_distributor_base;
	unsigned long long gic_redistributor_base;
	unsigned long long pdc_base;
	unsigned int architectural_timer_frequency_hz;
	unsigned int cpu_count;
	unsigned int performance_cluster_cpu_count;
	unsigned int efficiency_cluster_cpu_count;
};

/*
 * Reference values from the HANOIP Linux device tree, not yet validated
 * against the merged tree on the user's handset or by XNU hardware tests.
 */
extern const struct lacika_hanoip_platform_info lacika_hanoip_reference_platform;

int lacika_hanoip_platform_validate(
    const struct lacika_hanoip_platform_info *platform);

#endif /* _ARM64_LACIKA_HANOIP_PLATFORM_H_ */
