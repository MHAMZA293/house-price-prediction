<<<<<<< HEAD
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
=======
# 📱 House Price Predictor (Flutter)

A modern Flutter application that predicts house prices using a Machine Learning model served through a Flask REST API.

The app allows users to enter house details such as area, bedrooms, bathrooms, parking, and furnishing status, then sends the data to the backend and displays the predicted house price.

---

# ✨ Features

- 🏠 Predict house prices in seconds
- 🤖 Machine Learning powered predictions
- 🎨 Material Design interface
- 🌐 REST API integration
- 📱 Responsive Flutter UI
- ⚡ Fast prediction results
- 💻 Cross-platform support (Android, iOS, Windows, macOS, Linux, Web)

---

# 📱 Screenshots

> Add screenshots here.

| Home Screen | Prediction Result |
|-------------|-------------------|
| *(Add Image)* | *(Add Image)* |

---

# 🛠 Tech Stack

- Flutter
- Dart
- Material Design
- HTTP Package
- Flask REST API
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e
- scikit-learn

---

<<<<<<< HEAD
## Project Structure

```text
frontend/
│
├── lib/
│   ├── main.dart
│   ├── api_service.dart
=======
# 📁 Project Structure

```text
frontend/
│── lib/
│   ├── main.dart          # UI
│   ├── api_service.dart   # HTTP client
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e
│
├── pubspec.yaml
└── README.md
```

---

<<<<<<< HEAD
## Screenshots

Add screenshots of your application here.

| Home Screen | Prediction Result |
|-------------|-------------------|
| *Coming Soon* | *Coming Soon* |

---

## Installation

Clone the repository.
=======
# ⚙️ Setup

Clone the repository
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e

```bash
git clone <repository-url>
```

<<<<<<< HEAD
Navigate to the frontend directory.
=======
Move into the frontend directory
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e

```bash
cd frontend
```

<<<<<<< HEAD
Generate Flutter platform folders.

```bash
flutter create .
```

Install dependencies.
=======
Generate Flutter platform folders

```bash
flutter create . --org com.yourname --project-name house_price_predictor
```

Install dependencies
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e

```bash
flutter pub get
```

---

<<<<<<< HEAD
## Configure Backend API

The application reads the backend URL using the `API_BASE_URL` environment variable.
=======
# 🌐 Configure Backend API

The application uses the `API_BASE_URL` environment variable.
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e

### Android Emulator

```bash
flutter run --dart-define=API_BASE_URL=http://10.0.2.2:5000
```

<<<<<<< HEAD
### Windows / macOS / Linux / Web / iOS Simulator
=======
### Desktop / Web / iOS Simulator
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e

```bash
flutter run --dart-define=API_BASE_URL=http://127.0.0.1:5000
```

<<<<<<< HEAD
### Production
=======
### Production (Render)
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e

```bash
flutter run --dart-define=API_BASE_URL=https://your-api.onrender.com
```

<<<<<<< HEAD
The same variable can be used when building release versions.

---

## Backend API

The Flutter application communicates with the following REST endpoints.

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/health` | API health check |
| GET | `/metadata` | Retrieve model information |
=======
The same flag can be used with:

```bash
flutter build apk
flutter build web
flutter build windows
```

---

# 🔗 Backend API

The app communicates with the following REST endpoints:

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | API status |
| GET | `/metadata` | Model information |
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e
| POST | `/predict` | Predict house price |

---

<<<<<<< HEAD
## Android Local Testing

If testing against a local HTTP server, enable cleartext traffic by adding the following attribute inside the `<application>` tag in:

```text
android/app/src/main/AndroidManifest.xml
```
=======
# 📱 Android Local Testing

When using a local HTTP backend, enable cleartext traffic by adding:
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e

```xml
android:usesCleartextTraffic="true"
```

<<<<<<< HEAD
=======
inside the `<application>` tag of:

```text
android/app/src/main/AndroidManifest.xml
```

>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e
Remove this when deploying with HTTPS.

---

<<<<<<< HEAD
## Running the Application
=======
# ▶️ Run the App
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e

```bash
flutter pub get

flutter run \
--dart-define=API_BASE_URL=http://10.0.2.2:5000
```

---

<<<<<<< HEAD
## Building a Release
=======
# 🚀 Build Release
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e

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

<<<<<<< HEAD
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
=======
# 🌍 Supported Platforms

- ✅ Android
- ✅ iOS
- ✅ Windows
- ✅ macOS
- ✅ Linux
- ✅ Web

---

# 📄 License
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e

This project is licensed under the MIT License.

---

<<<<<<< HEAD
## Author

**Muhammad Hamza**

BS Computer Science (Honors)

University of Engineering and Technology (UET) Mardan

GitHub

https://github.com/MHAMZA293
=======
# 👨‍💻 Author

**Hamza Khan**

BS Computer Science (Honors)

UET Mardan

GitHub: https://github.com/MHAMZA293
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e
