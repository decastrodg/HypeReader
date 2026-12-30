# Current build and verification status

| Target | GitHub version | Verification |
| --- | --- | --- |
| Windows Packager |1.7.3| Native Windows source/GUI tests and x64 executable build passed. Embedded modules, version, truststore, fonts and licenses checked. A manual end-user EXE installation was not performed here. |
| Mac Packager |1.7.3|137 source/GUI tests passed; one Windows-only skip. Installed frozen application resolved the real Apple short link through Allow internet in Light and Dark, requiring explicit confirmation. Ad-hoc signature verified. |
| Android APK |1.6.0(19)|77 JVM tests and 35 connected tests on an Android 15 emulator passed, including Library reference. All 2,456 USGS records were resampled to five sensors and matched an independent Python implementation (max difference 7.0e-7). Tested by the maintainer on a Samsung phone. Same standalone ID/certificate as 1.5.4. |
| iOS source/archive |1.3.4(13)|27 Swift package tests passed. Simulator UI tests passed for image tap/compare, Save point, Save A/B, note marks, maps and Go to notes; keyboard UI tests could not run because the simulator never showed the software keyboard. Touch feel not yet checked on a physical iPhone. Unsigned Release archive built. |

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

Android1.5.3(17) was submitted to the existing Closed testing - Alpha track; Google shows Changes in review with preliminary checks running. iOS1.3.3(12) was submitted to Apple and shows Waiting for Review, with automatic release after approval. Existing testers were preserved. Android1.5.4(18) was submitted to Closed testing - Alpha (Changes in review), replacing 1.5.3(17). iOS1.3.3(12) was approved; iOS1.3.4(13) was submitted and shows Waiting for Review, with automatic release after approval. The App Store now serves iOS1.3.4(13). Android1.6.0(19) is offered here as an APK; neither it nor iOS1.4.0(14) has been submitted to a store. These submission states do not mean the updates are already available in either store. GitHub APK and Play use
separate application identities. The unsigned iOS archive needs authorized Apple
signing; it is not an installable iPhone ZIP. Source repositories remain private,
including the synchronized iOS publisher handoff. The PDF and video are unchanged;
use the in-app Quick tour for current controls.

The final Google coordinate-path patch also resolves maps.app.goo.gl/RrrEAgfFooWE9JZp9
to37.347274,-122.051485. It was checked through all three production transports,
the installed Mac checkbox/confirmation workflow and six focused Android cases.
The earlier full20-case Android UI suite and full iOS sheet audits apply to the
unchanged interface; the final iOS patch also repeats the focused Go to checks.
