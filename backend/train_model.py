"""
train_model.py

Loads backend/data/Housing.csv, creates preprocessing + model pipelines,
trains Linear Regression and Random Forest, evaluates both,
selects the best model, and saves the complete pipeline.

Flask can load the saved pipeline and predict directly.
"""


import os
import json
import joblib
import numpy as np
import pandas as pd


import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns


from sklearn.model_selection import train_test_split

from sklearn.compose import ColumnTransformer

from sklearn.pipeline import Pipeline

from sklearn.preprocessing import OneHotEncoder

from sklearn.linear_model import LinearRegression

from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    mean_squared_error
)



# -------------------------------------------------
# Paths
# -------------------------------------------------

DATA_PATH = "data/Housing.csv"

MODEL_DIR = "model"

os.makedirs(
    MODEL_DIR,
    exist_ok=True
)



# -------------------------------------------------
# 1. Load Dataset
# -------------------------------------------------

df = pd.read_csv(DATA_PATH)


print(
    f"Loaded {len(df)} rows, {df.shape[1]} columns"
)


print(df.head())



# -------------------------------------------------
# 2. EDA Heatmap
# -------------------------------------------------

numeric_df = df.select_dtypes(
    include=[np.number]
)


plt.figure(
    figsize=(8,6)
)


sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)


plt.title(
    "Correlation Heatmap"
)


plt.tight_layout()


heatmap_path = os.path.join(
    MODEL_DIR,
    "correlation_heatmap.png"
)


plt.savefig(
    heatmap_path
)


plt.close()


print(
    "Saved:",
    heatmap_path
)



# -------------------------------------------------
# 3. Split Features
# -------------------------------------------------


target = "price"


X = df.drop(
    target,
    axis=1
)


y = df[target]



# Detect columns automatically

categorical_features = X.select_dtypes(
    include=["object"]
).columns


numeric_features = X.select_dtypes(
    exclude=["object"]
).columns



print(
    "Categorical:",
    list(categorical_features)
)


print(
    "Numeric:",
    list(numeric_features)
)



# -------------------------------------------------
# 4. Preprocessor
# -------------------------------------------------


preprocessor = ColumnTransformer(

    transformers=[

        (
            "categorical",

            OneHotEncoder(
                drop="first",
                handle_unknown="ignore"
            ),

            categorical_features
        )

    ],

    remainder="passthrough"

)



# -------------------------------------------------
# 5. Train Test Split
# -------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.2,

    random_state=42

)



# -------------------------------------------------
# 6. Create Pipelines
# -------------------------------------------------


linear_pipeline = Pipeline(

    steps=[

        (
            "preprocessor",
            preprocessor
        ),

        (
            "model",
            LinearRegression()
        )

    ]

)



random_forest_pipeline = Pipeline(

    steps=[

        (
            "preprocessor",
            preprocessor
        ),

        (
            "model",

            RandomForestRegressor(

                n_estimators=300,

                max_depth=12,

                random_state=42

            )

        )

    ]

)



# -------------------------------------------------
# 7. Evaluation Function
# -------------------------------------------------

def evaluate(name, model):

    model.fit(
        X_train,
        y_train
    )


    predictions = model.predict(
        X_test
    )


    r2 = r2_score(
        y_test,
        predictions
    )


    mae = mean_absolute_error(
        y_test,
        predictions
    )


    rmse = np.sqrt(
        mean_squared_error(
            y_test,
            predictions
        )
    )


    print(
        f"\n{name}"
    )


    print(
        f"R2 Score: {r2:.4f}"
    )


    print(
        f"MAE: {mae:,.0f}"
    )


    print(
        f"RMSE: {rmse:,.0f}"
    )


    return {

        "model": model,

        "r2": r2,

        "mae": mae,

        "rmse": rmse

    }



# -------------------------------------------------
# 8. Train Models
# -------------------------------------------------


results = []


results.append(

    evaluate(
        "Linear Regression",
        linear_pipeline
    )

)



results.append(

    evaluate(
        "Random Forest",
        random_forest_pipeline
    )

)



# -------------------------------------------------
# 9. Select Best Model
# -------------------------------------------------

best = max(

    results,

    key=lambda x:x["r2"]

)



best_model = best["model"]



print(
    "\nSelected Model:"
)


print(
    best_model.named_steps["model"].__class__.__name__
)



# -------------------------------------------------
# 10. Save Pipeline
# -------------------------------------------------


model_path = os.path.join(

    MODEL_DIR,

    "house_price_pipeline.joblib"

)



joblib.dump(

    best_model,

    model_path

)



print(
    "Saved:",
    model_path
)



# -------------------------------------------------
# 11. Save Metadata
# -------------------------------------------------


metadata = {


    "model_name":
    best_model.named_steps["model"].__class__.__name__,


    "features":
    list(X.columns),


    "categorical_features":
    list(categorical_features),


    "numeric_features":
    list(numeric_features),


    "metrics":

    {

        "r2":
        float(best["r2"]),

        "mae":
        float(best["mae"]),

        "rmse":
        float(best["rmse"])

    }

}



with open(

    os.path.join(
        MODEL_DIR,
        "metadata.json"
    ),

    "w"

) as f:

    json.dump(

        metadata,

        f,

        indent=4

    )



print(
    "Saved metadata.json"
)


print(
    "\nTraining completed successfully!"
)