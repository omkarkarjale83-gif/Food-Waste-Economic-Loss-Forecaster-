# src/generate_data.py
# This script generates a synthetic food waste dataset and saves it as a CSV file.

import pandas as pd
import numpy as np

# Fix the random seed so the dataset is identical every time we run this script
np.random.seed(42)

# --- 1. Define countries with their waste scale and price index ---
countries = {
    "USA":           {"waste_scale": 5000, "price_index": 1.2},
    "China":         {"waste_scale": 6000, "price_index": 0.8},
    "India":         {"waste_scale": 4000, "price_index": 0.5},
    "Brazil":        {"waste_scale": 3000, "price_index": 0.7},
    "Germany":       {"waste_scale": 2000, "price_index": 1.3},
    "France":        {"waste_scale": 1800, "price_index": 1.4},
    "UK":            {"waste_scale": 1700, "price_index": 1.3},
    "Japan":         {"waste_scale": 2500, "price_index": 1.5},
    "Australia":     {"waste_scale": 1200, "price_index": 1.2},
    "Canada":        {"waste_scale": 1500, "price_index": 1.1},
    "Mexico":        {"waste_scale": 2000, "price_index": 0.6},
    "Indonesia":     {"waste_scale": 2500, "price_index": 0.5},
    "Nigeria":       {"waste_scale": 1800, "price_index": 0.4},
    "Russia":        {"waste_scale": 2200, "price_index": 0.7},
    "South Africa":  {"waste_scale": 1000, "price_index": 0.6},
    "Argentina":     {"waste_scale": 1100, "price_index": 0.6},
    "Italy":         {"waste_scale": 1600, "price_index": 1.3},
    "Spain":         {"waste_scale": 1400, "price_index": 1.1},
    "South Korea":   {"waste_scale": 1300, "price_index": 1.2},
    "Turkey":        {"waste_scale": 1500, "price_index": 0.7},
}

# --- 2. Define food types with their waste share and price per tonne ---
food_types = {
    "Fruits":          {"share": 0.18, "price_per_tonne": 500},
    "Vegetables":      {"share": 0.20, "price_per_tonne": 400},
    "Cereals":         {"share": 0.15, "price_per_tonne": 300},
    "Dairy":           {"share": 0.12, "price_per_tonne": 800},
    "Meat":            {"share": 0.10, "price_per_tonne": 3000},
    "Seafood":         {"share": 0.08, "price_per_tonne": 4000},
    "Bakery":          {"share": 0.09, "price_per_tonne": 600},
    "Prepared Meals":  {"share": 0.08, "price_per_tonne": 1500},
}

# --- 3. Define years ---
years = list(range(2015, 2025))  # 2015 to 2024

# --- 4. Generate rows ---
rows = []  # Empty list to collect all rows

for country, c_info in countries.items():
    for year in years:
        # Yearly trend: waste grows slowly over time (1% per year from 2015)
        yearly_trend = 1 + 0.01 * (year - 2015)

        for food, f_info in food_types.items():
            # Calculate waste tonnes with random noise (+/- 20%)
            waste_tonnes = (
                c_info["waste_scale"]
                * f_info["share"]
                * yearly_trend
                * np.random.uniform(0.8, 1.2)
            )

            # Calculate economic loss in million USD with random noise (+/- 15%)
            economic_loss = (
                waste_tonnes
                * f_info["price_per_tonne"]
                * c_info["price_index"]
                / 1_000_000
                * np.random.uniform(0.85, 1.15)
            )

            # Add this row to our list
            rows.append({
                "country": country,
                "year": year,
                "food_type": food,
                "waste_tonnes": round(waste_tonnes, 2),
                "economic_loss_million_usd": round(economic_loss, 4),
            })

# --- 5. Create a DataFrame (a table) from all rows ---
df = pd.DataFrame(rows)

# --- 6. Save the DataFrame as a CSV file ---
df.to_csv("data/food_waste_synthetic.csv", index=False)

print(f"Dataset created! Shape: {df.shape}")  # Shape = (rows, columns)
print(df.head())  # Show the first 5 rows