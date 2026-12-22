# Current build and verification status

| Target | Version | Verification |
| --- | --- | --- |
| Windows Packager | 1.6.0 | Native Windows build and cross-platform CI passed; Windows Tk GUI tests passed. Executable payload/source checks recorded. Manual end-user executable launch not performed here. |
| Mac Packager | 1.6.0 | 37 tests passed; one Windows-only test skipped. Bundled app smoke test passed (export, PNG, Light/Dark, Quick tour); signature verified. |
| Android | 1.4.6 (13) | 52 JVM tests (one optional audit skipped), no failures; eight API 35 instrumentation tests passed on a 320 dp wide emulator. Lint: zero errors. |
| iOS | 1.2.5 (8) | 22 Swift tests passed; simulator build and unsigned device archive; publisher verification passes unit, simulator and device checks. |

Progress uses actual bytes, tile groups, channels or rows for the named phase.
Unknown totals and opaque decoders remain indeterminate. Regressions cover copy
failure/truncation, cancellation, repeated opens and error recovery. Desktop
checks confirm the same MHC and PNG bytes with progress enabled.

The Windows theme no longer requires the lazily loaded palette.tcl helper;
explicit widget and ttk colors retain the approved Light/Dark appearance.

The included Cuprite sample now preserves its real EPSG:32611 affine and rotation.
Native mapping agrees with independent rasterio/PROJ coordinates. Simulated
inside/outside GPS states passed; this is not a field accuracy measurement.
Package format, calibration, continuum algorithms and frozen benchmark resources
are unchanged. These builds have not been accepted on a physical phone. The iOS
archive needs Apple signing; Mac is ad-hoc signed, not notarized. Store review and
physical field GPS acceptance remain separate. Source/publisher files stay private.
