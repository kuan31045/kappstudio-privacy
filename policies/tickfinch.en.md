# Tickfinch

Tickfinch works offline. It calculates your tempo from taps on the screen and generates the clicks on your device. It does not use the microphone or record audio.

## Tap tempo and settings

Tap tempo uses the time between taps to calculate beats per minute (BPM). Tickfinch keeps recent tap times in memory only. It saves your tempo, time signature, subdivisions, sound and which beats you accent or mute.

Tickfinch follows your device’s appearance by default. If you turn Dark mode on or off, Tickfinch saves your choice on the device.

Tickfinch keeps no practice history and does not send taps, settings or playback activity to Kapp Studio or other companies. It has no advertising or analytics SDKs. When you choose Privacy Policy, the app opens this page in your browser without including your metronome settings in the link.

## Background playback

When you start the metronome, the beat can continue while you use another app or lock the screen. Muting a beat silences that beat and its subdivisions while the metronome keeps time. Tap Stop or swipe Tickfinch away in the app switcher to end playback.

On Android, Tickfinch runs a media playback foreground service while the metronome is running. Android can show media controls in the notification area and on the lock screen. People nearby may see the playback information. You can use the notification to return to Tickfinch or stop playback. Stopping the metronome ends the service and removes its notification.

On iOS, Tickfinch uses the system’s audio playback session to keep time in the background. It does not need notification permission to play the clicks.

## Storage, backup and deletion

Tickfinch saves settings in the app’s private storage with no fixed expiry date. Changing a setting replaces the previous value.

On Android, Tickfinch opts out of automatic cloud backup. Some devices may still transfer settings directly to a new device. To remove local settings, clear Tickfinch’s storage in Android Settings or uninstall the app. Clearing the cache alone keeps your settings.

On iOS, device backups may include these settings. Choose Delete App to remove local settings. Offload App keeps them. Manage backups separately, as restoring one may bring back older settings.
