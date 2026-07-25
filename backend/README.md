# Backend - House Price Prediction API

A Flask REST API that serves a machine learning model trained on the Kaggle Housing Prices Dataset. The API receives house features from the Flutter application and returns a predicted house price.

The model is trained using scikit-learn and exposed through REST endpoints for prediction, health checks, and model metadata.

---

# Features

- House price prediction using Machine Learning
- Flask REST API
- Linear Regression model trained with scikit-learn
- Model serialization using Joblib
- REST endpoints for prediction and metadata
- CORS support for Flutter applications
- Ready for deployment on Render, Railway, Docker, or any WSGI-compatible platform

---

# Technology Stack

- Python 3
- Flask
- scikit-learn
- Pandas
- NumPy
- Joblib
- Gunicorn

---

# Project Structure

```text
backend/
│
├── app.py                     # Flask API
├── train_model.py             # Model training script
├── requirements.txt
├── Dockerfile
├── Procfile
├── render.yaml
│
├── data/
│   └── Housing.csv            # Kaggle dataset
│
└── model/
    ├── model.joblib
    ├── scaler.joblib
    ├── metadata.json
    └── correlation_heatmap.png
```

---

# Dataset

The model is trained using the Housing Prices Dataset available on Kaggle.

Dataset:

https://www.kaggle.com/datasets/yasserh/housing-prices-dataset

Features

- Area
- Bedrooms
- Bathrooms
- Stories
- Main Road
- Guest Room
- Basement
- Hot Water Heating
- Air Conditioning
- Parking
- Preferred Area
- Furnishing Status

Target Variable

- Price

---

# Machine Learning Pipeline

```text
Housing.csv
      │
      ▼
Data Preprocessing
      │
      ▼
Categorical Feature Encoding
      │
      ▼
Feature Scaling
      │
      ▼
Train/Test Split
      │
      ▼
Linear Regression Training
      │
      ▼
Model Evaluation
      │
      ▼
Save Model
      │
      ▼
Flask REST API
```

---

# Local Setup

Clone the repository.

```bash
git clone <repository-url>
```

Move to the backend directory.

```bash
cd backend
```

Create a virtual environment.

```bash
python -m venv venv
```

Activate the environment.

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

Install the required packages.

```bash
pip install -r requirements.txt
```

Train the model.

```bash
python train_model.py
```

Start the Flask development server.

```bash
python app.py
```

The API will be available at

```
http://localhost:5000
```

---

# API Endpoints

## GET /health

Returns the API status and the loaded model.

Example Response

```json
{
  "status": "ok",
  "model": "LinearRegression"
}
```

---

## GET /metadata

Returns model metadata including:

- Model name
- Feature order
- Supported categorical values
- Evaluation metrics

---

## POST /predict

Request

```json
{
  "area": 7500,
  "bedrooms": 3,
  "bathrooms": 2,
  "stories": 2,
  "mainroad": "yes",
  "guestroom": "no",
  "basement": "yes",
  "hotwaterheating": "no",
  "airconditioning": "yes",
  "parking": 2,
  "prefarea": "yes",
  "furnishingstatus": "semi-furnished"
}
```

Response

```json
{
  "predicted_price": 4554131.57,
  "currency": "PKR",
  "model": "LinearRegression"
}
```

---

# Testing the API

Example using cURL

```bash
curl -X POST http://localhost:5000/predict \
-H "Content-Type: application/json" \
-d "{\"area\":7500,\"bedrooms\":3,\"bathrooms\":2,\"stories\":2,\"mainroad\":\"yes\",\"guestroom\":\"no\",\"basement\":\"yes\",\"hotwaterheating\":\"no\",\"airconditioning\":\"yes\",\"parking\":2,\"prefarea\":\"yes\",\"furnishingstatus\":\"semi-furnished\"}"
```

---

# Deployment

## Render

Build Command

```bash
pip install -r requirements.txt
```

Start Command

```bash
gunicorn app:app --bind 0.0.0.0:$PORT
```

---

## Docker

Build the image.

```bash
docker build -t house-price-api .
```

Run the container.

```bash
docker run -p 5000:5000 house-price-api
```

---

## Railway / Heroku

The included `Procfile` can be used directly for deployment.

---

# Frontend Integration

The Flutter application communicates with the following endpoints.

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/health` | Check API status |
| GET | `/metadata` | Retrieve model information |
| POST | `/predict` | Predict house price |

---

# Notes

- The model is trained on the Kaggle Housing Prices Dataset.
- CORS is enabled to allow requests from Flutter applications.
- The Flask development server is intended for local testing only.
- Production deployments should use Gunicorn.
- The trained model is loaded from the `model/` directory at application startup.

---

# License

This project is licensed under the MIT License.

---

# Author

**Muhammad Hamza**

BS Computer Science (Honors)

UET Mardan

GitHub: https://github.com/MHAMZA293