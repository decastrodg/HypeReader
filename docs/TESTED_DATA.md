# Tested data and scope

The baseline inventory contains 32 processed packages from 25 tested input imports,
including one Landsat 9 scene tested as both an extracted folder and a TAR.
Temperature components are separate packages, so package counts are not independent
acquisition counts. Full-scene collections remain outside this source repository.

In HypeReader-Packager, see `validation/baseline/tested-products.csv` for individual products, exported
band counts, units and quality notes. The acquisition table/PDF is a separate
user document. The implementation-level matrix remains in
`docs/SUPPORTED_DATA.md`.

Real tested families: EMIT L2A/L1B, PACE OCI L2 and the supplied L1B rhot layout,
AVIRIS-5, AVIRIS-NG, AVIRIS Classic, Hyperion, Landsat 5/7/8/9 Collection 2 L2,
Sentinel-2B L2A SAFE, HLS L30, ASTER L1T and AST_07, NAIP, PRISMA L2D HCO and EnMAP L2A.

PRISMA's real test scene is northern Italy, acquired 2020-05-24, with 234 usable
positive-wavelength channels. EnMAP's real L2A test scene is Nevada, acquired
2023-07-07, with 224 bands, opened using paired METADATA.XML, BSQ and HDR files.
Neither scene covers Stanford. Those real-product checks were added after the
older component support matrix was written. The 2018 AVIRIS Classic package has
a source/quantization quality warning and is not certified for reliable analysis.
DESIS and PlanetScope remain fixture-tested layouts, not real-product validation.

This consolidation reruns synthetic compatibility checks and build checks; it
does not claim to rerun every original mission import or physical-phone GPS test.
