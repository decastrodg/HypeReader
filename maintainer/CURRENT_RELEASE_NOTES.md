# HypeReader — field notes update

- **Android Mobile 1.3.0 / iOS Mobile 1.1.0:** mark image points or boxes, save field observations, revisit/edit/delete annotations, and export CSV or a transferable JSON notebook. Classic layout retained.
- Notes reopen with the same cube. Image coordinates and phone GPS are recorded separately. Export JSON before removing the app or clearing storage.
- **User guide edition 1.1:** complete 25-page illustrated PDF and editable Overleaf project, including all 25 tested input imports.
- **Packager 1.4.0:** Windows and Apple Silicon Mac downloads retained unchanged.

Android retains the current 1.2.2 signing certificate. The iOS download is a compiled
Xcode device archive requiring Apple signing before installation; it is not a signed IPA.

Validation: Android JVM tests and 6 emulator viewer tests; 11 Swift tests; shared
view-model workflow on a real EMIT package; iOS device archive and simulator build/launch.
Physical-phone annotation/GPS checks remain separate.

Only current downloads are public. Application source repositories remain private.
