"""
generate_dataset.py

Generates a synthetic housing dataset that mirrors the schema of the popular
Kaggle "Housing Prices Dataset" (Housing.csv, by yasserh):
  price, area, bedrooms, bathrooms, stories, mainroad, guestroom, basement,
  hotwaterheating, airconditioning, parking, prefarea, furnishingstatus

NOTE: This environment has no internet access to Kaggle, so this script
generates a realistic synthetic dataset with the same columns and value
distributions. If you have the real Kaggle CSV, just drop it in
backend/data/Housing.csv (same column names) and skip running this script --
train_model.py will use whatever CSV is there.
"""

import numpy as np
import pandas as pd
import os

np.random.seed(42)

N = 1500

area = np.random.randint(1500, 16500, N)
bedrooms = np.random.choice([1, 2, 3, 4, 5, 6], N, p=[0.05, 0.15, 0.35, 0.30, 0.10, 0.05])
bathrooms = np.random.choice([1, 2, 3, 4], N, p=[0.45, 0.35, 0.15, 0.05])
stories = np.random.choice([1, 2, 3, 4], N, p=[0.35, 0.40, 0.20, 0.05])
mainroad = np.random.choice(['yes', 'no'], N, p=[0.85, 0.15])
guestroom = np.random.choice(['yes', 'no'], N, p=[0.30, 0.70])
basement = np.random.choice(['yes', 'no'], N, p=[0.35, 0.65])
hotwaterheating = np.random.choice(['yes', 'no'], N, p=[0.08, 0.92])
airconditioning = np.random.choice(['yes', 'no'], N, p=[0.40, 0.60])
parking = np.random.choice([0, 1, 2, 3], N, p=[0.25, 0.35, 0.30, 0.10])
prefarea = np.random.choice(['yes', 'no'], N, p=[0.25, 0.75])
furnishingstatus = np.random.choice(
    ['furnished', 'semi-furnished', 'unfurnished'], N, p=[0.25, 0.35, 0.40]
)

# Build a price with realistic-ish relationships + noise
base = (
    area * 250
    + bedrooms * 180000
    + bathrooms * 220000
    + stories * 150000
    + parking * 90000
    + (mainroad == 'yes') * 300000
    + (guestroom == 'yes') * 120000
    + (basement == 'yes') * 150000
    + (hotwaterheating == 'yes') * 100000
    + (airconditioning == 'yes') * 250000
    + (prefarea == 'yes') * 350000
    + np.where(furnishingstatus == 'furnished', 300000,
               np.where(furnishingstatus == 'semi-furnished', 150000, 0))
)

noise = np.random.normal(0, 350000, N)
price = np.clip(base + noise, 1500000, None).astype(int)

df = pd.DataFrame({
    'price': price,
    'area': area,
    'bedrooms': bedrooms,
    'bathrooms': bathrooms,
    'stories': stories,
    'mainroad': mainroad,
    'guestroom': guestroom,
    'basement': basement,
    'hotwaterheating': hotwaterheating,
    'airconditioning': airconditioning,
    'parking': parking,
    'prefarea': prefarea,
    'furnishingstatus': furnishingstatus,
})

os.makedirs('data', exist_ok=True)
df.to_csv('data/Housing.csv', index=False)
print(f"Generated data/Housing.csv with {len(df)} rows")
print(df.head())
