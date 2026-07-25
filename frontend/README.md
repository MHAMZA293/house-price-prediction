<<<<<<< HEAD
# Frontend - House Price Predictor

A Flutter application that provides a user-friendly interface for predicting house prices using a Machine Learning model served through a Flask REST API.

Users can enter property details such as area, bedrooms, bathrooms, parking, and furnishing status. The application sends the input to the backend API and displays the predicted house price.

---

# Features

- Material Design 3 user interface
- Responsive Flutter application
- REST API integration
- Real-time house price prediction
- Form validation
- Cross-platform support
- Supports Android, iOS, Windows, macOS, Linux, and Web

---

# Technology Stack

- Flutter
- Dart
- Material Design 3
- HTTP Package
- Flask REST API

---

# Project Structure

```text
frontend/
│
├── lib/
│   ├── main.dart          # Flutter user interface
│   └── api_service.dart   # REST API client
│
├── pubspec.yaml
└── README.md
```

---

# Prerequisites

Before running the project, make sure you have installed:

- Flutter SDK
- Dart SDK
- Android Studio or Visual Studio Code
- A running backend API

Check your Flutter installation.

```bash
flutter doctor
```

---

# Setup

Clone the repository.

```bash
git clone <repository-url>
```

Move to the frontend directory.

```bash
cd frontend
```

Generate the Flutter platform folders.

```bash
flutter create .
```

Install project dependencies.

```bash
flutter pub get
```

---

# Configure the Backend API

The application reads the backend URL using the `API_BASE_URL` environment variable.

## Android Emulator

```bash
flutter run --dart-define=API_BASE_URL=http://10.0.2.2:5000
```

## iOS Simulator

```bash
flutter run --dart-define=API_BASE_URL=http://127.0.0.1:5000
```

## Windows, macOS, Linux, and Flutter Web

```bash
flutter run --dart-define=API_BASE_URL=http://127.0.0.1:5000
```

## Production Deployment

```bash
flutter run --dart-define=API_BASE_URL=https://your-api.onrender.com
```

The same flag can be used when building release versions.

---

# Android Configuration

When testing against a local HTTP backend, enable cleartext traffic by adding the following attribute inside the `<application>` tag of:

```text
android/app/src/main/AndroidManifest.xml
```
=======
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
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e

```xml
<application
    android:usesCleartextTraffic="true"
    ...>
```
<<<<<<< HEAD

This setting is only required for local HTTP testing.

Remove it when using an HTTPS backend in production.

---

# Running the Application

```bash
flutter pub get

flutter run \
--dart-define=API_BASE_URL=http://10.0.2.2:5000
```

---

# Build

## Android APK

```bash
flutter build apk --release \
--dart-define=API_BASE_URL=https://your-api.onrender.com
```

Output

```text
build/app/outputs/flutter-apk/app-release.apk
```

---

# Supported Platforms

- Android
- iOS
- Windows
- macOS
- Linux
- Web

---

# Backend Integration

The application communicates with the following REST endpoints.

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/health` | Check backend status |
| GET | `/metadata` | Retrieve model information |
| POST | `/predict` | Predict house price |

---

# Screenshots

You can add screenshots of the application here.

| Home Screen | Prediction Result |
|-------------|-------------------|
| *(Add Image)* | *(Add Image)* |

---

# Notes

- The Flutter application communicates with a Flask REST API.
- The backend is trained using the Kaggle Housing Prices Dataset.
- Configure the API URL using the `API_BASE_URL` environment variable.
- The application supports local development and cloud deployment.

---

# License

This project is licensed under the MIT License.

---

# Author

**Muhammad Hamza**

BS Computer Science (Honors)

UET Mardan

GitHub: https://github.com/MHAMZA293
=======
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
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e
