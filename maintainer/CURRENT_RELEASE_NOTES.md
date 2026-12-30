# HypeReader — current downloads

- Packager1.7.4 Windows/macOS: packages from Landsat 4–9, HLS, ASTER, Sentinel-2 (per spacecraft) and PACE OCI include published band widths (`fwhm_nm`) from USGS, NASA JPL, ESA and NASA PACE. Cubes are unchanged; 1.7.3 packages still open.
- Android1.7.0(21): pinned pixel A, selected pixel B and USGS library spectrum C shown together (C purple: dots for up to 32 bands, dotted line otherwise); Clear A / Clear C; comparison CSV adds C rows with the same columns; zoomed image stays inside its frame. Same Android certificate as 1.6.1.
- Android1.6.1(20): same screens, wording and feedback as the iOS app; package image and summary shown while the cube opens, with stage, size, seconds and a cloud-download note; library spectrum drawn as a thin full curve with band dots; field-note drafts kept on accidental tap or rotation, edits keep their number, tapping a mark opens the note, dated export names. Same Android certificate as 1.6.0.
- Android1.6.0(19): Library reference — an offline copy of the USGS Spectral Library Version 7 (splib07a, 2,456 reflectance records) as reference A, resampled to the image bands, for visual comparison only (it does not identify materials). Radiance, temperature and top-of-atmosphere reflectance packages are refused with the reason. Same Android certificate as 1.5.4. iOS 1.4.0 with this feature is not released yet; the App Store serves 1.3.4.
- Android1.5.4(18), iOS unsigned archive1.3.4(13): one Save point menu (selected B, reference A, Go to target, GPS, new point or box), Save A/B shortcuts beside the comparison, a Layers switch to hide note marks, and map selection that closes Layers. iPhone pinch zooms at the fingers, double tap zooms or resets, zoomed pixels stay sharp and a zoomed image pans; the spectrum chart pinches and pans. Markers match on both apps. Same Android certificate as 1.5.3.
- Android1.5.3(17), iOS source/unsigned archive1.3.3(12): coordinates and Google/Apple Maps pins; review a target, show it, use its pixel as reference A, or save a point note. Reopen Go to for current-target actions. B and phone GPS remain independent.
- Google coordinate-search links with latitude/longitude in the URL path are now recognized, including the reported short share.
- Explicit iOS buttons, keyboard-safe Save/Cancel/Done, Light/Dark editors and clearer searchable display-band rows.
- Included Cuprite demo adds display maps and a credited buddingtonite reference ROI, with an inspection target. This is reference data, not an automatic mineral classifier.
- Packager1.7.3: Apple pin support and corrected online permission/link resolution. Frozen Mac HTTPS uses system certificate trust; both platform checks passed.
- Existing standalone Android certificate/ID retained. Only current downloads are offered.
- iPhone/iPad installation remains through the App Store. The unsigned archive needs Apple signing. These GitHub updates do not replace either store submission.
- User guide PDF and tutorial video are unchanged. Use the updated in-app Quick tour for current controls.

See docs/STATUS.md for verification and its limits.
