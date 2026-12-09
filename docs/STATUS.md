# Current build and verification status

| Target | Version | Executed checks |
| --- | --- | --- |
| Windows Packager | 1.5.0 | Native Windows GitHub Actions tests, bundled runtime imports and executable build passed. |
| Mac Packager | 1.5.0 | Source/product tests, real Tk window preview/export/theme checks and bundled EMIT launch passed. |
| Android Mobile | 1.4.0 | 42 JVM tests passed (one optional external-data audit skipped); 7 emulator regression/comparison tests passed, plus real EMIT screenshot workflows. |
| iOS Mobile | 1.2.0 (3) | 16 Swift tests, simulator build/launch, unsigned iPhone build, standalone publisher script and real EMIT shared-model workflow passed. |

The apps include the approved Light/Dark interface, icon and same-package A/B
spectrum comparison. Existing package, field-note and continuum definitions are retained.
The APK certificate matches the previous 1.3.0 public download.

Desktop binaries are unsigned/ad-hoc signed and the Mac bundle is not notarized.
The iOS archive needs Apple signing. No App Store or TestFlight submission is
performed by these downloads. Physical-iPhone GPS/Files acceptance, a physical
Android update and visual Windows launch remain separate from the executed
compiler, unit and emulator checks. Simulated locations are not GPS accuracy validation.

Scientific benchmarks in the paper and supplement refer to their recorded frozen
versions; this release does not replace those results with new performance claims.
Only current downloads are public; the application source repositories remain private.
