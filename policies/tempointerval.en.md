# Tempo Interval

Tempo Interval saves three timer presets and your last selection on your device. It does not keep a workout history.

## Timing and sound cues

Tempo Interval uses your work duration, rest duration and round count to calculate the countdown and phase changes. The app tracks your current progress and sound setting in memory. When cues are on, it plays a built-in tone once per second for the last three seconds of each phase. Shorter phases have one cue for each second available. The app does not use the microphone or record audio.

The app does not read heart rate, steps or other health records. It does not send settings or workout information to the developer, advertisers or other fitness services.

## Android background timing and notifications

When you start or resume a workout, Tempo Interval starts a foreground service so the timer and optional sound cues can continue when you switch apps or lock the screen. While the timer is running with the screen off, the app temporarily keeps the processor awake. Pausing, stopping or finishing the workout ends the service and removes the timer notification.

On Android 13 or later, the app requests notification permission when you first start a workout if permission is still needed. If you allow notifications, the status bar icon can show the phase and seconds left. The notification drawer and lock screen can show the countdown, work or rest phase and round. Tap the notification to return to the app. If you decline, the timer and any enabled cues still work.

## iOS local notifications and Live Activities

When you use sound cues in a workout, the app requests permission for notifications and sounds. With cues on and both permissions enabled, the app schedules one local notification per phase for up to the next 64 work or rest phases each time it moves to the background. iOS handles the alert time, phase, round, countdown and sound file name on your device. If you decline notifications, the timer still works, but background alerts and their sounds are unavailable.

On supported devices with Live Activities enabled, the app gives iOS the phase, round information and end times for the phase and workout. This lets iOS display progress on the Lock Screen and, on supported models, in the Dynamic Island. If iOS suspends the app and the next phase cannot update, the display switches to the total time left. On iOS 16.1 it shows the total countdown as soon as the app moves to the background. Updates happen on your device without remote push notifications.

Returning to the foreground or muting cues cancels pending timer notifications and clears delivered ones. When you pause or stop, or the app detects the end of a workout, it clears these notifications and ends the Live Activity. If iOS suspends or terminates the app, scheduled notifications or a Live Activity may remain until the system removes them or the app runs again.

## Display and sound choices

Others may see workout information on your lock screen. You can manage notifications, lock screen previews and supported Live Activities in system settings. You can mute cues in the app. Your device, volume, Focus or Do Not Disturb mode and power settings may affect notifications and sounds.

## Storage and backup

When you edit a preset or switch to another one, Tempo Interval saves all three presets and your last selection in the app’s private storage for the next time you open it. On Android, the app also remembers whether it has requested notification permission to avoid asking repeatedly. Depending on your device and system settings, Android or iOS may back up, restore or transfer these preferences.

## Changes and deletion

Presets have no fixed expiry date. Editing a preset replaces its previous values. To remove all local settings on Android, clear Tempo Interval’s storage in Settings or uninstall the app. Clearing only the cache keeps your presets. On iOS, choose Delete App to remove local settings. Offload App keeps them.

Manage system backups separately, as restoring one may bring back older settings.
