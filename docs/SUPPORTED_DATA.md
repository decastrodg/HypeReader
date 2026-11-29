# Supported data and validation scope

This table describes implemented layouts. Mission names alone do not establish
support for every processing level, collection version or archive layout.

| Input | Implemented layout | Validation |
| --- | --- | --- |
| EMIT L2A | Reflectance NetCDF v001/v002 with GLT and spectral tables | Three real scenes and synthetic lookup/scaling tests |
| EMIT L1B | Radiance NetCDF with GLT and spectral tables | One real scene |
| PACE OCI L1B | `observation_data/rhot_blue`, `rhot_red`, `rhot_SWIR` with per-pixel location | One real reflectance-variable file |
| PACE OCI L2 SFREFL | `geophysical_data/rhos` and wavelength/navigation arrays | One real file |
| AVIRIS-5 L2A | CF map-grid NetCDF reflectance group | One real 424-band file |
| AVIRIS-NG | ENVI image/header, BIL | One real 425-band file |
| AVIRIS Classic | ENVI radiance/reflectance, BIP/BIL, gain files where provided | Three real 224-band products |
| Landsat 5/7/8/9 | C2 L2 TIFF bands with MTL; separate reflectance and temperature | Real products including SLC-off and one TAR |
| Sentinel-2 | Single-tile L2A SAFE with metadata, TIFF/JP2 band files | One real TIFF-based SAFE; synthetic TIFF/JP2 fixture |
| HLS L30 | Per-band TIFFs; reflectance and brightness temperature separated | One real scene |
| Hyperion | Numbered USGS per-band GeoTIFFs | One real 242-band scene |
| ASTER L1T | VNIR/SWIR/TIR TIFF groups and gain metadata | One real 14-band product |
| ASTER AST_07 | Per-band surface reflectance TIFFs | One real three-band product |
| NAIP | Four-band GeoTIFF | One real four-band product |
| PRISMA | Geocoded L2D HCO `.he5` with expected scale and coordinate attributes | One real northern Italy scene plus synthetic fixture; see TESTED_DATA.md |
| EnMAP | Paired METADATA.XML and SPECTRAL_IMAGE BSQ/HDR or standard TIFF | One real Nevada L2A BSQ/HDR/XML scene plus fixture checks |
| DESIS | Paired SPECTRAL_IMAGE TIFF and METADATA XML with expected band table | Synthetic fixture only |
| PlanetScope | Recognized analytic surface-reflectance GeoTIFF naming | Synthetic fixture only |
| Generic GeoTIFF / ENVI | Existing multiband raster and header/tags | Synthetic fixtures and source-reader checks |

Reflectance and radiance are distinct measurements. The importer reports the
variables and units it recognizes; the tested PACE L1B file supplies `rhot`
reflectance, not radiance. Other OCI radiance layouts are not implemented.

ASTER groups are aligned on the 15 m VNIR grid; Sentinel-2 uses a common 20 m
grid. Resampling uses nearest neighbor. Native pixel detail remains limited by
each band's original resolution. QA, viewing-angle and quicklook files are not
appended as spectral bands in supported collections.

Wavelengths are retained when known. Unknown centers, such as those absent from
the supplied Hyperion or generic NAIP metadata, are not inferred merely from a
sensor label. The user may supply a matching spectral table.

The application is an importer and packager. It does not perform atmospheric
correction, universal raw-flightline orthorectification or automatic cross-scene
mosaicking. See [validation](VALIDATION.md) for the difference between local tests
and CI fixtures.
