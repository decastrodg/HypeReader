# HypeReader development builds - 2026-11-29

Windows and macOS Packager 1.4.0, Android Mobile 1.2.2, and iOS source/developer
artifacts. The Android home-screen personal-name row has been removed.

These are development builds, not a declaration of public-release acceptance.
Windows is unsigned and was cross-built, with native Windows launch pending.
The Mac app is ad-hoc signed and not notarized. Android is debug signed; its key
differs from the stored 1.2.1 APK, so it cannot directly update that installation.
Do not remove an existing app without a data-preserving migration plan.

There is no directly installable iPhone IPA. The explicitly UNSIGNED archive is
for developers; install from Xcode with Apple signing, or use a future signed
distribution. Physical-iPhone validation remains pending.

Source archives include tiny synthetic fixtures and selected ECC development
guides. Original satellite downloads, app signing keys and personal data are not
included. See SHA256SUMS and the source repositories for build/testing details.

Repository portability update: checksum-verified text files are now checked out with LF on Windows, macOS and Linux. The source archives include this Git configuration fix. Application source and installer bytes are unchanged; the earlier preview remains available.
