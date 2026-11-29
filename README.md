# HypeReader

Download the desktop Packager and native mobile viewers. Use the Packager to
convert supported original imagery, then open the exported package in the phone app.

## Current development downloads

These builds are previews. Choose your platform below. Files appear under
**Releases** when published; source-code ZIPs are for developers, not installers.

| Software | Platform | Version | Download / availability |
| --- | --- | --- | --- |
| Packager | Windows x64 | 1.4.0 | [HypeReader-Packager-1.4.0-Windows-x64.exe](https://github.com/decastrodouglas/HypeReader/releases/download/preview-2026-11-29.1/HypeReader-Packager-1.4.0-Windows-x64.exe) |
| Packager | macOS ARM64 | 1.4.0 | [HypeReader-Packager-1.4.0-macOS-arm64.zip](https://github.com/decastrodouglas/HypeReader/releases/download/preview-2026-11-29.1/HypeReader-Packager-1.4.0-macOS-arm64.zip) |
| Mobile app | Android | 1.2.2 | [HypeReader-Mobile-1.2.2-debug.apk](https://github.com/decastrodouglas/HypeReader/releases/download/preview-2026-11-29.1/HypeReader-Mobile-1.2.2-debug.apk) |
| Mobile app | iPhone / iPad | 1.0.0 | [Build from the iOS source](https://github.com/decastrodouglas/HypeReader-Mobile/tree/main/ios); Apple signing required |

**Android:** the current APK is debug signed. Its certificate differs from the
stored 1.2.1 build, so it cannot directly update that installation. Preserve your
existing app and data while arranging an appropriate migration.

**iPhone:** there is no directly installable IPA or TestFlight link yet. An
explicitly UNSIGNED archive is provided under developer files only; it cannot
be installed by downloading it on an iPhone.

The Windows build is unsigned and awaits a native Windows launch check. The Mac
ARM64 app targets macOS 15+; it is ad-hoc signed and not notarized. See the
[installation guide](docs/INSTALL.md) and [known limits](docs/STATUS.md).

## Versions and source

- [All available current and historical files](docs/VERSIONS.md).
- **HypeReader-Packager:** open-source Windows and Mac code in one repository.
- **HypeReader-Mobile:** open-source native Android and iOS code in one repository.
- [Supported input layouts](docs/SUPPORTED_DATA.md).

For scientific work, retain original data. MHC quantization is not lossless.
Wavelengths, calibration and coordinates must be valid for meaningful analysis.

## Report a problem

Use this repository's Issues tab. Include the software version, operating system,
source format and steps to reproduce the problem. Large/private satellite files
and signing credentials do not belong in an issue.

## License

HypeReader source is MIT licensed. Third-party libraries and mission data retain
their own license terms. This hub does not contain original satellite datasets.

<!-- related-repositories:start -->
[HypeReader](https://github.com/decastrodouglas/HypeReader) | [HypeReader-Packager](https://github.com/decastrodouglas/HypeReader-Packager) | [HypeReader-Mobile](https://github.com/decastrodouglas/HypeReader-Mobile)
<!-- related-repositories:end -->
