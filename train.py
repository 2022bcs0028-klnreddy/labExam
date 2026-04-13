"""
Wine Quality Regression Model
Author : Karri Lakshmi Narasimha Reddy
Roll No: 2022BCS0028
"""

import json
import pickle
import pathlib

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# ── 1. Load dataset ──────────────────────────────────────────────────────────
DATA_URL = (
    "https://archive.ics.uci.edu/ml/machine-learning-databases/"
    "wine-quality/winequality-red.csv"
)

print("[INFO] Loading Wine Quality dataset …")
df = pd.read_csv(DATA_URL, sep=";")
print(f"[INFO] Dataset shape: {df.shape}")

X = df.drop(columns=["quality"])
y = df["quality"]

# ── 2. Split ─────────────────────────────────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ── 3. Train ─────────────────────────────────────────────────────────────────
print("[INFO] Training RandomForestRegressor …")
model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

# ── 4. Evaluate ──────────────────────────────────────────────────────────────
y_pred = model.predict(X_test)
mse  = mean_squared_error(y_test, y_pred)
r2   = r2_score(y_test, y_pred)

print("=" * 45)
print(f"  MSE  : {mse:.4f}")
print(f"  R²   : {r2:.4f}")
print("=" * 45)

# ── 5. Persist artifacts ──────────────────────────────────────────────────────
pathlib.Path("artifacts").mkdir(exist_ok=True)

model_path   = pathlib.Path("artifacts/wine_model.pkl")
metrics_path = pathlib.Path("artifacts/metrics.json")

with open(model_path, "wb") as f:
    pickle.dump(model, f)
print(f"[INFO] Model saved → {model_path}")

metrics = {"mse": round(mse, 6), "r2": round(r2, 6)}
with open(metrics_path, "w") as f:
    json.dump(metrics, f, indent=2)
print(f"[INFO] Metrics saved → {metrics_path}")