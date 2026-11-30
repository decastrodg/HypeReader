# Maintaining the public download hub

The application source repositories are private. This public repository contains
installation guides and download metadata. Public release attachments must contain
the current Windows, Mac and Android application files, the explicitly unsigned
iOS app archive, the PDF/Overleaf user guide, and `SHA256SUMS`. Keep source ZIPs, credentials and signing keys
private. Always label the iOS archive as requiring signing before installation.

From the local delivery folder:

```sh
python3 HypeReader/maintainer/prepare.py --owner decastrodg
python3 HypeReader/maintainer/verify.py --workspace --assets release-assets
```

Preparation updates this hub’s pages and application checksums. It does not modify,
archive, publish or change the visibility of either private source repository.
The verifier rejects source archives and developer archives in the public catalog.

For an update, build and test the application in its private repository, copy the
installer into `release-assets/current`, and update `releases.json` with its version,
filename, size and SHA256. Review, commit and push this hub, then upload only the
catalog’s application files and `SHA256SUMS` to its public release.

Keep older releases as unpublished drafts and older files in the local archive.
The initial-create-only `publish.py` creates only the public hub; it refuses an
existing repository. Do not use it to update these already-existing repositories.
