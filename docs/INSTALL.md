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

1. Download **HypeReader-Mobile-1.9.1.apk** on your phone.
2. Open the downloaded file.
3. If Android asks, allow your browser or file manager to install this app.
4. Follow the installation prompts, then open HypeReader.

### If Android says “App not installed”

The 1.9.1 APK retains the certificate used by the 1.5.0 to 1.9.0 GitHub APKs, so it installs over them and keeps your notes. If Android rejects another existing installation,
report the installed version and exact message before uninstalling. Export your
field notes as JSON and keep source packages outside app-private storage before
any installation change that could remove local data.

## iPhone / iPad

Install from the [App Store](https://apps.apple.com/app/id6850416683). The store
version is managed separately from GitHub's Android APK. The App Store serves
iOS 1.3.4; iOS 1.5.1 with Library reference and Download a scene crop has not been released yet. This Android APK release
does not replace the iPhone binary.

The optional unsigned Xcode archive on the downloads page is for a Mac with Xcode
and authorized Apple signing. Opening that ZIP on an iPhone does not install it.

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

## Check the installed Android version

After installing the 1.9.1 APK, the viewer shows LOCATION above the image and the home screen shows
**DOWNLOAD A SCENE**. Android's app-information screen should show version **1.9.1**.
Direct APK and Google Play installations use separate application identities. If
two icons are present, check which installation you opened. Use the same channel
for updates to that installation; keep notes backed up through Export JSON.
