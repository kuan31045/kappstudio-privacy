# Train Schedule

This policy applies to version 1.0.9. The app connects to transport services for timetables and service updates. It saves your station choices and favorite routes on your device and sends the trip details needed for each query to those services.

## Stations and service alerts

When the app starts, it requests station and line information from Taiwan’s Ministry of Transportation and Communications through its Transport Data eXchange (TDX) platform. The app also checks TDX for Taiwan Railway service alerts when you open the app or return to the home screen from the background. These alert requests omit your selected stations. The app keeps alerts in memory only and does not use push notifications.

## Timetables and transfers

Depending on the request, the app sends station codes, travel dates or train numbers for schedules, fares, cancellations and live train information. If you enable “Accept Transfer”, the app also sends the Chinese names and codes of the departure and arrival stations and the travel date directly to the Taiwan Railway website for a full day of itineraries. When you open a transfer itinerary, the app checks each train’s status using the boarding date for that leg.

The app uses your selected time to scroll to nearby departures and filters results by train type on your device. It does not access your location, contacts or advertising ID.

## How the relay and cache work

Versions that use the relay send these TDX requests over HTTPS to a Kapp Studio service hosted on Cloudflare Workers. The service shares public transport data across identical requests and contacts TDX when it needs fresh data. Earlier test builds connect to TDX directly.

Cloudflare storage may hold public station and line lists, which are replaced on refresh. The relay caches other results in memory only. It reuses station, line and fare data for up to 4 hours, general timetables for 1 hour, daily timetables for 60 seconds, and alerts and live updates for 15 seconds. Kapp Studio does not link queries to personal or device identifiers or build a personal search history.

Depending on the connection, Cloudflare, TDX and the Taiwan Railway website may receive query parameters and connection information such as IP addresses. Each service handles and retains operational and security logs under its own policies. See the [Cloudflare Privacy Policy](https://www.cloudflare.com/privacypolicy/).

## Data on your device

The app saves your last station pair, your favorite routes and their order, and your appearance settings. It also caches station and line data. These records have no fixed expiration date. You can change stations, remove favorites or change the appearance. The app does not keep a list of past searches.

When you upgrade from an older Android version of the app, it reads the previous version’s local files to restore any missing favorites, last route and appearance settings. The original files remain on your device. Removing a favorite in this version does not erase those files.

## Sharing, calendars and your browser

If you choose to share a trip or add it to your calendar, the app sends the travel date, train types and numbers, stations and departure and arrival times to the system share sheet or calendar editor. You choose whom to share with or whether to save the event. The app does not read existing calendar events.

Android and iOS 17 or later open the system calendar editor directly. On iOS 15 and 16, the app requests calendar access when you use this feature. You can decline or revoke access in system settings and still look up trains. The receiving service or calendar manages shared copies and saved events. Deleting this app does not remove them.

When you choose “Privacy Policy”, the app opens this page in your system browser. The URL contains no station choices or trip details.

## Backups and deletion

On Android, clear the app’s storage in system settings or uninstall the app to remove local data, including files from the previous version. On iOS, choose Delete App. Offloading the app keeps its documents and data.

Depending on your device and account settings, Android and iOS may back up app data or restore it during recovery or device transfers. Removing local data may leave existing backups intact. You can manage backups in your device or cloud account settings.
