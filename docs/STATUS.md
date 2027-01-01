# Current build and verification status

| Target | GitHub version | Verification |
| --- | --- | --- |
| Windows Packager |1.8.0| Windows GitHub Actions source checks and x64 executable build passed; the EXE carries the amber icon (read back by Windows). Opened on Windows 11 ARM64 (x64 emulation) in a virtual machine: the HypeReader Packager 1.8.0 window appeared, and a Landsat 9 test crop packaged with the bundled runtime gave a cube and preview byte-identical to macOS (metadata identical apart from Windows line endings). Not yet run on an x64 PC by hand. 1.7.4: adds published band widths. |
| Mac Packager |1.8.0| 147 source tests passed (1 skipped: Windows-only), including the display tests. Frozen app imports passed; ad-hoc signature verified; amber icon. In an App Sandbox test, Landsat, EMIT, AVIRIS-NG, EnMAP and Sentinel-2 scenes packaged identically to the unsandboxed app; the Mac App Store build is in App Review. 1.7.4: adds published band widths. |
| Android APK |1.9.1(25)|Image above the spectrum; Download location reads like Go to with short-link resolution; Standard/Large crops for HLS, ASTER and Sentinel-2; crop notice and Packager link: 185 JVM tests (5 skipped) and 99 connected tests (16 skipped, 0 failed) on an Android 15 emulator; tested by the maintainer on a phone; installs over 1.9.0. 1.9.0(24): Download a scene crop (world map with NASA Blue Marble, saved points, Downloaded scenes, Earthdata token): 181 JVM tests (5 skipped) and 93 connected tests (16 skipped, 0 failed) on an Android 15 emulator, plus replay tests of recorded crops for all 8 sources; tested by the maintainer on a phone; installs over 1.8.1. 1.8.1(23): 104 JVM tests (4 skipped) and 67 connected tests (13 skipped, 0 failed) on an Android 15 emulator, including Spectrum follows my position with a simulated GPS location; installs over 1.8.0. Not yet tested on a physical phone. 1.8.0: 94 JVM tests and 45 connected tests on an Android 15 emulator passed, including the resampled/full library choice, interrupted-opening retry (failure card, background retry, activity recreation) and the chart-cursor tap zone; installs over 1.7.0. Not yet tested on a physical phone. 1.7.0: 90 JVM and 40 connected tests passed. 1.6.1: 82 JVM and 39 connected tests passed. 1.6.0: Library reference passed its tests. All 2,456 USGS records were resampled to five sensors and matched an independent Python implementation (max difference 7.0e-7). 1.6.0 was tested by the maintainer on a Samsung phone. Same standalone ID/certificate as 1.5.4. |
| iOS App Store |1.5.1(20)|Library reference, three-spectra comparison, Spectrum follows my position, Download a scene crop with Standard/Large crops, image above the spectrum: 34 Xcode tests (2 skipped, 0 failed) and 117 package tests passed; iPad build passed; same strings as Android 1.9.1. Submitted to the App Store with automatic release after approval. |
| iOS unsigned archive (older) |1.3.4(13)|27 Swift package tests passed. Simulator UI tests passed for image tap/compare, Save point, Save A/B, note marks, maps and Go to notes; keyboard UI tests could not run because the simulator never showed the software keyboard. Touch feel not yet checked on a physical iPhone. Unsigned Release archive built. |

The shared map-pin fixture contains48 inputs and ten injected redirect scenarios.
The supplied Apple short share resolves to Mission Peak through all three
production transports. Apple uses GET and stops at headers; Google uses HEAD.
Full supported coordinate pins work offline. Routes/camera centres/ambiguous
places are not silently converted into field targets. Online resolution is a
separate disclosed action; it sends neither GPS nor images, spectra or notes.

The Mac connection also uses native operating-system certificate verification,
preserving certificate and hostname checks. Tests run in native desktop and
simulator/emulator environments; they do not establish physical-phone GPS
accuracy, battery performance or a field-usability study.

The Cuprite cube/preview, calibration, geometry and fingerprint are unchanged.
Thirteen identical assets in both apps add a credited14-pixel buddingtonite
reference ROI and display maps. Existing user notebooks are not bundled or erased.

Android1.5.3(17) was submitted to the existing Closed testing - Alpha track; Google shows Changes in review with preliminary checks running. iOS1.3.3(12) was submitted to Apple and shows Waiting for Review, with automatic release after approval. Existing testers were preserved. Android1.5.4(18) was submitted to Closed testing - Alpha (Changes in review), replacing 1.5.3(17). iOS1.3.3(12) was approved; iOS1.3.4(13) was submitted and shows Waiting for Review, with automatic release after approval. The App Store now serves iOS1.3.4(13). Android1.6.0(19) is offered here as an APK; neither it nor iOS1.4.0(14) has been submitted to a store. These submission states do not mean the updates are already available in either store. iOS1.4.0(17) was later released on the App Store. Android1.9.1(25) was submitted to Closed testing - Alpha with an updated Data safety form, and iOS1.5.1(20) was submitted to the App Store; the App Store now serves iOS1.5.1(20). GitHub APK and Play use
separate application identities. The unsigned iOS archive needs authorized Apple
signing; it is not an installable iPhone ZIP. Source repositories remain private,
including the synchronized iOS publisher handoff. The PDF and video are unchanged;
use the in-app Quick tour for current controls.

The final Google coordinate-path patch also resolves maps.app.goo.gl/RrrEAgfFooWE9JZp9
to37.347274,-122.051485. It was checked through all three production transports,
the installed Mac checkbox/confirmation workflow and six focused Android cases.
The earlier full20-case Android UI suite and full iOS sheet audits apply to the
unchanged interface; the final iOS patch also repeats the focused Go to checks.
