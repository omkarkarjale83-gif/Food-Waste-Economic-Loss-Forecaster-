# src/train_model.py
# This script preprocesses the data, trains three models, compares them,
# and saves the best one.

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, root_mean_squared_error, r2_score
import joblib

# --- 1. Load the dataset ---
df = pd.read_csv("data/food_waste_synthetic.csv")

# --- 2. Define features and target ---
X = df[["country", "year", "food_type", "waste_tonnes"]]
y = df["economic_loss_million_usd"]

# --- 3. Split into train and test sets (80% / 20%) ---
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# --- 4. Build the preprocessing pipeline ---
# One-hot encode the two text columns; leave numeric columns as-is
categorical_features = ["country", "food_type"]
numerical_features = ["year", "waste_tonnes"]

preprocessor = ColumnTransformer(transformers=[
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features),
    ("num", "passthrough", numerical_features),  # passthrough = keep as-is
])

# --- 5. Define the three models ---
models = {
    "Linear Regression": LinearRegression(),
    "Random Forest":     RandomForestRegressor(n_estimators=100, random_state=42),
    "Gradient Boosting": GradientBoostingRegressor(n_estimators=100, random_state=42),
}

# --- 6. Train each model and collect metrics ---
results = {}

for name, model in models.items():
    # Combine preprocessing + model into one pipeline
    pipeline = Pipeline(steps=[
        ("preprocessor", preprocessor),
        ("model", model),
    ])

    pipeline.fit(X_train, y_train)        # Train
    y_pred = pipeline.predict(X_test)     # Predict on test set

    # Calculate metrics
    mae  = mean_absolute_error(y_test, y_pred)
    rmse = root_mean_squared_error(y_test, y_pred)
    r2   = r2_score(y_test, y_pred)

    results[name] = {"MAE": mae, "RMSE": rmse, "R2": r2, "pipeline": pipeline}
    print(f"{name}: MAE={mae:.4f}, RMSE={rmse:.4f}, R2={r2:.4f}")

# --- 7. Pick the best model (highest R2 score) ---
best_name = max(results, key=lambda k: results[k]["R2"])
best_pipeline = results[best_name]["pipeline"]
print(f"\nBest model: {best_name}")

# --- 8. Save the best model to disk ---
joblib.dump(best_pipeline, "models/model.joblib")
print("Model saved to models/model.joblib")