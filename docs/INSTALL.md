# Install HypeReader

Open this repository's Releases section and choose a file from the current
development preview. The version catalog separates current previews from older
archival builds. Do not use GitHub's automatically generated source ZIP as an
installer.

## Windows Packager

Download the Windows x64 `.exe`. This is the desktop converter for supported
original imagery. It includes its Python runtime; users do not install Python.
The current executable is unsigned and awaits a native Windows launch check.

## Mac Packager

Download the macOS ARM64 ZIP, extract it and open HypeReader Packager.app. The
current build requires an Apple Silicon Mac with macOS 15 or newer. It is locally
ad-hoc signed and not notarized. Python and the scientific runtime are bundled.

## Android Mobile

Download the current debug APK to a compatible Android phone (Android 7 or newer).
Android may request permission for the application you use to open the APK to
install it. This is a development build, not a Google Play release.

The current debug certificate differs from the stored 1.2.1 APK, so it cannot
directly update that installation. Keep the existing app/data while arranging a
proper signing or migration approach. Do not delete an installed app just to try
an update that Android rejects.

## iPhone / iPad

There is currently no signed IPA or TestFlight invitation. The iOS source can be
opened on a Mac in Xcode from HypeReader-Mobile/ios/HypeReader.xcodeproj. Select an
Apple signing team and your connected phone before running it. The explicitly
UNSIGNED archive is a developer artifact and will not install by opening it on
an iPhone. See the mobile source repository's build instructions.

## Open data in the mobile apps

Convert the original scene with the desktop Packager first. Copy one complete
processed product folder to the phone, keeping metadata.json, its MHC cube and
any PNG/geolocation companions together. Choose Open package folder in the app.
The mobile viewer does not directly import original NetCDF, ENVI or per-band
satellite downloads.

Tap a pixel for its spectrum. Choose display bands separately from the spectral
range. GPS shows the reported phone position only when valid coordinates and
dataset coverage allow it; a test crop might not cover your current location.
