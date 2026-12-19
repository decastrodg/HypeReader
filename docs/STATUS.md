# Current build and verification status

| Target | Version | Executed checks |
| --- | --- | --- |
| Windows Packager | 1.5.1 | Cross-built with the previously validated Windows runtime; embedded source hashes checked. New tutorial not visually checked on Windows. |
| Mac Packager | 1.5.1 | 18 product and native Tk GUI tests passed; one Windows-only check skipped. |
| Android Mobile | 1.4.2 | 42 JVM tests passed, one optional audit skipped; 2 guided-tour and 9 viewer/opening emulator tests passed. |
| iOS Mobile | 1.2.1 (4) | 16 Swift tests, simulator build/launch, unsigned device archive and standalone publisher build/tests passed; guided steps checked in the simulator. |

The optional Quick tour highlights the actual controls. Home and viewer have
separate first-use introductions; Skip/Done dismiss the guide and Quick tour replays it.
The Android update also lets a validated package open before its optional home
thumbnail finishes. The existing Light/Dark controls, spectra comparison and
package compatibility are retained.

Desktop builds are unsigned/ad-hoc signed; the Mac app is not notarized.
The iOS archive requires Apple signing before installation. Store submission and
physical-phone acceptance remain separate from compiler, unit and emulator checks.
The downloadable Android APK retains the previous GitHub APK signing certificate.
Simulated locations are not physical GPS accuracy validation.

Scientific benchmarks in the paper and supplement retain their recorded frozen
versions. These software checks do not replace them with new performance claims.
Only current downloads are public; the application source repositories remain private.
