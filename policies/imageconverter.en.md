# Image Converter

Image Converter processes images on your Android or iOS device. Kapp Studio does not receive your photos, file names or format choices. The app does not use third-party analytics or tracking services.

## Choosing and converting images

Use the system picker to choose up to 20 still images or cancel. The app only needs the images you select. It does not request access to your whole photo library. Your system or photo service may download files stored only in the cloud.

The app temporarily copies the selected files and reads their pixels, dimensions, orientation and format to create JPG, PNG, WebP or HEIC copies on your device. The available output formats depend on your device’s encoding capabilities. The working files may contain the original time, location or camera details. Removing an image from the list may leave a temporary copy on the device.

Your originals stay unchanged. JPG and HEIC replace transparent areas with white. PNG and WebP can preserve transparency. The app does not copy the original EXIF fields to the converted image. Faces, visible text and landmarks remain in the image.

The app uses a generated test image to check HEIC encoding support without using your photos. Android uses AndroidX HeifWriter for HEIC output and deletes the test file from the app’s private cache after the check. iOS checks HEIC support in memory and uses libwebp to encode WebP. These operations run on your device and do not send images to the library providers.

## Saving and sharing

You choose whether to save or share the output images. The app supplies only the exported images to the share sheet.

On Android 10 or later, choosing to save adds the output images to Pictures. On Android 9 or earlier, you select a folder with the system picker. The app does not request ongoing access to that folder.

On iOS, the app requests permission to add images to Photos only when you choose to save and permission is needed. If you decline, you can still export images and use the share sheet. You can change the permission in Settings.

When you share, Android gives the app you choose temporary read access to the output images. On iOS, the system share sheet provides the files to your chosen app or service.

## Temporary files, backups and deletion

Android keeps working copies and results in the app’s private cache. After the process ends, the next launch clears previous input copies. Results may stay in the cache without a fixed deletion date. Clear the app’s cache or storage in Settings or uninstall the app to remove them.

On iOS, the app stores both working copies and results in its private temporary directory and clears them on the next launch after the process ends. Delete App removes the app and its local data. Offload App keeps documents and data.

The system excludes these temporary files from automatic backups and may clear them at any time. Photos, cloud storage and other recipients may sync or back up saved or shared images under their own settings. Uninstalling Image Converter does not remove those copies. Manage them separately in each location.

## More Apps (from version 1.2.0)

The app checks for updates to Kapp Studio’s public app list only when you open the ⋯ menu on the home screen. This feature does not send your images, file names or format choices.
