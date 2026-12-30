# Tempo Interval

Tempo Interval saves three timer presets and your last selection on your device. It does not keep a workout history.

## Timing, voice cues and beeps

Tempo Interval uses your work and rest durations (10–999 seconds each) and round count (1–99 rounds) to calculate the countdown and phase changes. The app tracks your current progress and sound setting in memory. With sound on, the app announces the start of each work and rest interval and the end of the workout. If a voice cue can’t play, the app skips it. Whether or not the voice plays, the timer beeps with 3, 2 and 1 seconds left. The beeps are low during work and high during rest.

The app selects an offline voice on your device based on the system language. Both Chinese language settings use Mandarin. Other supported voices are English, Japanese and Korean. All other languages use English. The app speaks only preset phrases for the start of a numbered round, rest and the end of the workout. It does not use the microphone or record audio.

The app does not read heart rate, steps or other health records. It does not send settings or workout information to the developer, advertisers or other fitness services.

## Android speech engine, background timing and notifications

When you open Tempo Interval, it connects to your device’s default text-to-speech engine and prepares a voice for the system language. It selects only voices the engine reports as installed and available offline. To play a cue, the app gives the engine the phrase, voice settings and a temporary identifier for that playback request. The app does not request voice downloads or save a copy of the synthesized speech. The engine manages its own data and cache.

Tempo Interval starts its foreground timer service only when you start or resume a workout. The countdown and any enabled cues continue when you switch apps or lock the screen. During a workout, the app checks on your device whether the screen is on to adjust notification updates and power use. When the screen is off, the app temporarily keeps the processor awake so it can play cues on time. It does not log screen activity or read the contents of other apps.

Pausing or stopping ends the timer service, removes the timer notification and releases the processor wake lock. When you pause, the app keeps your progress only in memory so you can resume. At the end of a workout, the app removes the notification and ends foreground operation. If the completion announcement is enabled, the app briefly keeps the speech engine and processor available until playback ends, fails or times out.

On Android 13 or later, the app requests notification permission when you first start a workout if permission is still needed. If you allow notifications, the status bar icon can show the phase and seconds left. The notification drawer and lock screen can show the countdown, work or rest phase and round. Tap the notification to return to the app. If you decline, the timer and any enabled cues still work.

## iOS voice files, local notifications and Live Activities

The app uses Apple’s system voices to generate speech on your device. When you use sound cues in a workout, the app requests permission for notifications and sounds. If allowed, it temporarily saves voice files for that workout’s notifications in the app’s private Library/Sounds folder and marks them for exclusion from backups. The app removes these files when you pause, mute cues or stop, or when the workout ends in the foreground. If the workout ends in the background or iOS suspends or terminates the app, files may remain until you return to the app or launch it again.

Each time the app moves to the background with cues on and notifications and sounds allowed, it schedules up to 64 local notifications in chronological order. Each spoken cue, including the completion announcement, uses one notification. The three countdown beeps play from one sound file and use a single notification. iOS handles the alert time, phase, round and sound file name on your device. If you decline notifications, the timer still works, but background alerts and their sounds are unavailable.

On supported devices with Live Activities enabled, the app gives iOS the phase, round information and end times for the phase and workout. This lets iOS display progress on the Lock Screen and, on supported models, in the Dynamic Island. If iOS suspends the app and the next phase cannot update, the display switches to the total time left. On iOS 16.1 it shows the total countdown as soon as the app moves to the background. Updates happen on your device without remote push notifications.

Returning to the foreground or muting cues cancels pending timer notifications and clears delivered ones. When you pause, stop or finish a workout in the foreground, the app clears these notifications and ends the Live Activity. If the workout ends in the background or iOS suspends or terminates the app, notifications and Live Activities may remain until the system removes them or you return to the app.

## Display and sound choices

People nearby may see workout information on your lock screen or hear the current round and phase. You can manage notifications, lock screen previews and supported Live Activities in system settings. The speaker button in the app mutes both voice cues and beeps. Your device, volume, Focus or Do Not Disturb mode and power settings may affect notifications and sounds.

## Storage and backup

If a saved preset from an earlier version contains a work or rest duration of 1 to 9 seconds, the app updates just that duration to 10 seconds on your device. It keeps your other settings and last selection.

When you edit a preset or switch to another one, Tempo Interval saves all three presets and your last selection in the app’s private storage for the next time you open it. On Android, the app also remembers whether it has requested notification permission to avoid asking repeatedly. Depending on your device and system settings, Android or iOS may back up, restore or transfer these preferences.

## Changes and deletion

Presets have no fixed expiry date. Editing a preset replaces its previous values. To remove all local settings on Android, clear Tempo Interval’s storage in Settings or uninstall the app. Clearing only the cache keeps your presets. On iOS, choose Delete App to remove local settings. Offload App keeps them.

Manage system backups separately, as restoring one may bring back older settings.
