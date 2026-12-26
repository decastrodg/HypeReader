# HypeReader

Offline hyperspectral and multispectral image inspection on your smartphone.
Prepare a product with **HypeReader Packager** on your computer, then inspect pixel
spectra, compare two locations, use continuum removal, see your position on
georeferenced imagery and save field notes on your phone.

**New in Packager 1.7.1:** task tabs, Light/Dark with bundled IBM Plex fonts,
custom rectangle/polygon crops, your own navigation map, GIS field-plan imports
and a rewritten in-app Quick tour. Android and iOS downloads are unchanged.

**Compatibility:** current phone apps read the cube and optional navigation PNG.
Extra planned points, polygons and map layers are packaged for the **next mobile
reader update** and are not displayed by the current downloads.

## Downloads

| Software | Platform | Version | Download |
| --- | --- | --- | --- |
| Packager | Windows x64 | 1.7.1 | [Download for Windows](https://github.com/decastrodg/HypeReader/releases/download/georeferenced-cuprite-1.4.6/HypeReader-Packager-1.7.1-Windows-x64.exe) |
| Packager | macOS ARM64 | 1.7.1 | [Download for Mac](https://github.com/decastrodg/HypeReader/releases/download/georeferenced-cuprite-1.4.6/HypeReader-Packager-1.7.1-macOS-arm64.zip) |
| Mobile app | Android | 1.4.6 | [Download for Android](https://github.com/decastrodg/HypeReader/releases/download/georeferenced-cuprite-1.4.6/HypeReader-Mobile-1.4.6.apk) |
| Mobile app | iPhone / iPad | 1.2.5 | [Download iOS build (signing required)](https://github.com/decastrodg/HypeReader/releases/download/georeferenced-cuprite-1.4.6/HypeReader-iOS-1.2.5-UNSIGNED-device-archive.zip) |

**Android:** open the downloaded APK on your phone and follow the installation prompts.

**Mac:** extract the ZIP and open HypeReader Packager. Requires Apple Silicon and macOS 15+.

**iPhone/iPad:** the download is an Xcode archive for Apple signing. The publisher
completes installation/distribution through Xcode; opening the ZIP on an iPhone
does not install it. [iOS instructions](docs/INSTALL.md#iphone--ipad).

[Installation](docs/INSTALL.md) · [Supported datasets](docs/SUPPORTED_DATA.md) · [Build status](docs/STATUS.md)

## User guide

[Download the user guide (PDF)](https://github.com/decastrodg/HypeReader/releases/latest/download/hypereader_guide.pdf)

The 18-page guide explains each workflow and control, including Light/Dark,
comparison, continuum methods, GPS, field notes and all 25 tested input imports.

## Quick tour

Packager 1.7.1 follows **Source → Area → Field plan → Navigation image → Export**.
Its eight-step tour opens and scrolls the relevant task before highlighting the
control. Full scene stays the default, and preview generation stays optional.

Custom areas accept pixel bounds, coordinate bounds with a CRS, or a drawn
polygon. Planning inputs accept CSV, WGS84 GeoJSON, KML/KMZ and shapefiles exported
from GIS software. Google Maps pins are checked and explicitly confirmed; camera
centres and routes are not imported as points. Additional GeoTIFF maps include
lightweight PNG overviews for future mobile layer display. A custom navigation
image changes the displayed map, never the cube's spectra.

The PDF and video still show the earlier desktop layout. Use the updated desktop
tour for the current controls; the PDF was not changed in this update.

On first use, a short guide highlights the controls. **Skip** or **Done** closes it;
**Quick tour** opens it again whenever needed. Mobile home and viewer each have
their own introduction. Windows and Mac explain the Packager workflow. Guides
use green highlights and Back/Next controls. Phone guides scroll controls above
the instruction card. The Packager uses one opaque native card and an outline,
so dimming windows cannot cover the instructions or intercept clicks.

## Loading progress

Percentages apply to the named phase: one phase reaches 100% before the next starts. File-provider discovery and opaque image codecs may show an activity indicator instead. [How progress is measured](docs/LOADING_PROGRESS.md).

## Try Cuprite

The optional final home-tour step offers **Try Cuprite demo**, after the own-data controls. The 5.2 MB example is included: no download, account or file picker is needed. Tap pixels, compare spectra and save practice notes. Source: [NASA/JPL AVIRIS](https://aviris.jpl.nasa.gov/data/free_data.html). The image covers a small area in Nevada, USA, and preserves its source UTM 11N/WGS84 grid, rotation and band-quality mask. A fresh phone fix outside this image is labelled “GPS active · Outside this image”; the phone marker appears only inside coverage. Waiting, invalid and stale fixes are distinct states.

## Compare two spectra

Tap a pixel and choose **Pin reference**. Tap another pixel to update B while A
stays fixed. Both use the same interval, band mask and continuum settings.
Use **Replace reference**, **Clear comparison** or export the A/B comparison CSV.

## Video tutorial

[![Watch the HypeReader tutorial](https://i.ytimg.com/vi/MRm7PnfzDCA/hqdefault.jpg)](https://youtu.be/MRm7PnfzDCA)

[Watch the complete tutorial](https://youtu.be/MRm7PnfzDCA). English written instructions
follow a real EMIT product from desktop packaging to mobile inspection. The PDF covers mobile inspection and comparison; use the in-app Packager tour for the current desktop controls.

## Use your data

1. Open a supported product file or complete scene folder in Packager.
2. Create a package; full-scene export is the default and PNG generation is optional.
3. Copy its complete folder to the phone and choose **Open package folder**.
4. Inspect spectra, compare pixels and save point/box field notes. Export JSON for a notebook backup.

Compatible private airborne imagery can use the same workflow when the format and
spectral/spatial metadata are supported. See the guide for product-specific inputs.

## Help and privacy

[Report a problem](https://github.com/decastrodg/HypeReader/issues) with the platform,
version and steps to reproduce it. [Privacy policy](docs/PRIVACY.md).

## License

Third-party libraries and mission data retain their own license terms.
