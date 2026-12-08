# Host-side tests

Run the offline checks from the repository root:

    make check

Run focused XNU patch workflow round-trip tests:

    make kernel-roundtrip

The kernel workflow tests create tiny temporary local Git repositories and
exercise patch import, duplicate/invalid patch rejection, overlay export,
tracked-change export and fresh reassembly. They do not download the full XNU
source tree.

Toolchain detection tests validate the report format and ensure that the
detector does not claim build readiness. Tests use Python's standard library.
They do not access the phone, compile a kernel, download firmware, or prove
hardware support.
