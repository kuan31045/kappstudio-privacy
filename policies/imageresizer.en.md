# Image Resizer

Image Resizer changes image dimensions on your Android or iOS device. It does not send images, file names or resize settings to Kapp Studio and does not use third-party analytics.

## Selecting and resizing images

You can choose up to 20 images with the system picker or cancel. The app does not ask for access to your entire photo library. Your system or photo service may need to download an image stored only in the cloud.

The app makes temporary copies on your device to show previews, read dimensions and resize images by a percentage or pixel size. These copies may include the original capture date, location or other metadata. Removing an image from the list may leave its temporary copy on the device.

The app creates a new JPG with white in place of transparent areas. Your original stays unchanged. The app does not copy the original EXIF data, such as GPS coordinates, into the JPG. People, text and other visible details may still appear in the result.

## Saving and sharing

You can save or share the resized JPGs together. If an image fails to resize, the app does not share the original in its place.

On Android 10 or later, choosing to save adds the JPGs to Pictures. On Android 9 or earlier, you select a folder with the system picker. The app does not request ongoing access to that folder.

On iOS, the app requests permission to add images to Photos only when you choose to save and permission is needed. If you decline, you can still resize and share images. You can change the permission in Settings.

When you share, Android gives the app you choose temporary read access to the JPGs. On iOS, the system share sheet provides the files to your chosen app or service.

## Temporary files, backups and deletion

Android keeps working copies and results in the app’s private cache. After the process ends, the next launch clears previous input copies. Results may stay in the cache without a fixed deletion date. Clear the app’s cache or storage in Settings or uninstall the app to remove them.

On iOS, the app stores both working copies and results in its private temporary directory and clears them on the next launch after the process ends. Delete App removes the app and its local data. Offload App keeps documents and data.

The system excludes these temporary files from automatic backups and may clear them at any time. Photos, cloud storage and other recipients may sync or back up saved or shared images under their own settings. Uninstalling Image Resizer does not remove those copies. Manage them separately in each location.

## Built-in list before version 1.2.0 (Android)

In earlier Android releases of Image Resizer with a built-in list, choosing More Apps from the ⋯ menu on the home screen shows the icons, names and descriptions of Image Compressor, Image to PDF and PDF Compressor. This information comes with the app. Image Resizer does not request a list of installed apps. The corresponding iOS versions did not include this list.

Image Resizer passes the selected app’s ID to Android only when you tap an entry. Android uses the ID to open the official app. If it is not installed, Android opens its Google Play listing. If the Google Play Store app is unavailable, an external browser can open the same listing. The link contains the selected app’s ID.

This feature does not send your images, file names or resize settings. It does not track your selection, use an advertising SDK or request additional permissions.

## More Apps (from version 1.2.0)

The app checks for updates to Kapp Studio’s public app list only when you open the ⋯ menu on the home screen. This feature does not send your images, file names or resize settings.
