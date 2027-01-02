# Image Compressor

Image Compressor processes images on your Android or iOS device. The app does not send images, file names or compression settings to Kapp Studio. It does not use analytics services.

## Selecting and compressing images

Choose one or more images with the system picker, or cancel. Version 1.1.0 and later allow up to 20 images per batch. Version 1.0.x allows up to 10. The app does not ask for access to your entire photo library. If the image is only available in the cloud, your device or photo service may need to download it first.

The app makes a temporary copy of each selected image on your device. It uses the copy to show a preview, read the file size and dimensions, and compress the image to your chosen size or percentage reduction. This copy may include metadata such as the time and location where the photo was taken. Removing an image from the list leaves your original intact and may leave the temporary copy in place.

The app creates a new JPG with a white background in place of transparent areas. It does not copy the original EXIF data, such as GPS coordinates, into the JPG. Your original stays unchanged. Text, faces and other personal information visible in the image remain visible in the compressed copy.

## Saving and sharing

You can save or share the compressed JPGs together. If compression fails for an image, the app leaves it out of the batch and does not send the original.

On Android 10 or later, the app saves the JPGs to your device’s Pictures folder. On Android 9 or earlier, you choose a folder in the system picker. The app does not request ongoing access to that folder.

On iOS, the app requests permission to add images to Photos only when you choose to save and permission is needed. If you decline, the app cannot save directly to Photos. You can still compress and share images, and you can change the permission in Settings.

Choosing to share opens the system share sheet. Android grants the app you select temporary read access to the compressed JPGs. On iOS, the system provides the compressed JPGs to the app or service you choose.

## Temporary files, backups and deletion

On Android, the app stores copies of selected images and compressed JPGs in its private cache. When the app restarts after a full exit, it clears previous copies of the selected images. Compressed images may remain in the cache without a fixed deletion schedule. You can clear the app’s cache or storage in Settings or uninstall the app.

On iOS, the app stores copies of selected images and compressed JPGs in its private temporary folder. It clears both when it restarts after a full exit. On iPhone or iPad, choose Delete App to remove the app and its local data. Offload App keeps documents and data.

The system excludes these temporary files from automatic backups and may clear them at any time. Save any results you want to keep. Photo libraries, cloud storage providers and apps you share with may sync, back up or keep copies under their own settings and policies. Deleting Image Compressor does not remove those copies. Manage them separately in the relevant locations or services.

## Built-in list before version 1.3.0 (Android)

In earlier Android releases of Image Compressor with a built-in list, choosing More Apps from the ⋯ menu on the home screen shows the icons, names and descriptions of Image Resizer, Image to PDF and PDF Compressor. This information comes with the app. Image Compressor does not request a list of installed apps. The corresponding iOS versions did not include this list.

Image Compressor passes the selected app’s ID to Android only when you tap an entry. Android uses the ID to open the official app. If it is not installed, Android opens its Google Play listing. If the Google Play Store app is unavailable, an external browser can open the same listing. The link contains the selected app’s ID.

This feature does not send your images, file names or compression settings. It does not track your selection, use an advertising SDK or request additional permissions.

## More Apps (from version 1.3.0)

The app checks for updates to Kapp Studio’s public app list only when you open the ⋯ menu on the home screen. This feature does not send your images, file names or compression settings.
