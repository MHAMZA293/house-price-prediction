"""
train_model.py

<<<<<<< HEAD
Loads backend/data/Housing.csv, creates preprocessing + model pipelines,
trains Linear Regression and Random Forest, evaluates both,
selects the best model, and saves the complete pipeline.

Flask can load the saved pipeline and predict directly.
"""


=======
Loads backend/data/Housing.csv, preprocesses it, trains a Linear Regression
model (plus a Random Forest for comparison), evaluates both, and saves the
best-performing pipeline (preprocessing + model) to backend/model/ using
joblib so the Flask API can load it directly.
"""

>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e
import os
import json
import joblib
import numpy as np
import pandas as pd
<<<<<<< HEAD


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
=======
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

DATA_PATH = 'data/Housing.csv'
MODEL_DIR = 'model'
os.makedirs(MODEL_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# 1. Load data
# ---------------------------------------------------------------------------
df = pd.read_csv(DATA_PATH)
print(f"Loaded {len(df)} rows, {df.shape[1]} columns")
print(df.head())

# ---------------------------------------------------------------------------
# 2. EDA artifacts (correlation heatmap) - saved for reference, not required
#    for serving
# ---------------------------------------------------------------------------
numeric_df = df.select_dtypes(include=[np.number])
plt.figure(figsize=(8, 6))
sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Correlation Heatmap (numeric features)')
plt.tight_layout()
plt.savefig(os.path.join(MODEL_DIR, 'correlation_heatmap.png'))
plt.close()
print("Saved correlation heatmap ->", os.path.join(MODEL_DIR, 'correlation_heatmap.png'))

# ---------------------------------------------------------------------------
# 3. Preprocess
#    - binary yes/no columns -> 0/1
#    - furnishingstatus -> one-hot encoded
# ---------------------------------------------------------------------------
binary_cols = ['mainroad', 'guestroom', 'basement', 'hotwaterheating',
                'airconditioning', 'prefarea']
for col in binary_cols:
    df[col] = df[col].map({'yes': 1, 'no': 0})

df = pd.get_dummies(df, columns=['furnishingstatus'], drop_first=True)

target = 'price'
feature_cols = [c for c in df.columns if c != target]

X = df[feature_cols]
y = df[target]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ---------------------------------------------------------------------------
# 4. Train & evaluate two candidate models
# ---------------------------------------------------------------------------
def evaluate(name, model, X_tr, X_te):
    model.fit(X_tr, y_train)
    preds = model.predict(X_te)
    r2 = r2_score(y_test, preds)
    mae = mean_absolute_error(y_test, preds)
    rmse = np.sqrt(mean_squared_error(y_test, preds))
    print(f"\n{name}: R2={r2:.4f}  MAE={mae:,.0f}  RMSE={rmse:,.0f}")
    return model, r2, mae, rmse

lr_model, lr_r2, lr_mae, lr_rmse = evaluate(
    "Linear Regression", LinearRegression(), X_train_scaled, X_test_scaled
)
rf_model, rf_r2, rf_mae, rf_rmse = evaluate(
    "Random Forest", RandomForestRegressor(n_estimators=300, random_state=42, max_depth=12),
    X_train, X_test  # tree models don't need scaling
)

# ---------------------------------------------------------------------------
# 5. Pick the best model by R2 and save everything needed to serve it
# ---------------------------------------------------------------------------
if rf_r2 >= lr_r2:
    best_name = "RandomForestRegressor"
    best_model = rf_model
    uses_scaler = False
    metrics = {"r2": rf_r2, "mae": rf_mae, "rmse": rf_rmse}
else:
    best_name = "LinearRegression"
    best_model = lr_model
    uses_scaler = True
    metrics = {"r2": lr_r2, "mae": lr_mae, "rmse": lr_rmse}

print(f"\nSelected model: {best_name}")

joblib.dump(best_model, os.path.join(MODEL_DIR, 'model.joblib'))
joblib.dump(scaler, os.path.join(MODEL_DIR, 'scaler.joblib'))

meta = {
    "model_name": best_name,
    "uses_scaler": uses_scaler,
    "feature_columns": feature_cols,
    "binary_columns": binary_cols,
    "furnishing_categories": ["furnished", "semi-furnished", "unfurnished"],
    "metrics": metrics,
}
with open(os.path.join(MODEL_DIR, 'metadata.json'), 'w') as f:
    json.dump(meta, f, indent=2)

print("Saved model.joblib, scaler.joblib, metadata.json ->", MODEL_DIR)
>>>>>>> 445793ed9186bb9761178a315a408dab2ea8f48e
