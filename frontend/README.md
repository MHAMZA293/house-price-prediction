# Frontend - House Price Predictor (Flutter)

A Material Design Flutter app that collects house features and calls the
Flask ML API to predict a price.

## Project structure
```
frontend/
  lib/
    main.dart         # UI - form + result display
    api_service.dart  # HTTP client for the Flask API
  pubspec.yaml
```

This is only the `lib/` source + `pubspec.yaml` (the parts that matter for
review/deployment). To actually run it, generate the platform scaffolding
once with the Flutter SDK:

```bash
cd frontend
flutter create . --org com.yourname --project-name house_price_predictor
flutter pub get
```
That will add the `android/`, `ios/`, `web/`, etc. folders around the
existing `lib/` and `pubspec.yaml` without overwriting them.

## Configure the API URL
Open `lib/api_service.dart` and check `ApiConfig.baseUrl`, or pass it at
build/run time (recommended — no code edits needed):

```bash
# Local backend, Android emulator
flutter run --dart-define=API_BASE_URL=http://10.0.2.2:5000

# Local backend, iOS simulator / desktop / web
flutter run --dart-define=API_BASE_URL=http://127.0.0.1:5000

# Deployed backend (Render/Railway/etc.)
flutter run --dart-define=API_BASE_URL=https://your-api.onrender.com
```

Use the same `--dart-define` flag with `flutter build apk`, `flutter build
ios`, etc.

## Android: allow cleartext HTTP (local testing only)
If you test against a local `http://` backend (not `https://`) on a real
Android device or emulator, add this to
`android/app/src/main/AndroidManifest.xml` inside the `<application>` tag:

```xml
<application
    android:usesCleartextTraffic="true"
    ...>
```
Not needed once you point the app at an `https://` deployed API — remove it
before shipping to the Play Store.

## Run it
```bash
flutter pub get
flutter run --dart-define=API_BASE_URL=http://10.0.2.2:5000
```

## Build a release APK
```bash
flutter build apk --release --dart-define=API_BASE_URL=https://your-api.onrender.com
# output: build/app/outputs/flutter-apk/app-release.apk
```
