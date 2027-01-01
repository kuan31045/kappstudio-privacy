# RGB Tool

This page covers RGB Tool 2.0.1. Earlier versions may handle data differently. The app mixes and samples colors on your device. It does not send images or color codes to Kapp Studio or third-party analytics services.

## Picking a color

You can adjust red, green, blue and opacity or enter a hexadecimal code. The app opens the system picker only when you choose Pick from image. You can cancel and keep adjusting colors manually.

Android and iOS use a system picker to access the image you select. The app does not ask for full photo library, camera or location access. The selected file may contain metadata. The app decodes it locally for display and color sampling without extracting location information. Your system or photo provider may download a cloud-based image.

## Temporary copies

On Android, the picker may create a temporary copy in private storage. After decoding, the app tries to remove the copy if it can identify it. An interrupted selection may leave temporary files or paths until the system clears them or you remove app data. The app does not resume an interrupted selection on launch.

On iOS, the app reads a temporary file provided by the system and does not save a permanent copy. Neither platform modifies the original. Leaving the sampling screen releases the displayed image from memory and keeps the current color code on the main screen.

## Color codes and the clipboard

The app keeps no color history. When you choose Copy, it places only the color code on the system clipboard. The system manages clipboard contents and cross-device syncing. Removing the app does not clear copied data.
