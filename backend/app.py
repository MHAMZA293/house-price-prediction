"""
app.py - Flask REST API for House Price Prediction

Endpoints:
<<<<<<< HEAD

GET  /health
GET  /metadata
POST /predict

=======
  GET  /health          -> health check
  GET  /metadata         -> model info, feature list, metrics
  POST /predict          -> predict house price from JSON payload
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e
"""

import os
import json
import joblib
<<<<<<< HEAD
import pandas as pd

from flask import Flask, request, jsonify
from flask_cors import CORS



# -------------------------------------------------
# Paths
# -------------------------------------------------

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)


MODEL_DIR = os.path.join(
    BASE_DIR,
    "model"
)



# -------------------------------------------------
# Flask Setup
# -------------------------------------------------

app = Flask(__name__)

CORS(app)



# -------------------------------------------------
# Load ML Pipeline
# -------------------------------------------------

model = joblib.load(

    os.path.join(
        MODEL_DIR,
        "house_price_pipeline.joblib"
    )

)



with open(

    os.path.join(
        MODEL_DIR,
        "metadata.json"
    )

) as f:

    META = json.load(f)



# -------------------------------------------------
# Required Input Fields
# -------------------------------------------------

REQUIRED_FIELDS = [

    "area",

    "bedrooms",

    "bathrooms",

    "stories",

    "mainroad",

    "guestroom",

    "basement",

    "hotwaterheating",

    "airconditioning",

    "parking",

    "prefarea",

    "furnishingstatus"

]



# -------------------------------------------------
# Health Check
# -------------------------------------------------

@app.route(
    "/health",
    methods=["GET"]
)

def health():

    return jsonify({

        "status": "ok",

        "model":
        META["model_name"]

    })



# -------------------------------------------------
# Metadata
# -------------------------------------------------

@app.route(
    "/metadata",
    methods=["GET"]
)

def metadata():

    return jsonify(META)



# -------------------------------------------------
# Prediction
# -------------------------------------------------

@app.route(
    "/predict",
    methods=["POST"]
)

def predict():

    data = request.get_json(
        silent=True
    )


    if not data:

        return jsonify({

            "error":
            "Request body must be JSON"

        }),400



    missing = [

        field

        for field in REQUIRED_FIELDS

        if field not in data

    ]


    if missing:

        return jsonify({

            "error":
            f"Missing fields: {missing}"

        }),400



    try:

        # Convert JSON directly to dataframe
        input_df = pd.DataFrame(
            [data]
        )


        prediction = model.predict(
            input_df
        )[0]


        prediction = max(
            float(prediction),
            0
        )


    except Exception as e:

        return jsonify({

            "error":
            str(e)

        }),400



    return jsonify({

        "predicted_price":
        round(prediction,2),

        "currency":
        "PKR",

        "model":
        META["model_name"],

        "input":
        data

    })



# -------------------------------------------------
# Run Server
# -------------------------------------------------

if __name__ == "__main__":


    port = int(

        os.environ.get(
            "PORT",
            5000
        )

    )


    app.run(

        host="0.0.0.0",

        port=port,

        debug=False

    )
=======
import numpy as np
import pandas as pd
from flask import Flask, request, jsonify
from flask_cors import CORS

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, 'model')

app = Flask(__name__)
CORS(app)  # allow the Flutter app (any origin) to call this API

# ---------------------------------------------------------------------------
# Load model artifacts once at startup
# ---------------------------------------------------------------------------
model = joblib.load(os.path.join(MODEL_DIR, 'model.joblib'))
scaler = joblib.load(os.path.join(MODEL_DIR, 'scaler.joblib'))
with open(os.path.join(MODEL_DIR, 'metadata.json')) as f:
    META = json.load(f)

FEATURE_COLUMNS = META['feature_columns']
BINARY_COLUMNS = META['binary_columns']
FURNISHING_CATEGORIES = META['furnishing_categories']  # furnished, semi-furnished, unfurnished
USES_SCALER = META['uses_scaler']

REQUIRED_FIELDS = [
    'area', 'bedrooms', 'bathrooms', 'stories', 'mainroad', 'guestroom',
    'basement', 'hotwaterheating', 'airconditioning', 'parking', 'prefarea',
    'furnishingstatus'
]


def build_feature_row(payload: dict) -> pd.DataFrame:
    """Convert raw JSON input into the same encoded shape used in training."""
    row = {
        'area': float(payload['area']),
        'bedrooms': int(payload['bedrooms']),
        'bathrooms': int(payload['bathrooms']),
        'stories': int(payload['stories']),
        'parking': int(payload['parking']),
    }
    for col in BINARY_COLUMNS:
        val = payload.get(col, 'no')
        row[col] = 1 if str(val).lower() == 'yes' else 0

    furnishing = str(payload.get('furnishingstatus', 'unfurnished')).lower()
    if furnishing not in FURNISHING_CATEGORIES:
        furnishing = 'unfurnished'
    # one-hot with drop_first=True on ['furnished','semi-furnished','unfurnished']
    # -> columns produced by pd.get_dummies(drop_first=True) are the 2nd/3rd
    #    categories alphabetically. We replicate that exactly below.
    row['furnishingstatus_semi-furnished'] = 1 if furnishing == 'semi-furnished' else 0
    row['furnishingstatus_unfurnished'] = 1 if furnishing == 'unfurnished' else 0

    df = pd.DataFrame([row])
    # Ensure every column the model was trained on exists, in the right order
    for col in FEATURE_COLUMNS:
        if col not in df.columns:
            df[col] = 0
    return df[FEATURE_COLUMNS]


@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok", "model": META['model_name']})


@app.route('/metadata', methods=['GET'])
def metadata():
    return jsonify(META)


@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    missing = [f for f in REQUIRED_FIELDS if f not in data]
    if missing:
        return jsonify({"error": f"Missing required fields: {missing}"}), 400

    try:
        X = build_feature_row(data)
        if USES_SCALER:
            X_input = scaler.transform(X)
        else:
            X_input = X
        prediction = model.predict(X_input)[0]
        prediction = max(float(prediction), 0)
    except (ValueError, TypeError) as e:
        return jsonify({"error": f"Invalid input: {e}"}), 400

    return jsonify({
        "predicted_price": round(prediction, 2),
        "currency": "PKR",
        "model": META['model_name'],
        "input": data,
    })


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e
