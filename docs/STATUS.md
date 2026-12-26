# Current build and verification status

| Target | Version | Verification |
| --- | --- | --- |
| Windows Packager | 1.7.1 | 72 native Windows tests and Windows x64 build passed; embedded source/font checks recorded. Manual end-user executable launch was not performed here. |
| Mac Packager | 1.7.1 | 71 native tests passed; one Windows-only test skipped. Bundled app smoke passed for field assets, custom navigation, font registration, themes, all tour steps and editors. Ad-hoc signature verified. |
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
The MHC binary contract, calibration, continuum algorithms and frozen benchmark resources
are unchanged. These builds have not been accepted on a physical phone. The iOS
archive needs Apple signing; Mac is ad-hoc signed, not notarized. Store review and
physical field GPS acceptance remain separate. Source/publisher files stay private.

Packager 1.7 adds custom crop/mask and optional field-project sidecars. Existing
MHC v1 readers retain cube/PNG compatibility. Planned vectors and extra map
layers require the subsequent Android/iOS reader update, clearly marked in the
Packager. Small real EMIT (285-band), AVIRIS-5 (424-band) and Sentinel-2 (12-band)
polygon exports passed; these are export checks, not new physical-phone trials.
