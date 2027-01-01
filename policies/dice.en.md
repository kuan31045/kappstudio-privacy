# Dice

This page covers Dice 2.0.1. Earlier versions may handle data differently. The app generates rolls on your device and does not send results to Kapp Studio or third-party analytics services.

## Rolling and totals

The app uses your selected number of dice to generate random values locally and display the total. Changing the quantity or rolling again updates the screen. These values last only for the current session. The app does not save a roll history.

## Display, animation and sound

The app uses a fixed light appearance. It does not read or save a theme preference. The dice animation plays on your device using Lottie and an animation file bundled with the app.

On Android and iOS, the app uses audioplayers to play a short sound included with the app. The player may cache a copy of that sound on your device for playback. The copy contains only the bundled sound. The system can clear the cache, and removing local app data also removes the copy.

The app does not record audio or request access to your microphone, camera, photos or location. Rolling dice, displaying the animation and playing the sound all work offline.
