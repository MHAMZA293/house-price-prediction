"""
app.py - Flask REST API for House Price Prediction

Endpoints:

GET  /health
GET  /metadata
POST /predict

"""

import os
import json
import joblib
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