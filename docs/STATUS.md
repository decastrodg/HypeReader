# Current build and verification status

| Target | Version | Verification |
| --- | --- | --- |
| Windows Packager | 1.7.1 | 72 native Windows tests and Windows x64 build passed; embedded source/font checks recorded. Manual end-user executable launch was not performed here. |
| Mac Packager | 1.7.1 | 71 native tests passed; one Windows-only test skipped. Bundled app smoke passed for field assets, custom navigation, font registration, themes, all tour steps and editors. Ad-hoc signature verified. |
| Android | 1.5.0 (14) | 57 JVM cases: 56 passed, one optional audit skipped. Ten focused API 35 interaction cases passed at 360 × 640 dp and font scale 1.3; home/sample checks passed separately. Standalone update from 1.4.6 preserved a test file. |
| iOS | 1.3.0 (9) | 21 Swift core tests; five native simulator interaction cases on iPhone Pro Max; four on the smaller iPhone, including accessibility text; band selection also passed on iPad. Signed IPA exported and uploaded to Apple. |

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
are unchanged. The new mobile interface was checked in emulators/simulators, without a new
physical-phone benchmark. The optional iOS archive needs Apple signing; Mac is
ad-hoc signed, not notarized. Store approval and physical field GPS acceptance
remain separate. Source/publisher files stay private.

Packager 1.7 adds custom crop/mask and optional field-project sidecars. Existing
MHC v1 readers retain cube/PNG compatibility. Planned vectors and extra map
layers are supported by Android 1.5.0 and iOS 1.3.0 through Layers. Small real EMIT (285-band), AVIRIS-5 (424-band) and Sentinel-2 (12-band)
polygon exports passed; these are export checks, not new physical-phone trials.
