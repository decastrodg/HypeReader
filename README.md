# HypeReader

Offline hyperspectral and multispectral image inspection on your smartphone.
Prepare a product with **HypeReader Packager** on your computer, then inspect pixel
spectra, compare two locations, use continuum removal, see your position on
georeferenced imagery and save field notes on your phone.

**iOS 1.5.1 on the App Store:** iPhone and iPad now have the same features as Android 1.9.1 —
Library reference, three-spectra comparison, Spectrum follows my position and **Download a scene crop**
with Standard and Large crops, with the image directly above the spectrum.

**New in Android 1.9.2:** Download a scene has its own **Quick tour**, and step 2 is now **Sensor**.
The point you searched is kept in the package as a **Download point** layer, with its pixel selected as B
when the crop opens. In Go to, **Show on image** now selects the target pixel as B, ready for **Pin reference**.
With GPS on, the image and spectrum no longer jump while your position updates.

**Android 1.9.1:** the location buttons now sit above the image, so the image is directly
above the spectrum. In Download a scene, the location field explains what it accepts and resolves short
Maps links; HLS, ASTER and Sentinel-2 offer a **Large** crop (1024 × 1024, about 16 times more data);
and step 4 says it downloads a crop, with a link to the Packager for whole scenes.

**Android 1.9.0:** **Download a scene crop** on the home screen. Pick a place on a world map
(NASA Blue Marble imagery when online, a drawn offline map otherwise), type coordinates, paste a map
link, use your GPS position or a saved point. Then choose a source (EMIT, AVIRIS, PACE, HLS, ASTER or
Sentinel-2) and a scene, and the phone downloads only a small crop and opens it as a package. NASA
sources need your own free Earthdata token; **Get a token…** shows how. **Downloaded scenes…** opens or
deletes crops. This is the only online part of the app besides optional short-link resolution; see the
[privacy policy](docs/PRIVACY.md).

**Android 1.8.1:** turn on GPS, open a georeferenced package and switch on
**Spectrum follows my position**: B is plotted at the pixel where you stand and updates as you walk,
with the pixel and GPS accuracy shown below. Tapping the image stops following; an old location or a
position outside the image pauses it.

**Android 1.8.0:** the Library reference panel asks how to show the USGS spectrum C:
**Resampled to package bands** (a purple curve at your image's bands, with dots for sensors with up
to 32 bands) or **Full USGS spectrum**. If a package's cube file does not open — for example a cloud
download interrupted while the app was in the background — the viewer offers **Try again** and
retries once by itself when you return. Tapping just around the spectrum chart removes the red cursor.

**Android 1.7.0:** compare three spectra at once — **A** a pinned pixel (dashed amber),
**B** the selected pixel (solid green) and **C** a USGS library spectrum (purple). Pinning no
longer removes the library spectrum and vice versa; **Clear A** and **Clear C** remove each one.
The comparison CSV adds C rows with the same columns. A zoomed image can no longer be dragged
out of its frame.

**Android 1.6.1:** the same screens, wording and feedback as the iOS app; the package
image and summary appear while the cube file opens, with each stage, its size and a seconds
counter; the library spectrum is drawn as a thin full curve with dots at your image bands; a
typed field note is no longer lost by an accidental tap or rotation, editing keeps its number,
and tapping a yellow mark opens the note.

**Android 1.6.0 — Library reference:** beside **Pin reference**, choose a spectrum from
an offline copy of the USGS Spectral Library Version 7 (splib07a, all 2,456 reflectance
records). It becomes reference A, resampled to your image bands, while tapping pixels keeps
updating B. Library spectra support visual comparison only; they do not identify materials.
Radiance, temperature and top-of-atmosphere reflectance packages are refused with the reason.
iOS has Library reference from 1.5.1.

**New in Packager 1.8.0:** an amber icon, so the Packager is easy to tell apart from the
mobile app, and preparation for the Mac App Store, where it is in App Review. Cubes and the
package format are unchanged. Packager 1.7.4 added published band widths (`fwhm_nm`) for
Landsat 4–9, HLS, ASTER, Sentinel-2 and PACE OCI, which Library reference uses to resample
spectra.

**Earlier — Android 1.5.4 / iOS 1.3.4:** one **Save point** button saves the
selected pixel B, reference A, the Go to target, your GPS position, a new tapped point or a
drawn box as a field note. **Layers** can hide note marks, and choosing a map closes the panel.
On iPhone, pinch zooms where your fingers are, double tap zooms in or resets, and a zoomed
image pans with one finger; markers now look the same on both apps.

**Go to…** accepts coordinates or a pin link from Google Maps or Apple Maps,
shows a reviewed target, pins its pixel as reference A, and saves it as a point. Image, Location
and Spectrum controls are grouped; the cyan target stays separate from phone GPS.

The mobile app also includes searchable display bands, bundled IBM Plex typography,
and **Layers** for prepared maps and planned GIS points, lines and polygons.
Maps support opacity and class legends; planned features remain separate from
field notes. Light/Dark, spectrum comparison, continuum and GPS remain available.

**Compatibility:** field layers require **Android 1.5.0 or iOS 1.3.0**. Prepare
and copy the complete folder with Packager 1.8.0. Older apps still read its cube
and navigation image. Store updates may take time to appear after review.

## Downloads

| Software | Platform | Version | Download |
| --- | --- | --- | --- |
| Packager | Windows x64 | 1.8.0 | [Download for Windows](https://github.com/decastrodg/HypeReader/releases/download/android-1.9.2/HypeReader-Packager-1.8.0-Windows-x64.exe) |
| Packager | macOS ARM64 | 1.8.0 | [Download for Mac](https://github.com/decastrodg/HypeReader/releases/download/android-1.9.2/HypeReader-Packager-1.8.0-macOS-arm64.zip) |
| Mobile app | Android | 1.9.2 | [Download for Android](https://github.com/decastrodg/HypeReader/releases/download/android-1.9.2/HypeReader-Mobile-1.9.2.apk) |
| Mobile app | iPhone / iPad | 1.5.1 (App Store) | [Install on the App Store](https://apps.apple.com/app/id6850416683) |

**Android:** open the downloaded APK on your phone and follow the installation prompts.

**Mac:** extract the ZIP and open HypeReader Packager. Requires Apple Silicon and macOS 15+.

**iPhone/iPad:** install from the App Store. Its release process is separate from
the Android APK download. An older [unsigned Xcode archive (1.3.4)](https://github.com/decastrodg/HypeReader/releases/download/android-1.9.2/HypeReader-iOS-1.3.4-UNSIGNED-device-archive.zip)
is available for authorized Apple-signed local builds; that ZIP does not install
on a phone. The App Store serves iOS 1.5.1 (20), which adds Library reference and
Download a scene crop. Android 1.9.2 (26) is available here as an APK; it installs over the
1.5.x to 1.9.1 GitHub APKs and keeps your notes. Google Play closed testing (Alpha) has 1.9.1; 1.9.2 is in review there.

**Spectral library credit:** Kokaly, R.F., Clark, R.N., Swayze, G.A., et al., 2017, USGS Spectral
Library Version 7: U.S. Geological Survey Data Series 1035, https://doi.org/10.3133/ds1035;
data release https://doi.org/10.5066/F7RR1WDJ. USGS data are in the public domain.


[Installation](docs/INSTALL.md) · [Supported datasets](docs/SUPPORTED_DATA.md) · [Build status](docs/STATUS.md)

## User guide

[Download the user guide (PDF)](https://github.com/decastrodg/HypeReader/releases/latest/download/hypereader_guide.pdf)

The 18-page guide explains each workflow and control, including Light/Dark,
comparison, continuum methods, GPS, field notes and all 25 tested input imports.

## Quick tour

Packager 1.8.0 follows **Source → Area → Field plan → Navigation image → Export**.
Its eight-step tour opens and scrolls the relevant task before highlighting the
control. Full scene stays the default, and preview generation stays optional.

Custom areas accept pixel bounds, coordinate bounds with a CRS, or a drawn
polygon. Planning inputs accept CSV, WGS84 GeoJSON, KML/KMZ and shapefiles exported
from GIS software. Google Maps and Apple Maps pins are checked and explicitly confirmed; camera
centres and routes are not imported as points. Additional GeoTIFF maps include
lightweight PNG overviews for the mobile Layers panel. A custom navigation
image changes the displayed map, never the cube's spectra.

The PDF and video still show the earlier desktop layout. Use the updated desktop
tour for the current controls; the PDF was not changed in this update.

On first use, a short guide highlights the controls. **Skip** or **Done** closes it;
**Quick tour** opens it again whenever needed. Mobile home and viewer each have
their own introduction. Windows and Mac explain the Packager workflow. Guides
use green highlights and Back/Next controls. Phone guides scroll controls above
the instruction card. The Packager uses one opaque native card and an outline,
so dimming windows cannot cover the instructions or intercept clicks.

## Go to coordinates or a Maps pin

In Android **1.5.3** or iOS **1.3.3** and newer, open a package and choose **Go to…** below the image.
Paste decimal **latitude, longitude** in WGS84 or a supported Google Maps or Apple Maps pin link.
Choose **Review point**, confirm the coordinates, then **Show on image**, **Use as reference (A)** or
**Save point note…**. The cyan target is independent of the blue phone GPS marker.
The package must have usable geometry and cover the requested point.

Coordinate pairs and full supported pin links work offline. Short links offer
**Resolve short link online** with a disclosure; only that action sends the shared
link to the selected provider (Apple or Google). Camera centres, routes and ambiguous named-place links ask for
copied coordinates instead. Existing spectrum, comparison and continuum tools
remain available. The PDF/video precede this control; use the updated Quick tour.


Apple full coordinate pins and legacy labeled pins work offline. Apple and Google
short links require the separate online action; a route, map camera, named search
or place ID without an explicit coordinate is not imported as a point.

## Maps and planned targets

Prepare maps and GIS points/lines/polygons in Packager 1.8.0, then open the complete
exported folder in Android 1.5.0 or iOS 1.3.0. Choose **Layers** to select a map,
adjust opacity, inspect its legend or search a planned target and **View on image**.
Targets outside the image keep their coordinates and properties. Use **Field notes**
to record new observations; planned targets remain separate. Image taps always
read spectra from the MHC cube, even while another map is displayed.

## Loading progress

Percentages apply to the named phase: one phase reaches 100% before the next starts. File-provider discovery and opaque image codecs may show an activity indicator instead. [How progress is measured](docs/LOADING_PROGRESS.md).

## Try Cuprite

The optional final home-tour step offers **Try Cuprite demo**, after the own-data controls. The 5.3 MB example is included: no download, account or file picker is needed. Tap pixels, compare spectra and save practice notes. Source: [NASA/JPL AVIRIS](https://aviris.jpl.nasa.gov/data/free_data.html). The image covers a small area in Nevada, USA, and preserves its source UTM 11N/WGS84 grid, rotation and band-quality mask. A fresh phone fix outside this image is labelled “GPS active · Outside this image”; the phone marker appears only inside coverage. Waiting, invalid and stale fixes are distinct states.

The demo now includes SWIR/NIR false color, NIR grayscale and a small
**Buddingtonite — reference ROI** map. Its14 labeled pixels come from the
[NV5/ENVI Cuprite tutorial](https://www.nv5geospatialsoftware.com/docs/HyperspectralAnalysisTutorial.html),
with an inspection target and a comparison pixel. Unlabeled areas have no inferred
mineral identity; these layers do not run automatic mineral classification.

iOS tools have outlined buttons, adaptive Light/Dark editors and fixed Save/Cancel
actions above the keyboard. **Done** dismisses editing without clearing the draft.

## Compare two spectra

Tap a pixel and choose **Pin reference**. Tap another pixel to update B while A
stays fixed. Go to also lets you pin the current coordinate target as A or save
its field note without re-entering it. Both use the same interval, band mask and continuum settings.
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
