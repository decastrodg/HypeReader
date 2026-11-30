# Current development status

| Target | Built | Current acceptance limits |
| --- | --- | --- |
| Windows Packager 1.4.0 | Existing build retained | Unsigned; native Windows launch/export pending |
| Mac Packager 1.4.0 | Existing build retained | Bundled export checked; ad-hoc signed, not notarized |
| Android Mobile 1.3.0 | Yes | JVM tests and 6 emulator viewer tests pass; field notes exercised on real EMIT crop |
| iOS Mobile 1.1.0 | Yes, unsigned device archive | Simulator build/launch and shared Swift workflow checks pass; physical-iPhone checks pending |

New in the mobile apps: image-linked point/box notes, explicit save/edit/delete,
revisit, CSV export and shared JSON backup/import. Classic controls are retained.
A box marks an area; View on image samples its centre pixel, not an ROI mean.

The Android APK retains the current 1.2.2 signing certificate. Earlier 1.2.1
installations can use a different key; preserve existing data and consult
[installation troubleshooting](INSTALL.md#if-android-says-app-not-installed).
The emulator update was tested under an isolated application identifier to leave
its older installation untouched. The public APK retains its original identifier.

The iOS archive requires Apple signing before phone installation. No App Store or
TestFlight upload has occurred. Simulated location checks are not physical GPS
accuracy validation. Only current downloads are public; application source stays private.
