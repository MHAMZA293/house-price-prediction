<div align="center">

# House Price Predictor

A Flutter application for predicting house prices using a Machine Learning model served through a Flask REST API.

[![Flutter](https://img.shields.io/badge/Flutter-3.x-02569B?logo=flutter&logoColor=white)](https://flutter.dev/)
[![Dart](https://img.shields.io/badge/Dart-3.x-0175C2?logo=dart&logoColor=white)](https://dart.dev/)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://python.org/)
[![Flask](https://img.shields.io/badge/Flask-REST_API-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-Machine_Learning-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

</div>

---

## Overview

House Price Predictor is a cross-platform Flutter application that predicts house prices using a Machine Learning model trained on the **Kaggle Housing Prices Dataset**.

The application allows users to enter property details such as:

- Area
- Bedrooms
- Bathrooms
- Stories
- Parking Spaces
- Furnishing Status
- Property Amenities

The entered data is sent to a Flask REST API, where the trained Machine Learning model predicts the estimated house price and returns the result to the application.

---

## Features

- Modern Material Design 3 interface
- Machine Learning based house price prediction
- Fast REST API communication
- Real-time prediction results
- Form validation
- Responsive UI
- Cross-platform support
- Clean and intuitive user experience

---

## Dataset

The Machine Learning model is trained using the **Housing Prices Dataset** from Kaggle.

**Dataset Link**

https://www.kaggle.com/datasets/yasserh/housing-prices-dataset

### Features Used

| Feature | Type |
|----------|------|
| Area | Numeric |
| Bedrooms | Numeric |
| Bathrooms | Numeric |
| Stories | Numeric |
| Main Road | Categorical |
| Guest Room | Categorical |
| Basement | Categorical |
| Hot Water Heating | Categorical |
| Air Conditioning | Categorical |
| Parking | Numeric |
| Preferred Area | Categorical |
| Furnishing Status | Categorical |

**Target Variable**

- Price

---

## Technology Stack

- Flutter
- Dart
- Material Design 3
- HTTP Package
- Flask REST API
- Python
- scikit-learn

---

## Project Structure

```text
frontend/
│
├── lib/
│   ├── main.dart
│   ├── api_service.dart
│
├── pubspec.yaml
└── README.md
```

---

## Screenshots

Add screenshots of your application here.

| Home Screen | Prediction Result |
|-------------|-------------------|
| *Coming Soon* | *Coming Soon* |

---

## Installation

Clone the repository.

```bash
git clone <repository-url>
```

Navigate to the frontend directory.

```bash
cd frontend
```

Generate Flutter platform folders.

```bash
flutter create .
```

Install dependencies.

```bash
flutter pub get
```

---

## Configure Backend API

The application reads the backend URL using the `API_BASE_URL` environment variable.

### Android Emulator

```bash
flutter run --dart-define=API_BASE_URL=http://10.0.2.2:5000
```

### Windows / macOS / Linux / Web / iOS Simulator

```bash
flutter run --dart-define=API_BASE_URL=http://127.0.0.1:5000
```

### Production

```bash
flutter run --dart-define=API_BASE_URL=https://your-api.onrender.com
```

The same variable can be used when building release versions.

---

## Backend API

The Flutter application communicates with the following REST endpoints.

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/health` | API health check |
| GET | `/metadata` | Retrieve model information |
| POST | `/predict` | Predict house price |

---

## Android Local Testing

If testing against a local HTTP server, enable cleartext traffic by adding the following attribute inside the `<application>` tag in:

```text
android/app/src/main/AndroidManifest.xml
```

```xml
android:usesCleartextTraffic="true"
```

Remove this when deploying with HTTPS.

---

## Running the Application

```bash
flutter pub get

flutter run \
--dart-define=API_BASE_URL=http://10.0.2.2:5000
```

---

## Building a Release

### Android APK

```bash
flutter build apk --release \
--dart-define=API_BASE_URL=https://your-api.onrender.com
```

Output

```text
build/app/outputs/flutter-apk/app-release.apk
```

---

## Supported Platforms

| Platform | Support |
|----------|---------|
| Android | Yes |
| iOS | Yes |
| Windows | Yes |
| macOS | Yes |
| Linux | Yes |
| Web | Yes |

---

## Future Improvements

- Dark mode
- Prediction history
- Interactive charts
- Property comparison
- User authentication
- Cloud database integration

---

## License

This project is licensed under the MIT License.

---

## Author

**Muhammad Hamza**

BS Computer Science (Honors)

University of Engineering and Technology (UET) Mardan

GitHub

https://github.com/MHAMZA293