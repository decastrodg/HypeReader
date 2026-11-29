# Maintainer: publishing the three repositories

The local delivery folder contains three sibling Git repositories:

```text
HypeReader_GitHub/
  HypeReader/             user hub, guides and release metadata
  HypeReader-Packager/    Windows/macOS source
  HypeReader-Mobile/      Android/iOS source
  release-assets/        binaries/source ZIPs for release attachments, outside Git
  repositories.json     intended owner, repository names and descriptions
```

The user hub is not another copy of the application source. Binaries are attached
to its Releases, keeping all three source clones small. The source repositories
contain their own identical version-1 fixture snapshot; they do not require each
other to be cloned.

## Prepare without publishing

From the delivery folder, run:

```sh
python3 HypeReader/maintainer/prepare.py
python3 HypeReader/maintainer/verify.py --workspace --assets release-assets
```

To generate real cross-repository and download links, supply your GitHub username
or organization using `--owner` on the prepare command. This creates local commits
and source ZIPs and refreshes checksums. It does not create remote repositories.
The root README explicitly marks publication pending while the owner is unknown.

## Publish after review

Use an authenticated GitHub CLI account allowed to create the three public
repositories. Sign in using `gh auth login`; never paste passwords or tokens into
source, command arguments or chat. Then:

```sh
python3 HypeReader/maintainer/publish.py --owner YOUR_GITHUB_NAME --publish
```

The explicit `--publish` action creates the three public repositories, pushes main
and publishes only the current preview in the user hub. It includes the prepared
current assets and SHA256SUMS. It does
not buy accounts, sign phone apps, publish to app stores or email testers.

Without `--publish`, the script only checks or prepares local files. It refuses
existing remote repository names rather than overwriting an existing project.
If a publication fails partway through, inspect publication-result.json and the
remote state before resuming; the script does not force-push or overwrite releases.

The sample owner argument is a placeholder. Final public URLs can be generated
only after the actual GitHub owner is supplied and the repositories are created.

## Updating versions

Update the applicable source repository, run its tests and build the target.
Review the actual signing/device acceptance status. Copy the artifact to
release-assets/current, update releases.json (filename, version, status, size and
SHA256), and choose a new preview/release tag and notes. Keep older builds in a local maintainer archive. Unpublish older GitHub releases
by changing them to drafts; only one current release should be public. Do not
overwrite an already published version’s bytes. Regenerate source ZIPs and
checksums with prepare.py. Keep the fixture snapshots synchronized on an intentional
package-contract change.

References:

- https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases
- https://cli.github.com/manual/gh_repo_create
- https://cli.github.com/manual/gh_release_create
