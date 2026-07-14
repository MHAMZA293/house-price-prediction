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
- scikit-learn

---

# 📁 Project Structure

```text
frontend/
│── lib/
│   ├── main.dart          # UI
│   ├── api_service.dart   # HTTP client
│
├── pubspec.yaml
└── README.md
```

---

# ⚙️ Setup

Clone the repository

```bash
git clone <repository-url>
```

Move into the frontend directory

```bash
cd frontend
```

Generate Flutter platform folders

```bash
flutter create . --org com.yourname --project-name house_price_predictor
```

Install dependencies

```bash
flutter pub get
```

---

# 🌐 Configure Backend API

The application uses the `API_BASE_URL` environment variable.

### Android Emulator

```bash
flutter run --dart-define=API_BASE_URL=http://10.0.2.2:5000
```

### Desktop / Web / iOS Simulator

```bash
flutter run --dart-define=API_BASE_URL=http://127.0.0.1:5000
```

### Production (Render)

```bash
flutter run --dart-define=API_BASE_URL=https://your-api.onrender.com
```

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
| POST | `/predict` | Predict house price |

---

# 📱 Android Local Testing

When using a local HTTP backend, enable cleartext traffic by adding:

```xml
android:usesCleartextTraffic="true"
```

inside the `<application>` tag of:

```text
android/app/src/main/AndroidManifest.xml
```

Remove this when deploying with HTTPS.

---

# ▶️ Run the App

```bash
flutter pub get

flutter run \
--dart-define=API_BASE_URL=http://10.0.2.2:5000
```

---

# 🚀 Build Release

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

# 🌍 Supported Platforms

- ✅ Android
- ✅ iOS
- ✅ Windows
- ✅ macOS
- ✅ Linux
- ✅ Web

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Hamza Khan**

BS Computer Science (Honors)

UET Mardan

GitHub: https://github.com/MHAMZA293