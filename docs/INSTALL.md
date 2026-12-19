# Install HypeReader

Choose your platform on the [downloads page](../README.md). Download the app file,
rather than GitHub’s automatically generated source-code ZIP.

## Windows Packager

Download the Windows `.exe` and open it. Python is included.
The current preview is unsigned; see [build status](STATUS.md).

## Mac Packager

Download the Mac ZIP, extract it and open **HypeReader Packager.app**.
Requires an Apple Silicon Mac with macOS 15 or newer. Python is included.
This preview is not notarized; see [build status](STATUS.md).

## Android Mobile

Requires Android 7 or newer.

1. Download the Android APK on your phone.
2. Open the downloaded file.
3. If Android asks, allow your browser or file manager to install this app.
4. Follow the installation prompts, then open HypeReader.

### If Android says “App not installed”

The current APK retains the certificate used by previous GitHub APK downloads. If Android rejects another existing installation,
report the installed version and exact message before uninstalling. Export your
field notes as JSON and keep source packages outside app-private storage before
any installation change that could remove local data.

## iPhone / iPad

Download the **iOS build (signing required)** from the [downloads page](../README.md)
to a Mac with Xcode. Extract the ZIP to obtain a `.xcarchive` folder,
which contains the compiled HypeReader app.

This is an unsigned Xcode archive. It must be signed with an appropriate Apple
provisioning profile before installation on an iPhone or iPad. Opening the ZIP
on a phone does not install it. An App Store or TestFlight link is not available yet.

## Open your imagery

Convert the original scene with the desktop Packager first. Copy the complete
output folder to your phone, keeping `metadata.json`, the MHC cube and any
PNG/geolocation files together. Choose **Open package folder** in the app.

Tap a pixel for its spectrum. Choose the display bands separately from the
spectral range. GPS can show your position on the image when the package contains
valid coordinates and covers your location.

## New controls

Light/Dark saves appearance. Pin reference retains spectrum A; subsequent taps update B.
Both curves share the selected interval, flagged-band mask and continuum settings.
Options includes an A/B comparison CSV export.

## Guided introduction

Quick tour appears on first use and can be reopened with **Quick tour**. Use **Back**, **Next**, **Skip** or **Done**. The phone home and viewer have separate introductions; opening another dataset does not repeat a completed guide.
