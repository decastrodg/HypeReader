# Loading progress

Percentages measure completed work within the named phase, not elapsed time or
an estimate of overall duration. A new phase can start again at 0%.

| Phase | Measured work |
| --- | --- |
| Metadata/header reading | Actual bytes read, when the total is known |
| Android non-seekable provider copy | Bytes written; EOF/flush must succeed before completion |
| Overview generation | Source tile groups sampled, then contrast channels and output rows |
| Included sample preparation | Bytes copied; integrity verification is a separate phase |
| Desktop conversion | Source rows scanned, spatial tiles written and index entries written |
| Desktop preview | Channels prepared or full-resolution rows drawn |

File-provider discovery, platform PNG decoding, PNG encoding, geolocation export
and opaque mission-reader initialization may not expose a measurable total. These
show the current stage with an indeterminate indicator. No whole cube is loaded
merely to provide a percentage. Rendering/copy notifications are coalesced by
integer percent, and the current-operation token rejects superseded UI updates.

A phase at 100% does not mean the next phase has completed. Overall Ready appears
only after successful completion. Failed or canceled work must not show Ready;
retry resets the progress state. Existing image orientation, tile data, wavelengths,
calibration, GPS mapping and continuum algorithms are retained.

## Packager 1.6.0 cancellation

Cancel operation stops at the next safe progress checkpoint. An opaque library
call may finish first. Cancellation is disabled during final publication or PNG
commit. Package staging is cleaned on cancellation and existing packages are kept.
Closing a busy window requests cancellation where supported; close again after it
stops. The in-app Quick tour follows the revised desktop controls.
