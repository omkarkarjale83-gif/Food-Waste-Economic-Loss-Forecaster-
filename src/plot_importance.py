import joblib
import pandas as pd
import matplotlib.pyplot as plt

# Load the saved model
pipeline = joblib.load("models/model.joblib")

# Get feature names and importances
ohe_features = pipeline.named_steps["preprocessor"].transformers_[0][1].get_feature_names_out(["country", "food_type"])
all_features = list(ohe_features) + ["year", "waste_tonnes"]
importances = pipeline.named_steps["model"].feature_importances_

# Build a DataFrame and take top 10
feat_df = pd.DataFrame({"feature": all_features, "importance": importances})
feat_df = feat_df.sort_values("importance", ascending=False).head(10)

# Plot
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(feat_df["feature"][::-1], feat_df["importance"][::-1], color="steelblue")
ax.set_xlabel("Importance Score")
ax.set_title("Top 10 Feature Importances — Random Forest")
plt.tight_layout()
plt.savefig("models/feature_importance.png", dpi=150)
print("Chart saved to models/feature_importance.png")