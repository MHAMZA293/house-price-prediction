# Backend - House Price Prediction API

Flask REST API that serves a scikit-learn model (Linear Regression, chosen
automatically over Random Forest based on test R²) trained on housing
features.

## Project structure
```
backend/
  app.py               # Flask API (/health, /metadata, /predict)
  train_model.py        # Trains + evaluates + saves the model
  generate_dataset.py   # Generates data/Housing.csv (synthetic, Kaggle-style schema)
  data/Housing.csv       # Training data
  model/
    model.joblib         # Trained model
    scaler.joblib         # StandardScaler used for Linear Regression
    metadata.json         # Feature order, metrics, model name
    correlation_heatmap.png
  requirements.txt
  Procfile               # Heroku/Render process command
  render.yaml            # Render one-click deploy config
  Dockerfile
```

## Using the real Kaggle dataset instead of the synthetic one
This sandbox has no internet access to Kaggle, so `generate_dataset.py`
creates a synthetic dataset with the same columns as the popular
["Housing Prices Dataset"](https://www.kaggle.com/datasets/yasserh/housing-prices-dataset)
(price, area, bedrooms, bathrooms, stories, mainroad, guestroom, basement,
hotwaterheating, airconditioning, parking, prefarea, furnishingstatus).

To use the real data: download `Housing.csv` from Kaggle, replace
`backend/data/Housing.csv` with it (same column names), then re-run:
```bash
python train_model.py
```

## Local setup
```bash
cd backend
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

# (Optional - a trained model is already included in model/)
python generate_dataset.py
python train_model.py

python app.py       # dev server on http://localhost:5000
```

## API

### `GET /health`
```json
{"status": "ok", "model": "LinearRegression"}
```

### `GET /metadata`
Returns feature order, categories, and evaluation metrics for the served model.

### `POST /predict`
Request body:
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
Response:
```json
{
  "predicted_price": 4554131.57,
  "currency": "PKR",
  "model": "LinearRegression",
  "input": { ... }
}
```

Test with curl:
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"area":7500,"bedrooms":3,"bathrooms":2,"stories":2,"mainroad":"yes","guestroom":"no","basement":"yes","hotwaterheating":"no","airconditioning":"yes","parking":2,"prefarea":"yes","furnishingstatus":"semi-furnished"}'
```

## Deployment

### Option A: Render (recommended, free tier)
1. Push the `backend/` folder to a GitHub repo.
2. On [render.com](https://render.com) -> New -> Web Service -> connect the repo.
3. Render auto-detects `render.yaml`. Otherwise set manually:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app --bind 0.0.0.0:$PORT`
4. Deploy. You'll get a URL like `https://house-price-api.onrender.com`.
5. Put that URL into the Flutter app's `API_BASE_URL` (see `frontend/README.md`).

### Option B: Docker (any host - Fly.io, Railway, AWS, a VPS, etc.)
```bash
cd backend
docker build -t house-price-api .
docker run -p 5000:5000 house-price-api
```

### Option C: Railway / Heroku
Both read the included `Procfile` — just connect the repo and deploy.
Set the `PORT` env var if your platform requires it explicitly (Render/Railway
set it automatically).

## Notes
- CORS is enabled for all origins in `app.py` so the Flutter app can call it
  from any platform (web/mobile/desktop). Restrict `CORS(app)` to specific
  origins before shipping to production if needed.
- The dev server (`python app.py`) is for local testing only — all
  deployment paths above use `gunicorn` as the production WSGI server.
