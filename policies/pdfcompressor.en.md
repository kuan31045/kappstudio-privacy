# PDF Compressor

PDF Compressor processes files on your Android or iOS device. It does not send document contents, file names or size settings to Kapp Studio and does not use third-party analytics.

## Selecting and compressing documents

You can select PDFs with the system file picker or cancel. Each batch can include up to 10 files. Your system or file provider may download documents stored only in the cloud. The app does not require access to all files on your device.

The app makes temporary copies to read the file size, count pages and compress each PDF to the size limit you set. Copies may contain the original content and metadata. Removing an item from the list may leave a copy in temporary storage.

The app renders each page as an image in a new PDF. The result loses searchable text layers, active links, interactive forms and digital signature verification. Visible personal information can remain in the result. Annotations or boxes drawn over text may disappear and reveal what is underneath. Inspect the output before sharing it. Compression does not redact sensitive information. Keep the original document.

## Saving and sharing

The app exports only successfully compressed PDFs. Output names may include the original file name.

Starting with app version 1.0.1 on Android 10 or later, tapping Save creates copies in the PDF Compressor folder in Downloads (Download/PDF Compressor/). The app does not request access to your entire Downloads folder. You can view or delete these copies in your file manager.

On Android 9 or earlier, or with Android app version 1.0.0, you choose a folder using the system picker. The app reads file names and document identifiers in that folder to avoid overwriting existing files. It does not request ongoing access to the folder. On iOS, you choose where to save a copy through the system export interface.

When you share, Android gives the selected app temporary read access to the output. On iOS, the system share sheet gives the files to the app or service you select. If you choose a cloud destination or sharing service, that provider may transmit or store the files.

## Temporary files, backups and deletion

On Android, the app keeps input copies and results in its private cache. After the process ends, the next launch clears previous input copies. Results may remain in the cache without a fixed deletion date. You can clear the cache or app storage in Settings or uninstall the app.

On iOS, working copies and results are in the app’s private temporary directory. After the process ends, the next launch clears both. Delete App removes the app and its local data. Offload App keeps documents and data.

The system excludes these temporary files from automatic backups and may clear them at any time. File services and recipients may sync, back up or retain saved or shared copies under their own settings. Uninstalling PDF Compressor does not remove those copies. Manage them separately in each location.

## Built-in list before version 1.2.0 (Android)

In earlier Android releases of PDF Compressor with a built-in list, choosing More Apps from the ⋯ menu on the home screen shows the icons, names and descriptions of Image to PDF, Image Resizer and Image Compressor. This information comes with the app. PDF Compressor does not request a list of installed apps. The corresponding iOS versions did not include this list.

PDF Compressor passes the selected app’s ID to Android only when you tap an entry. Android uses the ID to open the official app. If it is not installed, Android opens its Google Play listing. If the Google Play Store app is unavailable, an external browser can open the same listing. The link contains the selected app’s ID.

This feature does not send your PDFs, file names or compression settings. It does not track your selection, use an advertising SDK or request additional permissions.

## More Apps (from version 1.2.0)

The app checks for updates to Kapp Studio’s public app list only when you open the ⋯ menu on the home screen. This feature does not send your PDFs, file names or compression settings.
