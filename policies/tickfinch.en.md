# Tickfinch

Tickfinch works offline. It calculates your tempo from taps on the screen and generates the clicks on your device. It does not use the microphone or record audio.

## Tap tempo and settings

Tap tempo uses the time between taps to calculate beats per minute (BPM). Tickfinch keeps recent tap times in memory only. It saves your tempo, time signature, subdivisions, sound and which beats you accent or mute. In versions with a speaker control, Tickfinch saves the metronome volume on this device. All presets share this setting. It does not change your device volume or the volume of other apps.

You can save your current metronome settings as a named preset. Tickfinch stores up to 50 presets. Adjusting the metronome only changes a saved preset if you choose Update. You can also rename or delete individual presets.

Tickfinch follows your device’s appearance by default. If you turn Dark mode on or off, Tickfinch saves your choice on the device.

Tickfinch keeps no practice history and does not send taps, settings, preset names or playback activity to Kapp Studio or other companies. It has no advertising or analytics SDKs. When you choose Privacy Policy, the app opens this page in your browser without including your settings or preset names in the link.

## Android Quick Settings

Starting in version 1.5.0, you can add Tickfinch to Android Quick Settings. Tapping the tile opens the app without starting the metronome. You can remove it in the system Quick Settings panel.

On Android 13 and later, Tickfinch requests a tile only when you select “Add to Quick Settings” in the app menu. To show the tile status, Tickfinch remembers whether Android reported that the tile was added or removed. It stores this setting privately on your device with no fixed expiry date. It does not send the status to Kapp Studio and excludes it from Android cloud backups and device transfers. Clearing the app’s storage or uninstalling it deletes this local setting.

## Background playback

Starting with version 1.1.5, Tickfinch can play alongside music from other apps. The operating system mixes the audio. Tickfinch does not read the music or your listening history. On Android, when you start the beat and while it plays, Tickfinch checks the system audio mode to stop the beat if it detects ringing or a call. It does not request phone permissions, access phone numbers or call logs, or store or send the audio mode.

When you start the metronome, the beat can continue while you use another app or lock the screen. Muting a beat silences that beat and its subdivisions while the metronome keeps time. Tap Stop or swipe Tickfinch away in the app switcher to end playback.

While the metronome is stopped and Tickfinch is in the foreground, Android plays silent audio to reduce the delay before the first beat. This can use extra battery. iOS prepares the audio engine and click sounds. When the metronome is stopped, switching apps, locking the screen or dismissing Tickfinch ends this preparation. It resumes when you return to the app. This does not use the microphone or record audio.

On Android, Tickfinch runs a media playback foreground service while the metronome is running. Android can show media controls in the notification area and on the lock screen. People nearby may see the playback information. You can use the notification to return to Tickfinch or stop playback. Stopping the metronome ends the service and removes its notification.

On iOS, Tickfinch uses the system’s audio playback session to keep time in the background. It does not need notification permission to play the clicks.

## Storage, backup and deletion

Tickfinch saves your current settings, presets and preset names in the app’s private storage on your device with no fixed expiry date. The app does not sync this data across devices.

On Android, Tickfinch opts out of automatic cloud backup. Some devices may still transfer this data directly to a new device. To remove all local settings and presets, clear Tickfinch’s storage in Android Settings or uninstall the app. Clearing the cache alone keeps this data.

On iOS, device backups may include your settings and presets. Choose Delete App to remove this data from your device. Offload App keeps it. Manage backups separately, as restoring one may bring back older settings and presets.

## More Apps (from version 1.6.0)

The app checks for updates to Kapp Studio’s public app list only when you open the ⋯ menu on the home screen. This feature does not send your tap times, metronome settings, preset names or playback status.
