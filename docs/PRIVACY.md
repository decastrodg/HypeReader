# HypeReader Mobile Privacy Policy

**Updated 2026.** This policy covers Android 1.5.3 to 1.9.1 and iOS 1.3.3/1.3.4, including the updates submitted to their respective stores. Availability in each store depends on review and release. Earlier store builds provide the same local package/notes workflow but may not include coordinate entry or optional online link resolution. **Download a scene crop**, described below, is available from Android 1.9.0; iOS adds it in 1.5.0.


## About the app

HypeReader Mobile is an offline viewer for prepared hyperspectral and multispectral image packages. It lets you inspect images and spectra, use optional foreground location, keep image-linked field notes and, optionally, download a small crop of a public satellite or airborne scene. It is free, with no subscription, advertising or in-app purchases in this version. No HypeReader account is required; downloading from NASA sources needs your own free NASA Earthdata token.

The HypeReader project is maintained through the [decastrodg GitHub account](https://github.com/decastrodg). Questions about the app and this policy can be raised through [HypeReader support](https://github.com/decastrodg/HypeReader/issues).

## Files, spectra and notes

You choose the image packages and other files the app opens using the system file picker. The app reads their image, spectral, wavelength and location metadata to provide the viewer and analysis functions. It does not automatically upload those files to the developer or operate a developer-hosted cloud storage service.

Field notes are saved in the app's local storage. A note can contain a title and observation, point or box pixel bounds, timestamps, image-derived coordinates when available, and the selected analysis settings. A local fingerprint of the image package associates the notebook with the matching cube; it is not an advertising or device-tracking identifier.

## Optional location

The app requests permission to use location while you use it, after you enable its GPS function. Location is used to show your phone's position on the opened image when the package has usable geometry and covers that position. The app does not request background-location tracking.

When a usable recent fix is available while creating a note, that note can also save the phone's latitude, longitude, timestamp, reported accuracy and simulated-location flag. Phone location is separate from the coordinates of the point or box marked on the image.

You can turn GPS off inside the app or revoke permission in your device settings. Image viewing and spectral inspection do not require location permission. Turning location off does not erase coordinates already saved in notes or exports.

## Entered coordinates and optional Maps links

Coordinates and full supported Google Maps or Apple Maps pin links are interpreted locally. They do not enable phone GPS or supply georeferencing for an image. A transient target stays in the open viewer; saving a point note retains the entered target coordinate, image pixel and note text in the local notebook and any exports you choose.

Short Maps links need a separate, optional **Resolve short link online** action. The app explains this before the request. When selected, the shared URL and ordinary connection information, including your IP address, reach the selected provider's Maps redirect servers (Apple or Google), as identified in the app. A shared link can itself encode a place or identifier; only resolve a link you intend to send to that provider. HypeReader does not attach your phone GPS, image files, spectra or notes. Requests use HTTPS, bounded redirects to approved Maps hosts, and no app login, advertising identifier or app cookie jar. Resolving a link does not download map imagery. Copying coordinates instead allows this feature to work offline. Provider processing is governed by [Apple’s Privacy Policy](https://www.apple.com/legal/privacy/) or [Google’s Privacy Policy](https://policies.google.com/privacy), as applicable.

Store privacy declarations referring to other user-generated content cover the shared Maps link used in that optional online action. Local imagery, spectra, field-note text and phone GPS are not automatically sent with it.

## Optional scene download (online)

Apart from the optional **Resolve short link online** action above, **Download a scene crop** is the only function that uses the internet, and it runs only when you open it. When you press **Search scenes**, the latitude and longitude you typed (or the phone position you chose to insert with **Use my position**) and the selected source are sent to NASA's Common Metadata Repository (cmr.earthdata.nasa.gov) or, for Sentinel-2, to Earth Search (earth-search.aws.element84.com). Downloading a crop then requests byte ranges of the chosen public scene file from NASA Earthdata archives (and the Amazon Web Services storage they redirect to) or from the public Sentinel-2 storage on AWS. These providers receive ordinary connection information, including your IP address. The app does not send image files you opened, spectra, notes or saved GPS fixes.

NASA sources need a NASA Earthdata user token that you create on urs.earthdata.nasa.gov and paste into the app. The token is kept only in the device's secure storage (Android Keystore-protected storage; iOS Keychain, this device only), is sent only to NASA Earthdata hosts over HTTPS, and is never shown, logged, exported or sent to the developer. **Remove token** deletes it; deleting the app also removes it. NASA processes your Earthdata account and requests under the [NASA Web Privacy Policy](https://www.nasa.gov/privacy/); Earth Search and AWS process requests under their own terms.

The downloaded crop is converted on the phone into an ordinary package and saved in the app's local storage, where it stays until you delete it under **Downloaded scenes** or delete the app's data. After that it opens offline like any other package.

While its location map (**Pick on map…** and the small map preview) is on screen and the phone is online, the app requests satellite image tiles of the area being shown from NASA GIBS (gibs.earthdata.nasa.gov, NASA Blue Marble imagery). These requests reveal the map area you are looking at and ordinary connection information, including your IP address, to NASA; no token, account or other data is sent. Tiles are kept in the app's cache (at most 30 MB) so the map can be redrawn offline; the system may clear this cache at any time. Without a connection the map is drawn from offline Natural Earth data included in the app.

## Exports, file providers and backups

You control whether and where to export a spectrum/comparison CSV or a field-note CSV/JSON file. Exported notes can include observation text and precise image or phone coordinates. An export is written to the destination you select through the system interface; the app does not automatically send it to the project maintainers.

If you choose iCloud Drive or another file provider, that provider handles transfer and storage under its own settings and privacy terms. Operating-system backup or synchronization services may also retain app data according to your device settings. HypeReader does not control those services and cannot delete copies held in your backups or chosen destinations.

## Analytics, advertising and sharing

The supplied app has no advertising, third-party analytics or custom crash-reporting SDK, and does not use an advertising identifier or track activity across other apps or websites. It has no automatic transfer of your image files, spectra, notes or GPS fixes to the developer or a developer-selected third party. The project does not sell those data.

Apple may process downloads, platform analytics and diagnostic reports under its services and your system settings. GitHub processes visits and support submissions under its own privacy terms. These platform services are separate from the app's local analysis functions.

## Retention and deletion

Your local notebook remains until you delete its notes or delete the app's data. You can edit or delete saved notes inside HypeReader. Deleting the app removes its local notebook from that installation; offloading an app can preserve its data. Notes are not automatically written back into the source image package.

Deleting a note, turning off GPS or removing the app does not remove previously exported files, original packages, cloud-provider copies or device backups. Delete those separately through Files, the relevant provider or your backup settings. Keep a JSON export first if you want a transferable notebook backup.

## Support

If you choose to contact us through a GitHub issue, the issue text and any attachments are shared with GitHub and may be public. Provide only the information needed to explain the problem. Avoid posting confidential imagery, personal notes, precise locations or other sensitive information in a public issue. You can request a suitable contact method before sharing sensitive details.

The project uses support submissions to respond to questions and investigate problems. We do not receive your private local notebook or image packages unless you choose to share them.

## Changes

This policy describes the version and behavior stated above. If the submitted app changes its data practices, its policy and App Store privacy answers must be updated to match that version. The reviewed public policy will state its update date.
