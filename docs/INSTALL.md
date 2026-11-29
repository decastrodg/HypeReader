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

If you already have HypeReader, the installed copy may use a different signing
key. Save your packages and exported files outside the app before removing the
previous installation and installing the current APK. Uninstalling an app can
erase its stored data. If you cannot back up your files, report the error before
removing the installed app.

## iPhone / iPad

An App Store or TestFlight download is not available yet. Installation requires
a Mac with Xcode:

1. Open `ios/HypeReader.xcodeproj` from the [Mobile source repository](https://github.com/decastrodg/HypeReader-Mobile).
2. Select your Apple signing team and connect your iPhone.
3. Select the phone in Xcode and run the app.

The unsigned archive in the developer downloads cannot be installed directly on
an iPhone. See the [iOS build guide](https://github.com/decastrodg/HypeReader-Mobile/tree/main/ios).

## Open your imagery

Convert the original scene with the desktop Packager first. Copy the complete
output folder to your phone, keeping `metadata.json`, the MHC cube and any
PNG/geolocation files together. Choose **Open package folder** in the app.

Tap a pixel for its spectrum. Choose the display bands separately from the
spectral range. GPS can show your position on the image when the package contains
valid coordinates and covers your location.
