# RGB Tool

RGB Tool 2.1.0 lets you mix, sample and save colors on your device. The app does not send images, color codes or the names you give your colors to Kapp Studio or third-party analytics services.

## Picking a color

You can adjust red, green, blue and opacity or enter a hexadecimal code. The app opens the system picker only when you choose Pick from image. You can cancel and keep adjusting colors manually.

Android and iOS use a system picker to access the image you select. The app does not ask for full photo library, camera or location access. The selected file may contain metadata. The app decodes it locally for display and color sampling without extracting location information. Your system or photo provider may download a cloud-based image.

## Temporary copies

On Android, the picker may create a temporary copy in private storage. After decoding, the app tries to remove the copy if it can identify it. An interrupted selection may leave temporary files or paths until the system clears them or you remove app data. The app does not resume an interrupted selection on launch.

On iOS, the app reads a temporary file provided by the system and does not save a permanent copy. Neither platform modifies the original. Leaving the sampling screen releases the displayed image from memory and keeps the current color code on the main screen.

## Favorite colors

Version 2.0.3 has no favorites list. In version 2.1.0, you can save up to 100 colors on your device. Neither version automatically records a history of the colors you pick.

When you choose to save a favorite, the app stores its name and eight-digit ARGB color code, including opacity, in local preferences for later use. If you picked the color from an image, the favorite does not include the image, its filename or the pixel coordinates.

Adjusting a color after you apply a favorite leaves the saved color unchanged. You can update its color code or rename it. Each favorite stays on the device until you confirm its deletion or remove the app’s local data.

## Color codes and the clipboard

When you choose Copy, the app places only the color code on the system clipboard. The system manages clipboard contents and cross-device syncing. Deleting a favorite or removing the app does not clear copied data.
