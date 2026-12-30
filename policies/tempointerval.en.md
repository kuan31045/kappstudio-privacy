# Tempo Interval

Tempo Interval saves three timer presets and your last selection on your device. It does not keep a workout history.

## Timing, voice cues and beeps

Tempo Interval uses your work duration, rest duration and round count to calculate the countdown and phase changes. The app tracks your current progress and sound setting in memory. With sound on, work or rest intervals of 1 to 5 seconds start with a single beep. For intervals of 6 seconds or more, the app tries to play a voice cue at the start and beeps with 3, 2 and 1 seconds left whether or not the voice plays. The app announces the end of the workout even after countdown beeps. If the completion announcement fails, the app beeps once only if the final interval had no countdown beeps.

The app selects an offline voice on your device based on the system language. Both Chinese language settings use Mandarin. Other supported voices are English, Japanese and Korean. All other languages use English. The app speaks only preset phrases for the start of a numbered round, rest and the end of the workout. It does not use the microphone or record audio.

The app does not read heart rate, steps or other health records. It does not send settings or workout information to the developer, advertisers or other fitness services.

## Android speech engine, background timing and notifications

When you open Tempo Interval, it connects to your device’s default text-to-speech engine and prepares a voice for the system language. It selects only voices the engine reports as installed and available offline. To play a cue, the app gives the engine the phrase, voice settings and a temporary identifier for that playback request. The app does not request voice downloads or save a copy of the synthesized speech. The engine manages its own data and cache.

When you start or resume a workout, Tempo Interval starts a foreground service so the timer and optional sound cues can continue when you switch apps or lock the screen. While the timer is running with the screen off, the app temporarily keeps the processor awake. Pausing, stopping or finishing the workout removes the timer notification. The app may briefly keep the processor awake to play the completion cue, then releases these resources.

On Android 13 or later, the app requests notification permission when you first start a workout if permission is still needed. If you allow notifications, the status bar icon can show the phase and seconds left. The notification drawer and lock screen can show the countdown, work or rest phase and round. Tap the notification to return to the app. If you decline, the timer and any enabled cues still work.

## iOS voice files, local notifications and Live Activities

The app uses Apple’s system voices to generate speech on your device. When you use sound cues in a workout, the app requests permission for notifications and sounds. If allowed, it temporarily saves voice files for that workout’s notifications in the app’s private Library/Sounds folder and marks them for exclusion from backups. The app removes these files when you pause, mute cues or stop, or when the workout ends in the foreground. If the workout ends in the background or iOS suspends or terminates the app, files may remain until you return to the app or launch it again.

Each time the app moves to the background with cues on and notifications and sounds allowed, it schedules up to 64 local notifications in chronological order. A spoken start uses one notification. The three countdown beeps play from a single sound file and use one more notification. A short interval’s start cue and the workout completion cue each count as one. iOS handles the alert time, phase, round and sound file name on your device. If you decline notifications, the timer still works, but background alerts and their sounds are unavailable.

On supported devices with Live Activities enabled, the app gives iOS the phase, round information and end times for the phase and workout. This lets iOS display progress on the Lock Screen and, on supported models, in the Dynamic Island. If iOS suspends the app and the next phase cannot update, the display switches to the total time left. On iOS 16.1 it shows the total countdown as soon as the app moves to the background. Updates happen on your device without remote push notifications.

Returning to the foreground or muting cues cancels pending timer notifications and clears delivered ones. When you pause, stop or finish a workout in the foreground, the app clears these notifications and ends the Live Activity. If the workout ends in the background or iOS suspends or terminates the app, notifications and Live Activities may remain until the system removes them or you return to the app.

## Display and sound choices

People nearby may see workout information on your lock screen or hear the current round and phase. You can manage notifications, lock screen previews and supported Live Activities in system settings. The speaker button in the app mutes both voice cues and beeps. Your device, volume, Focus or Do Not Disturb mode and power settings may affect notifications and sounds.

## Storage and backup

When you edit a preset or switch to another one, Tempo Interval saves all three presets and your last selection in the app’s private storage for the next time you open it. On Android, the app also remembers whether it has requested notification permission to avoid asking repeatedly. Depending on your device and system settings, Android or iOS may back up, restore or transfer these preferences.

## Changes and deletion

Presets have no fixed expiry date. Editing a preset replaces its previous values. To remove all local settings on Android, clear Tempo Interval’s storage in Settings or uninstall the app. Clearing only the cache keeps your presets. On iOS, choose Delete App to remove local settings. Offload App keeps them.

Manage system backups separately, as restoring one may bring back older settings.
