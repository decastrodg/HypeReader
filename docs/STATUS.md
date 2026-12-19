# Current build and verification status

| Target | Version | Executed checks |
| --- | --- | --- |
| Windows Packager | 1.5.2 | Native Windows build; 22 product and Tk GUI tests passed, including opacity, hit testing and normal navigation bindings in both appearances. Embedded source hashes match. |
| Mac Packager | 1.5.2 | 21 product and native Tk GUI tests passed; one Windows-only check skipped. Opaque card visually checked in the executable. Ad-hoc signed. |
| Android Mobile | 1.4.3 (10) | JVM tests passed; both guided-tour tests passed at 320 dp width with default and 1.3 font scale. Tests inject pointer taps and check entire control bounds above the card. |
| iOS Mobile | 1.2.2 (5) | 16 Swift tests, simulator build/launch and unsigned device archive passed. Seven viewer steps checked in the simulator; comparison control is visible above the card. Dark home tour visually checked. |

Quick tour is optional, appears on first use and can be replayed. Phone home and
viewer retain their separate first-use flags. The fix reserves space for the
instruction card and scrolls after layout. Desktop uses one opaque native card,
an in-window target outline and no competing native dimming windows.

Desktop builds are unsigned/ad-hoc signed; the Mac app is not notarized.
The iOS archive requires Apple signing before installation. Store submission and
physical-phone acceptance remain separate from compiler, unit and emulator checks.
The downloadable Android APK retains the certificate used by previous GitHub APKs.
This update was not tested on a physical Android handset or iPhone.

Scientific benchmarks retain their frozen recorded versions. This tour fix changes
neither package formats nor the spectral analysis implementations. Source
repositories and publisher files remain private; only current downloads are public.
