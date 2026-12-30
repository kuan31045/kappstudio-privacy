# Pocket Level

Pocket Level calculates tilt on your device in real time. It keeps no measurement history. The Android Quick Settings tile and the iOS Control Center button do not measure angles in the background.

## Sensors and orientation

While the measurement screen is active, Pocket Level uses three-axis accelerometer readings, sample times and screen orientation to calculate angles and deviations from the reference. It stops receiving sensor readings when the screen is hidden or the app is paused.

Readings and your custom reference stay in memory. The reference may remain when you switch apps. Tap Reset to level to clear it. Pocket Level does not send sensor readings, angles or reference values to the developer or advertisers.

## Quick Settings and Control Center

On Android 13 and later, the app remembers in private storage whether you added the tile so it can display the correct button state. The tile opens Pocket Level without reading the sensors itself. The app excludes this preference file from Android cloud backup and device transfers.

On iOS 18 and later, the Pocket Level button in Control Center opens the measurement screen. The button does not read sensors, and the app keeps no record of whether you added it. You can remove the button directly in Control Center.

## Retention and deletion

Measurements and the custom reference disappear when the app process ends.

The Android tile preference has no fixed expiry date. You can remove the tile in Quick Settings. The app updates its status when Android reports the removal. To remove local preferences, clear Pocket Level’s storage in Android Settings or uninstall the app.
