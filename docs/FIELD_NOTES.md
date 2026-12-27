# Field notes (Android 1.3 / iOS 1.1)

The existing image viewer has a **Field notes** button. Notes are separate from
science measurements and do not change the cube, coordinates, display bands or
continuum calculation.

1. Open a processed package. Choose **Field notes**, then **Mark a point** or
   **Draw a box**. Position the view with normal pan/zoom before drawing a box.
2. Tap a pixel or drag a rectangle, enter a title/observation and press **Save**.
   **Cancel note** returns to normal spectrum sampling without saving a draft.
3. Yellow numbered points/boxes remain aligned with the full-resolution image
   during pan/zoom and display changes. The red marker remains the sampled pixel;
   the blue marker remains the phone location.
4. Open the notes list to **View on image**, **Edit**, or **Delete** a note. Delete
   requires confirmation. View on image focuses the annotation and samples its
   centre pixel. A box does **not** calculate an ROI mean spectrum.
5. Reopening the same cube restores its notebook. Save is explicit and atomic;
   closing an unsaved editor discards its draft. Export a JSON backup before
   removing the app or clearing app storage.

## Export and transfer

- **Export CSV** produces a human-readable table, including note text, inclusive
  zero-based pixel bounds, timestamps, image-centre coordinates, separate phone
  fix fields and analysis settings. CSV user text is spreadsheet-formula escaped.
- **Export JSON** preserves the version-1 notebook for backup/transfer.
- On the other phone open the **same cube**, then **Import notes JSON**. Both
  platforms accept the same schema. Import adds new IDs; an existing ID is kept,
  including local edits. Imports are bounded to 32 MB / 2,000 notes and reject a
  different cube, unsupported schema, invalid bounds or duplicate IDs.
- The notebook is app-private, not automatically written to the source folder or
  cloud. Sharing a package alone does not include locally saved notes. JSON/CSV
  exports include observations and any recorded location; choose whom to share with.

## Coordinates and provenance

Pixel indices are zero based and inclusive. A point has equal start/end indices.
Box map coordinates refer to its centre, calculated from package geometry at
creation; a box's pixel bounds remain its primary geometry. Missing image map
coordinates remain absent. Phone GPS is recorded independently at creation only
when enabled and its fix is no more than 60 seconds old. Accuracy, original fix
time and simulated-source status accompany it. Editing text preserves creation
coordinates/settings and changes only the modification timestamp and text.
Analysis settings describe the context at creation, not a stored spectrum or a
new analytical measurement. Use the spectrum CSV export to save numeric spectra.

Notebooks use a bounded sampled SHA-256 fingerprint over a format tag, file size,
first 64 KiB and last 64 KiB of the cube plus dimension checks. This avoids reading
multi-gigabyte files to open notes and survives ordinary file moves/renames. It is
not a full-file integrity checksum; replacing only unsampled bytes could retain
the identifier. Repackaging/cropping usually creates a different notebook. Preserve
original cubes and JSON backups for reproducibility. No MHC format change is made.

Current GitHub apps also let you open Go to, review coordinates or a Maps pin,
then Save point note. For the transient current target, reopen Go to and choose
Save current target note. Entered coordinates describe a planned target, not an
automatically recorded field visit. Phone GPS stays separate.
