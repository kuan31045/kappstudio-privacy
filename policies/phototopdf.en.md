# Image to PDF

On Android and iOS, Image to PDF processes images, scanned pages and PDFs on your device. The app does not send these files to the developer. Only the Android version uses Google ML Kit to scan documents. ML Kit sends usage and performance metrics to Google.

## Selecting images and scanning documents

When you tap Select Images, the app makes local copies of the images you choose through the system picker. Your photo service may need to download images stored only in the cloud. The copies may include image metadata.

On Android, the copies may also retain the original file names. If selection is interrupted, the picker may keep file paths or error information to recover the operation.

On Android, when you tap Scan Documents, Google Play services handles camera access and provides the document scanner. The first scan may require an internet connection to download components.

On supported iPhones and iPads, the app requests camera access only when you tap Scan Documents. If you allow access, the app opens Apple’s VisionKit scanner. You can change camera access in Settings. You can still select images to create a PDF if you decline camera access.

On both platforms, the app receives the scanned pages you confirm. You can reorder, rotate, crop and preview them to create your PDF.

## How Google ML Kit handles data (Android only)

According to [ML Kit’s terms and privacy information](https://developers.google.com/ml-kit/terms), ML Kit processes scan images and results on the device and does not send that content to Google servers.

ML Kit sends usage and performance metrics to Google over HTTPS to measure usage, diagnose problems, maintain and improve the service, and detect abuse. Depending on the component and version, these may include the device model, operating system and app versions, device or installation identifiers, image format and dimensions, processing time, feature events and error codes.

See [Google’s ML Kit data disclosure](https://developers.google.com/ml-kit/android-data-disclosure) and [Google’s Privacy Policy](https://policies.google.com/privacy?hl=en) for details about how Google handles and retains this information. Deleting local files does not recall metrics already sent.

## Saving and sharing

When you tap Save PDF, the app saves a copy to the location you select in the system file picker. Tapping Share PDF opens the system share sheet. On Android, the receiving app gets permission to read the PDF. On iOS, the system provides the PDF to the app or service you choose.

A cloud storage provider or receiving app may upload, sync, keep or forward a copy under its own settings and policies.

## Temporary files, retention and deletion

The app stores copies of selected images, scanned pages and generated PDFs in its private cache on Android or its temporary folder on iOS. The app does not back up these temporary files to the cloud. The system may clear them at any time. There is no fixed retention period. Removing a page from a document leaves your original image untouched and does not immediately delete the temporary copy.

Save any PDFs you want to keep first. On Android, you can clear the cache for Image to PDF in Settings. Clearing app storage or uninstalling the app also removes local app data. On iPhone or iPad, choose Delete App to remove the app and its local data. Offload App keeps documents and data.

Manage any copies you saved, synced, backed up or shared separately in their respective locations or receiving services.

## Built-in list before version 1.4.0 (Android)

In earlier Android releases of Image to PDF with a built-in list, choosing More Apps from the ⋯ menu on the home screen shows the icons, names and descriptions of PDF Compressor, Image Resizer and Image Compressor. This information comes with the app. Image to PDF does not request a list of installed apps. The corresponding iOS versions did not include this list.

Image to PDF passes the selected app’s ID to Android only when you tap an entry. Android uses the ID to open the official app. If it is not installed, Android opens its Google Play listing. If the Google Play Store app is unavailable, an external browser can open the same listing. The link contains the selected app’s ID.

This feature does not send your images, scanned pages, PDFs, file names or settings. It does not track your selection, use an advertising SDK or request additional permissions.

## More Apps (from version 1.4.0)

The app checks for updates to Kapp Studio’s public app list only when you open the ⋯ menu on the home screen. This feature does not send your images, scanned pages, file names or PDFs.
