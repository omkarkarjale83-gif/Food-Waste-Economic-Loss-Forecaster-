# # app.py
# # Streamlit web app for Food Waste Economic Loss Forecaster

# import streamlit as st
# import pandas as pd
# import joblib
# from PIL import Image

# # --- Page config ---
# st.set_page_config(
#     page_title="Food Waste Economic Loss Forecaster",
#     page_icon="🌾",
#     layout="wide"
# )

# # --- Load model ---
# @st.cache_resource
# def load_model():
#     return joblib.load("models/model.joblib")

# pipeline = load_model()

# # --- Title ---
# st.title("🌾 Food Waste Economic Loss Forecaster")
# st.markdown("Predict the **economic loss (in million USD)** caused by food waste for a given country, year, and food type.")

# st.divider()

# # --- Sidebar inputs ---
# st.sidebar.header("📋 Input Parameters")

# country = st.sidebar.selectbox("Country", [
#     "USA", "China", "India", "Brazil", "Germany", "France", "UK",
#     "Japan", "Australia", "Canada", "Mexico", "Indonesia", "Nigeria",
#     "Russia", "South Africa", "Argentina", "Italy", "Spain",
#     "South Korea", "Turkey"
# ])

# year = st.sidebar.slider("Year", min_value=2015, max_value=2030, value=2024)

# food_type = st.sidebar.selectbox("Food Type", [
#     "Fruits", "Vegetables", "Cereals", "Dairy",
#     "Meat", "Seafood", "Bakery", "Prepared Meals"
# ])

# waste_tonnes = st.sidebar.number_input(
#     "Waste Tonnes", min_value=10.0, max_value=5000.0, value=300.0, step=10.0
# )

# # --- Predict ---
# input_df = pd.DataFrame([{
#     "country": country,
#     "year": year,
#     "food_type": food_type,
#     "waste_tonnes": waste_tonnes
# }])

# prediction = pipeline.predict(input_df)[0]

# # --- Show prediction ---
# col1, col2 = st.columns(2)

# with col1:
#     st.metric(
#         label="💰 Predicted Economic Loss",
#         value=f"${prediction:.4f} Million USD"
#     )
#     st.markdown(f"""
#     **Inputs used:**
#     - 🌍 Country: `{country}`
#     - 📅 Year: `{year}`
#     - 🍎 Food Type: `{food_type}`
#     - ⚖️ Waste Tonnes: `{waste_tonnes}`
#     """)

# with col2:
#     st.subheader("📊 Feature Importance")
#     try:
#         img = Image.open("models/feature_importance.png")
#         st.image(img, use_container_width=True)
#     except:
#         st.info("Feature importance chart not found.")

# st.divider()
# st.caption("⚠️ This app uses a synthetic dataset for demonstration purposes only.")


# app.py

# import streamlit as st
# import pandas as pd
# import joblib
# from PIL import Image

# # --- Page config ---
# st.set_page_config(
#     page_title="Food Waste Economic Loss Forecaster",
#     page_icon="🌾",
#     layout="wide"
# )

# # --- Load model and data ---
# @st.cache_resource
# def load_model():
#     return joblib.load("models/model.joblib")

# @st.cache_data
# def load_data():
#     return pd.read_csv("data/food_waste_synthetic.csv")

# pipeline = load_model()
# df = load_data()

# # --- Title ---
# st.title("🌾 Food Waste Economic Loss Forecaster")
# st.markdown("Predict the **economic loss (in million USD)** caused by food waste.")

# st.divider()

# # --- Tabs ---
# tab1, tab2, tab3 = st.tabs(["🔮 Predict", "📜 Past Predictions", "🔍 Search Dataset"])

# # =====================
# # TAB 1: PREDICT
# # =====================
# with tab1:
#     st.sidebar.header("📋 Input Parameters")

#     country = st.sidebar.selectbox("Country", sorted([
#         "USA", "China", "India", "Brazil", "Germany", "France", "UK",
#         "Japan", "Australia", "Canada", "Mexico", "Indonesia", "Nigeria",
#         "Russia", "South Africa", "Argentina", "Italy", "Spain",
#         "South Korea", "Turkey"
#     ]))

#     year = st.sidebar.slider("Year", min_value=2015, max_value=2030, value=2024)

#     food_type = st.sidebar.selectbox("Food Type", sorted([
#         "Fruits", "Vegetables", "Cereals", "Dairy",
#         "Meat", "Seafood", "Bakery", "Prepared Meals"
#     ]))

#     waste_tonnes = st.sidebar.number_input(
#         "Waste Tonnes", min_value=10.0, max_value=5000.0, value=300.0, step=10.0
#     )

#     input_df = pd.DataFrame([{
#         "country": country,
#         "year": year,
#         "food_type": food_type,
#         "waste_tonnes": waste_tonnes
#     }])

#     prediction = pipeline.predict(input_df)[0]

#     col1, col2 = st.columns(2)

#     with col1:
#         st.metric(
#             label="💰 Predicted Economic Loss",
#             value=f"${prediction:.4f} Million USD"
#         )
#         st.markdown(f"""
#         **Inputs used:**
#         - 🌍 Country: `{country}`
#         - 📅 Year: `{year}`
#         - 🍎 Food Type: `{food_type}`
#         - ⚖️ Waste Tonnes: `{waste_tonnes}`
#         """)

#         # Save prediction to session state
#         if "history" not in st.session_state:
#             st.session_state.history = []

#         if st.button("💾 Save this Prediction"):
#             st.session_state.history.append({
#                 "Country": country,
#                 "Year": year,
#                 "Food Type": food_type,
#                 "Waste Tonnes": waste_tonnes,
#                 "Predicted Loss (M USD)": round(prediction, 4)
#             })
#             st.success("Prediction saved!")

#     with col2:
#         st.subheader("📊 Feature Importance")
#         try:

#             img = Image.open("models/feature_importance.png")
#             st.image(img, width=600)
#         except:
#             st.info("Feature importance chart not found.")

# app.py
import streamlit as st
import pandas as pd
import joblib
from PIL import Image

# --- Page config ---
st.set_page_config(
    page_title="Food Waste Economic Loss Forecaster",
    page_icon="🌾",
    layout="wide"
)

# --- Load model and data ---
@st.cache_resource
def load_model():
    return joblib.load("models/model.joblib")

@st.cache_data
def load_data():
    return pd.read_csv("data/food_waste_synthetic.csv")

pipeline = load_model()
df = load_data()

# --- Title ---
st.title("🌾 Food Waste Economic Loss Forecaster")
st.markdown("Predict the **economic loss (in million USD)** caused by food waste.")

st.divider()

# --- Tabs ---
tab1, tab2, tab3 = st.tabs(["🔮 Predict", "📜 Past Predictions", "🔍 Search Dataset"])

# =====================
# TAB 1: PREDICT
# =====================
with tab1:
    st.sidebar.header("📋 Input Parameters")

    country = st.sidebar.selectbox("Country", sorted([
        "USA", "China", "India", "Brazil", "Germany", "France",]))