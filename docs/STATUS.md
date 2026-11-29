# Current development status

| Target | Built | Current acceptance limits |
| --- | --- | --- |
| Windows Packager 1.4.0 | Yes, cross-built on Mac | Unsigned; native Windows launch/export still pending |
| Mac Packager 1.4.0 | Yes | Bundled runtime and small export checked; ad-hoc signed, not notarized |
| Android Mobile 1.2.2 | Yes | JVM tests pass; debug signed; direct 1.2.1 update blocked by key mismatch |
| iOS Mobile 1.0.0 | Yes, unsigned device archive | No signed installer; physical-iPhone Files/GPS/large-scene checks pending |

The source repository split adds no app feature or UI change. Its independent
build/test paths and matching tiny fixture snapshots are checked separately.
Successful compilation or simulated location checks are not physical-device or
field-accuracy validation. TestFlight/App Store publication has not occurred.

The preview release notes retain these limits. Historical files in the legacy
release were not revalidated in this split and may contain older bugs or branding.
