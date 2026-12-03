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
#         st.image(img, use_container_width='stretch')
#     except:
#         st.info("Feature importance chart not found.")

# st.divider()
# st.caption("⚠️ This app uses a synthetic dataset for demonstration purposes only.")


# # app.py

# # import streamlit as st
# # import pandas as pd
# # import joblib
# # from PIL import Image

# # # --- Page config ---
# # st.set_page_config(
# #     page_title="Food Waste Economic Loss Forecaster",
# #     page_icon="🌾",
# #     layout="wide"
# # )

# # # --- Load model and data ---
# # @st.cache_resource
# # def load_model():
# #     return joblib.load("models/model.joblib")

# # @st.cache_data
# # def load_data():
# #     return pd.read_csv("data/food_waste_synthetic.csv")

# # pipeline = load_model()
# # df = load_data()

# # # --- Title ---
# # st.title("🌾 Food Waste Economic Loss Forecaster")
# # st.markdown("Predict the **economic loss (in million USD)** caused by food waste.")

# # st.divider()

# # # --- Tabs ---
# # tab1, tab2, tab3 = st.tabs(["🔮 Predict", "📜 Past Predictions", "🔍 Search Dataset"])

# # # =====================
# # # TAB 1: PREDICT
# # # =====================
# # with tab1:
# #     st.sidebar.header("📋 Input Parameters")

# #     country = st.sidebar.selectbox("Country", sorted([
# #         "USA", "China", "India", "Brazil", "Germany", "France", "UK",
# #         "Japan", "Australia", "Canada", "Mexico", "Indonesia", "Nigeria",
# #         "Russia", "South Africa", "Argentina", "Italy", "Spain",
# #         "South Korea", "Turkey"
# #     ]))

# #     year = st.sidebar.slider("Year", min_value=2015, max_value=2030, value=2024)

# #     food_type = st.sidebar.selectbox("Food Type", sorted([
# #         "Fruits", "Vegetables", "Cereals", "Dairy",
# #         "Meat", "Seafood", "Bakery", "Prepared Meals"
# #     ]))

# #     waste_tonnes = st.sidebar.number_input(
# #         "Waste Tonnes", min_value=10.0, max_value=5000.0, value=300.0, step=10.0
# #     )

# #     input_df = pd.DataFrame([{
# #         "country": country,
# #         "year": year,
# #         "food_type": food_type,
# #         "waste_tonnes": waste_tonnes
# #     }])

# #     prediction = pipeline.predict(input_df)[0]

# #     col1, col2 = st.columns(2)

# #     with col1:
# #         st.metric(
# #             label="💰 Predicted Economic Loss",
# #             value=f"${prediction:.4f} Million USD"
# #         )
# #         st.markdown(f"""
# #         **Inputs used:**
# #         - 🌍 Country: `{country}`
# #         - 📅 Year: `{year}`
# #         - 🍎 Food Type: `{food_type}`
# #         - ⚖️ Waste Tonnes: `{waste_tonnes}`
# #         """)

# #         # Save prediction to session state
# #         if "history" not in st.session_state:
# #             st.session_state.history = []

# #         if st.button("💾 Save this Prediction"):
# #             st.session_state.history.append({
# #                 "Country": country,
# #                 "Year": year,
# #                 "Food Type": food_type,
# #                 "Waste Tonnes": waste_tonnes,
# #                 "Predicted Loss (M USD)": round(prediction, 4)
# #             })
# #             st.success("Prediction saved!")

# #     with col2:
# #         st.subheader("📊 Feature Importance")
# #         try:

# #             img = Image.open("models/feature_importance.png")
# #             st.image(img, width=600)
# #         except:
# #             st.info("Feature importance chart not found.")

# # # app.py
# # import streamlit as st
# # import pandas as pd
# # import joblib
# # from PIL import Image

# # # --- Page config ---
# # st.set_page_config(
# #     page_title="Food Waste Economic Loss Forecaster",
# #     page_icon="🌾",
# #     layout="wide"
# # )

# # # --- Load model and data ---
# # @st.cache_resource
# # def load_model():
# #     return joblib.load("models/model.joblib")

# # @st.cache_data
# # def load_data():
# #     return pd.read_csv("data/food_waste_synthetic.csv")

# # pipeline = load_model()
# # df = load_data()

# # # --- Title ---
# # st.title("🌾 Food Waste Economic Loss Forecaster")
# # st.markdown("Predict the **economic loss (in million USD)** caused by food waste.")

# # st.divider()

# # # --- Tabs ---
# # tab1, tab2, tab3 = st.tabs(["🔮 Predict", "📜 Past Predictions", "🔍 Search Dataset"])

# # # =====================
# # # TAB 1: PREDICT
# # # =====================
# # with tab1:
# #     st.sidebar.header("📋 Input Parameters")

# #     country = st.sidebar.selectbox("Country", sorted([
# #         "USA", "China", "India", "Brazil", "Germany", "France",]))



# app.py
# Enhanced Streamlit web app for Food Waste Economic Loss Forecaster
# Features: Dashboard, Charts, Search, Interactive UI, Multi-page navigation
 
 
import pip
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from PIL import Image
import datetime
 
# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Food Waste Economic Loss Forecaster",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)
 
# ─────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
/* ── Global ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Space+Grotesk:wght@400;500;700&display=swap');
 
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}
 
/* Background */
.stApp {
    background: linear-gradient(135deg, #0d1b2a 0%, #1b2838 60%, #0d1b2a 100%);
    color: #e8f0fe;
}
 
/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: rgba(13, 27, 42, 0.95);
    border-right: 1px solid rgba(100, 180, 255, 0.15);
}
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stSlider label,
[data-testid="stSidebar"] .stNumberInput label,
[data-testid="stSidebar"] p {
    color: #94b8d8 !important;
    font-size: 0.82rem;
    font-weight: 500;
    letter-spacing: 0.03em;
}
 
/* ── Metric cards ── */
[data-testid="stMetric"] {
    background: linear-gradient(135deg, rgba(26, 54, 93, 0.85), rgba(16, 36, 65, 0.85));
    border: 1px solid rgba(100, 180, 255, 0.2);
    border-radius: 14px;
    padding: 1.2rem 1.4rem;
}
[data-testid="stMetricLabel"] { color: #64b4ff !important; font-size: 0.78rem; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase; }
[data-testid="stMetricValue"] { color: #ffffff !important; font-family: 'Space Grotesk', sans-serif; font-size: 2rem !important; font-weight: 700; }
[data-testid="stMetricDelta"] { color: #4ade80 !important; }
 
/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(13, 27, 42, 0.6);
    border-radius: 10px;
    padding: 4px;
    gap: 4px;
}
.stTabs [data-baseweb="tab"] {
    background: transparent;
    color: #94b8d8;
    border-radius: 8px;
    font-weight: 500;
    font-size: 0.85rem;
}
.stTabs [aria-selected="true"] {
    background: rgba(100, 180, 255, 0.18) !important;
    color: #64b4ff !important;
}
 
/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #1a5faa, #0d3d82);
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    font-size: 0.88rem;
    letter-spacing: 0.03em;
    padding: 0.5rem 1.4rem;
    transition: all 0.2s;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #2070cc, #1a5faa);
    transform: translateY(-1px);
    box-shadow: 0 4px 16px rgba(100, 180, 255, 0.25);
}
 
/* ── Section headers ── */
.section-header {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.2rem;
    font-weight: 700;
    color: #64b4ff;
    letter-spacing: -0.01em;
    margin-bottom: 0.6rem;
    display: flex;
    align-items: center;
    gap: 8px;
}
 
/* ── Info box ── */
.info-box {
    background: rgba(100, 180, 255, 0.07);
    border: 1px solid rgba(100, 180, 255, 0.18);
    border-radius: 10px;
    padding: 1rem 1.2rem;
    font-size: 0.88rem;
    color: #b8d4f0;
    line-height: 1.6;
}
 
/* ── Prediction badge ── */
.prediction-badge {
    background: linear-gradient(135deg, #0a3d6e, #1a5faa);
    border: 1px solid rgba(100, 180, 255, 0.4);
    border-radius: 16px;
    padding: 1.4rem 1.8rem;
    text-align: center;
}
.prediction-badge .label {
    font-size: 0.75rem;
    color: #64b4ff;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}
.prediction-badge .value {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2.6rem;
    font-weight: 700;
    color: #ffffff;
    margin: 4px 0;
}
.prediction-badge .sub {
    font-size: 0.8rem;
    color: #94b8d8;
}
 
/* ── Search input ── */
input[type="text"] {
    background: rgba(26, 54, 93, 0.5) !important;
    border: 1px solid rgba(100, 180, 255, 0.2) !important;
    border-radius: 8px !important;
    color: #e8f0fe !important;
}
 
/* ── Divider ── */
hr {
    border-color: rgba(100, 180, 255, 0.1) !important;
}
 
/* ── Expander ── */
details {
    background: rgba(13, 27, 42, 0.5) !important;
    border: 1px solid rgba(100, 180, 255, 0.12) !important;
    border-radius: 10px !important;
}
</style>
""", unsafe_allow_html=True)
 
# ─────────────────────────────────────────────
# CONSTANTS & SYNTHETIC DATA HELPERS
# ─────────────────────────────────────────────
COUNTRIES = [
    "USA", "China", "India", "Brazil", "Germany", "France", "UK",
    "Japan", "Australia", "Canada", "Mexico", "Indonesia", "Nigeria",
    "Russia", "South Africa", "Argentina", "Italy", "Spain",
    "South Korea", "Turkey"
]
FOOD_TYPES = [
    "Fruits", "Vegetables", "Cereals", "Dairy",
    "Meat", "Seafood", "Bakery", "Prepared Meals"
]
YEARS = list(range(2015, 2031))
 
# Country → region mapping
REGION_MAP = {
    "USA": "North America", "Canada": "North America", "Mexico": "Latin America",
    "Brazil": "Latin America", "Argentina": "Latin America",
    "UK": "Europe", "Germany": "Europe", "France": "Europe",
    "Italy": "Europe", "Spain": "Europe",
    "China": "Asia", "India": "Asia", "Japan": "Asia",
    "South Korea": "Asia", "Indonesia": "Asia", "Turkey": "Asia",
    "Australia": "Oceania",
    "Nigeria": "Africa", "South Africa": "Africa",
    "Russia": "Europe"
}
 
# Country-level waste scale factors (synthetic)
COUNTRY_SCALE = {
    "USA": 1.0, "China": 1.2, "India": 0.85, "Brazil": 0.75,
    "Germany": 0.65, "France": 0.62, "UK": 0.60, "Japan": 0.70,
    "Australia": 0.55, "Canada": 0.58, "Mexico": 0.52, "Indonesia": 0.80,
    "Nigeria": 0.45, "Russia": 0.72, "South Africa": 0.42,
    "Argentina": 0.48, "Italy": 0.60, "Spain": 0.57,
    "South Korea": 0.63, "Turkey": 0.55
}
 
FOOD_PRICE = {  # USD per tonne (rough synthetic)
    "Meat": 4800, "Seafood": 5200, "Dairy": 1800, "Prepared Meals": 3200,
    "Bakery": 1500, "Fruits": 900, "Vegetables": 700, "Cereals": 400
}
 
 
def synthetic_loss(country, year, food_type, waste_tonnes):
    """Deterministic synthetic loss calculation (mirrors model logic)."""
    base = waste_tonnes * FOOD_PRICE[food_type] / 1_000_000  # million USD
    country_factor = COUNTRY_SCALE.get(country, 0.6)
    year_factor = 1 + (year - 2015) * 0.015  # 1.5% annual inflation trend
    return round(base * country_factor * year_factor, 4)
 
 
@st.cache_resource
def load_model():
    try:
        return joblib.load("models/model.joblib")
    except Exception:
        return None
 
 
pipeline = load_model()
 
 
def predict(country, year, food_type, waste_tonnes):
    if pipeline:
        df = pd.DataFrame([{
            "country": country, "year": year,
            "food_type": food_type, "waste_tonnes": waste_tonnes
        }])
        return float(pipeline.predict(df)[0])
    return synthetic_loss(country, year, food_type, waste_tonnes)
 
 
# ─────────────────────────────────────────────
# PLOTLY THEME HELPER
# ─────────────────────────────────────────────
PLOTLY_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter", color="#94b8d8", size=12),
    title_font=dict(family="Space Grotesk", color="#e8f0fe", size=15),
    legend=dict(bgcolor="rgba(13,27,42,0.6)", bordercolor="rgba(100,180,255,0.15)", borderwidth=1),
    colorway=["#64b4ff", "#4ade80", "#f97316", "#a78bfa", "#fb7185",
              "#34d399", "#fbbf24", "#60a5fa"],
    xaxis=dict(gridcolor="rgba(100,180,255,0.07)", linecolor="rgba(100,180,255,0.15)"),
    yaxis=dict(gridcolor="rgba(100,180,255,0.07)", linecolor="rgba(100,180,255,0.15)"),
    margin=dict(l=10, r=10, t=40, b=10)
)
 
 
def apply_theme(fig):
    fig.update_layout(**PLOTLY_LAYOUT)
    return fig
 
 
# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🌾 FoodWaste Forecaster")
    st.caption("Economic Loss Intelligence Platform")
    st.divider()
 
    st.markdown("### 📋 Prediction Inputs")
 
    country = st.selectbox("Country", COUNTRIES, index=0)
    year = st.slider("Year", 2015, 2030, 2024)
    food_type = st.selectbox("Food Type", FOOD_TYPES)
    waste_tonnes = st.number_input(
        "Waste Tonnes", min_value=10.0, max_value=5000.0, value=300.0, step=10.0
    )
 
    st.divider()
 
    # Quick country search
    st.markdown("### 🔍 Country Search")
    search_query = st.text_input("Search country", placeholder="e.g. India")
    if search_query:
        matches = [c for c in COUNTRIES if search_query.lower() in c.lower()]
        if matches:
            st.success(f"Found: {', '.join(matches)}")
        else:
            st.warning("No match found.")
 
    st.divider()
    st.markdown("### ⚙️ Dashboard Settings")
    show_raw = st.toggle("Show raw data tables", value=False)
    chart_height = st.select_slider("Chart height", options=[300, 360, 420, 480], value=360)
    color_scale = st.selectbox("Map color scale", ["Blues", "Viridis", "Plasma", "YlOrRd"], index=0)
 
    st.divider()
    st.caption("⚠️ Synthetic dataset — demo only.")
    st.caption(f"Last run: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}")
 
 
# ─────────────────────────────────────────────
# MAIN HEADER
# ─────────────────────────────────────────────
st.markdown("""
<div style='margin-bottom:1.2rem'>
    <div style='font-family:Space Grotesk,sans-serif;font-size:2rem;font-weight:700;
                color:#ffffff;line-height:1.1'>
        🌾 Food Waste Economic Loss Forecaster
    </div>
    <div style='color:#64b4ff;font-size:0.9rem;margin-top:4px'>
        Predict · Analyze · Compare · Explore
    </div>
</div>
""", unsafe_allow_html=True)
 
# Live prediction (always visible)
prediction = predict(country, year, food_type, waste_tonnes)
delta_prev = predict(country, year - 1, food_type, waste_tonnes)
delta_pct = ((prediction - delta_prev) / delta_prev * 100) if delta_prev else 0
 
m1, m2, m3, m4 = st.columns(4)
m1.metric("💰 Predicted Loss", f"${prediction:.3f}M", f"{delta_pct:+.1f}% vs prev yr")
m2.metric("📦 Waste Input", f"{waste_tonnes:,.0f} t")
m3.metric("🌍 Country", country)
m4.metric("🍎 Food Type", food_type)
 
st.divider()
 
# ─────────────────────────────────────────────
# TABS
# ─────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🎯 Prediction",
    "📊 Country Analysis",
    "📈 Trends",
    "🌍 Global Map",
    "🔍 Explorer"
])
 
 
# ══════════════════════════════════════════════
# TAB 1 — PREDICTION
# ══════════════════════════════════════════════
with tab1:
    col_pred, col_detail = st.columns([1, 1.6], gap="large")
 
    with col_pred:
        st.markdown('<div class="section-header">💰 Prediction Result</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="prediction-badge">
            <div class="label">Predicted Economic Loss</div>
            <div class="value">${prediction:.4f}M</div>
            <div class="sub">{country} · {food_type} · {year}</div>
        </div>
        """, unsafe_allow_html=True)
 
        st.markdown("<br>", unsafe_allow_html=True)
 
        # Input summary
        st.markdown('<div class="info-box">', unsafe_allow_html=True)
        st.markdown(f"""
        | Parameter | Value |
        |-----------|-------|
        | 🌍 Country | {country} |
        | 📅 Year | {year} |
        | 🍎 Food Type | {food_type} |
        | ⚖️ Waste Tonnes | {waste_tonnes:,.1f} t |
        | 🗺️ Region | {REGION_MAP[country]} |
        | 💲 Est. Price/Tonne | ${FOOD_PRICE[food_type]:,} |
        """)
        st.markdown('</div>', unsafe_allow_html=True)
 
    with col_detail:
        st.markdown('<div class="section-header">📊 Sensitivity — Waste Tonnes</div>', unsafe_allow_html=True)
 
        # Sensitivity chart: loss vs waste_tonnes
        tonnes_range = np.linspace(10, 5000, 60)
        sens_vals = [predict(country, year, food_type, t) for t in tonnes_range]
        fig_sens = go.Figure()
        fig_sens.add_trace(go.Scatter(
            x=tonnes_range, y=sens_vals,
            mode="lines", line=dict(color="#64b4ff", width=2.5),
            fill="tozeroy", fillcolor="rgba(100,180,255,0.07)",
            name="Predicted Loss"
        ))
        fig_sens.add_vline(x=waste_tonnes, line=dict(color="#f97316", dash="dash", width=1.5))
        fig_sens.add_annotation(x=waste_tonnes, y=max(sens_vals) * 0.85,
                                text=f"  {waste_tonnes:.0f} t → ${prediction:.3f}M",
                                font=dict(color="#f97316", size=11), showarrow=False, xanchor="left")
        fig_sens.update_layout(
            height=chart_height,
            xaxis_title="Waste Tonnes",
            yaxis_title="Loss (Million USD)",
            showlegend=False,
            **PLOTLY_LAYOUT
        )
        st.plotly_chart(fig_sens, use_container_width='stretch')
 
    st.divider()
 
    # Side-by-side: food type comparison & year comparison
    col_ft, col_yr = st.columns(2)
 
    with col_ft:
        st.markdown('<div class="section-header">🍎 All Food Types (current inputs)</div>', unsafe_allow_html=True)
        ft_losses = {ft: predict(country, year, ft, waste_tonnes) for ft in FOOD_TYPES}
        ft_df = pd.DataFrame(list(ft_losses.items()), columns=["Food Type", "Loss (M USD)"]).sort_values("Loss (M USD)", ascending=True)
        fig_ft = px.bar(ft_df, x="Loss (M USD)", y="Food Type", orientation="h",
                        color="Loss (M USD)", color_continuous_scale=color_scale,
                        height=chart_height)
        fig_ft.update_traces(texttemplate="$%{x:.3f}M", textposition="outside",
                             textfont=dict(size=10, color="#e8f0fe"))
        apply_theme(fig_ft)
        fig_ft.update_layout(coloraxis_showscale=False, yaxis_title="", xaxis_title="Loss (Million USD)")
        st.plotly_chart(fig_ft, width='stretch')
 
    with col_yr:
        st.markdown('<div class="section-header">📅 Year Trend (2015–2030)</div>', unsafe_allow_html=True)
        yr_losses = [predict(country, y, food_type, waste_tonnes) for y in YEARS]
        fig_yr = go.Figure()
        fig_yr.add_trace(go.Scatter(
            x=YEARS, y=yr_losses, mode="lines+markers",
            line=dict(color="#4ade80", width=2.5),
            marker=dict(size=6, color="#4ade80"),
            fill="tozeroy", fillcolor="rgba(74,222,128,0.07)"
        ))
        fig_yr.add_vline(x=year, line=dict(color="#f97316", dash="dot", width=1.5))
        fig_yr.update_layout(height=chart_height, xaxis_title="Year",
                              yaxis_title="Loss (Million USD)", showlegend=False, **PLOTLY_LAYOUT)
        st.plotly_chart(fig_yr, width='stretch')
 
    # Feature importance (if image exists)
    with st.expander("📌 Feature Importance Chart", expanded=False):
        try:
            img = Image.open("models/feature_importance.png")
            st.image(img, width='stretch')
        except Exception:
            st.info("Feature importance chart not found — `models/feature_importance.png` missing.")
 
 
# ══════════════════════════════════════════════
# TAB 2 — COUNTRY ANALYSIS
# ══════════════════════════════════════════════
with tab2:
    st.markdown('<div class="section-header">🌍 Country Comparison Dashboard</div>', unsafe_allow_html=True)
 
    col_sel, col_opt = st.columns([2, 1])
    with col_sel:
        selected_countries = st.multiselect(
            "Select countries to compare",
            COUNTRIES,
            default=["USA", "China", "India", "Germany", "Brazil"]
        )
    with col_opt:
        compare_food = st.selectbox("Food type for comparison", FOOD_TYPES, key="compare_food")
        compare_year = st.slider("Year for comparison", 2015, 2030, 2024, key="compare_year")
        compare_tonnes = st.number_input("Waste tonnes", 10.0, 5000.0, 300.0, 50.0, key="compare_tonnes")
 
    if not selected_countries:
        st.warning("Select at least one country.")
    else:
        # Bar chart: loss by country
        country_losses = {c: predict(c, compare_year, compare_food, compare_tonnes)
                          for c in selected_countries}
        c_df = pd.DataFrame(list(country_losses.items()), columns=["Country", "Loss (M USD)"]).sort_values("Loss (M USD)", ascending=False)
 
        col_bar, col_pie = st.columns(2)
        with col_bar:
            st.markdown("**Economic Loss by Country**")
            fig_bar = px.bar(c_df, x="Country", y="Loss (M USD)",
                             color="Loss (M USD)", color_continuous_scale=color_scale,
                             height=chart_height)
            fig_bar.update_traces(texttemplate="$%{y:.3f}M", textposition="outside",
                                  textfont=dict(size=10))
            apply_theme(fig_bar)
            fig_bar.update_layout(coloraxis_showscale=False)
            st.plotly_chart(fig_bar, width='stretch')
 
        with col_pie:
            st.markdown("**Share of Total Loss**")
            fig_pie = px.pie(c_df, names="Country", values="Loss (M USD)",
                             hole=0.42, height=chart_height,
                             color_discrete_sequence=px.colors.sequential.Blues_r)
            apply_theme(fig_pie)
            fig_pie.update_traces(textinfo="label+percent", textfont=dict(size=11))
            st.plotly_chart(fig_pie, width='stretch')
 
        # Multi-country year trend
        st.markdown("**Year-on-Year Trend by Country**")
        trend_data = []
        for c in selected_countries:
            for y in YEARS:
                trend_data.append({"Country": c, "Year": y,
                                   "Loss (M USD)": predict(c, y, compare_food, compare_tonnes)})
        trend_df = pd.DataFrame(trend_data)
        fig_trend = px.line(trend_df, x="Year", y="Loss (M USD)", color="Country",
                            markers=True, height=chart_height)
        apply_theme(fig_trend)
        st.plotly_chart(fig_trend, width='stretch')
 
        # Region grouped bar
        st.markdown("**Loss by Region (selected countries)**")
        c_df["Region"] = c_df["Country"].map(REGION_MAP)
        region_df = c_df.groupby("Region")["Loss (M USD)"].sum().reset_index().sort_values("Loss (M USD)", ascending=False)
        fig_region = px.bar(region_df, x="Region", y="Loss (M USD)", color="Region",
                            height=280)
        apply_theme(fig_region)
        fig_region.update_layout(showlegend=False)
        st.plotly_chart(fig_region, width='stretch')
 
        if show_raw:
            st.dataframe(c_df.style.format({"Loss (M USD)": "${:.4f}"}), width='stretch')
 
 
# ══════════════════════════════════════════════
# TAB 3 — TRENDS
# ══════════════════════════════════════════════
with tab3:
    st.markdown('<div class="section-header">📈 Trend & Forecast Analysis</div>', unsafe_allow_html=True)
 
    col_tl, col_tr = st.columns(2)
    with col_tl:
        trend_country = st.selectbox("Country", COUNTRIES, index=0, key="trend_c")
        trend_food = st.multiselect("Food Types", FOOD_TYPES, default=["Meat", "Vegetables", "Cereals"], key="trend_f")
    with col_tr:
        trend_tonnes = st.slider("Waste tonnes for trend", 50, 2000, 300, 50, key="trend_t")
 
    if trend_food:
        # Multi-line: food type × year
        fig_ml = go.Figure()
        for ft in trend_food:
            vals = [predict(trend_country, y, ft, trend_tonnes) for y in YEARS]
            fig_ml.add_trace(go.Scatter(
                x=YEARS, y=vals, name=ft, mode="lines+markers",
                line=dict(width=2), marker=dict(size=5)
            ))
        # Shade forecast area (2024+)
        fig_ml.add_vrect(x0=2024, x1=2030,
                         fillcolor="rgba(100,180,255,0.05)",
                         layer="below", line_width=0,
                         annotation_text="Forecast →", annotation_position="top left",
                         annotation_font=dict(color="#64b4ff", size=11))
        apply_theme(fig_ml)
        fig_ml.update_layout(height=chart_height, title=f"{trend_country} — Loss Trends by Food Type",
                             xaxis_title="Year", yaxis_title="Loss (Million USD)")
        st.plotly_chart(fig_ml, width='stretch')
    else:
        st.warning("Select at least one food type.")
 
    st.divider()
 
    # Heatmap: food type × year for selected country
    st.markdown("**Heatmap — Food Type × Year**")
    hm_data = []
    for ft in FOOD_TYPES:
        row = [predict(trend_country, y, ft, trend_tonnes) for y in YEARS]
        hm_data.append(row)
 
    fig_hm = go.Figure(go.Heatmap(
        z=hm_data, x=YEARS, y=FOOD_TYPES,
        colorscale=color_scale, showscale=True,
        hovertemplate="Year: %{x}<br>Food: %{y}<br>Loss: $%{z:.3f}M<extra></extra>"
    ))
    apply_theme(fig_hm)
    fig_hm.update_layout(height=chart_height, title=f"{trend_country} — Economic Loss Heatmap (USD Million)")
    st.plotly_chart(fig_hm, width='stretch')
 
    # Stacked area: waste share by food type
    st.markdown("**Stacked Area — Cumulative Loss by Food Type**")
    area_data = {ft: [predict(trend_country, y, ft, trend_tonnes) for y in YEARS] for ft in FOOD_TYPES}
    fig_area = go.Figure()
    for ft, vals in area_data.items():
        fig_area.add_trace(go.Scatter(
            x=YEARS, y=vals, name=ft, stackgroup="one",
            mode="lines", line=dict(width=0.5)
        ))
    apply_theme(fig_area)
    fig_area.update_layout(height=chart_height, title="Stacked Economic Loss by Food Type",
                           xaxis_title="Year", yaxis_title="Cumulative Loss (Million USD)")
    st.plotly_chart(fig_area, width='stretch')
 
    if show_raw:
        hm_df = pd.DataFrame(hm_data, index=FOOD_TYPES, columns=YEARS)
        st.dataframe(hm_df.style.format("${:.3f}M").background_gradient(cmap="Blues"), width='stretch')
 
 
# ══════════════════════════════════════════════
# TAB 4 — GLOBAL MAP
# ══════════════════════════════════════════════
with tab4:
    st.markdown('<div class="section-header">🌍 Global Economic Loss Map</div>', unsafe_allow_html=True)
 
    col_m1, col_m2, col_m3 = st.columns(3)
    with col_m1:
        map_year = st.slider("Year", 2015, 2030, 2024, key="map_year")
    with col_m2:
        map_food = st.selectbox("Food Type", FOOD_TYPES, key="map_food")
    with col_m3:
        map_tonnes = st.number_input("Waste Tonnes", 10.0, 5000.0, 300.0, 50.0, key="map_tonnes")
 
    map_data = [{"Country": c, "Loss": predict(c, map_year, map_food, map_tonnes),
                 "Region": REGION_MAP[c]} for c in COUNTRIES]
    map_df = pd.DataFrame(map_data)
 
    # Choropleth
    fig_map = px.choropleth(
        map_df, locations="Country", locationmode="country names",
        color="Loss", hover_name="Country",
        hover_data={"Loss": ":.3f", "Region": True},
        color_continuous_scale=color_scale,
        title=f"Economic Loss by Country — {map_food}, {map_year}"
    )
    apply_theme(fig_map)
    fig_map.update_layout(
        height=480, geo=dict(bgcolor="rgba(0,0,0,0)", lakecolor="rgba(0,0,0,0)",
                             landcolor="rgba(26,54,93,0.3)", showframe=False,
                             coastlinecolor="rgba(100,180,255,0.2)"),
        coloraxis_colorbar=dict(title="Loss (M USD)", tickprefix="$", ticksuffix="M")
    )
    st.plotly_chart(fig_map, width='stretch')
 
    col_rank, col_bubble = st.columns(2)
    with col_rank:
        st.markdown("**Country Ranking**")
        rank_df = map_df.sort_values("Loss", ascending=False).reset_index(drop=True)
        rank_df.index += 1
        rank_df["Loss"] = rank_df["Loss"].map(lambda x: f"${x:.4f}M")
        st.dataframe(rank_df, width='stretch', height=300)
 
    with col_bubble:
        st.markdown("**Loss vs Waste Tonnes (Bubble)**")
        bubble_data = [{
            "Country": c,
            "Waste Tonnes": COUNTRY_SCALE[c] * map_tonnes,
            "Loss": predict(c, map_year, map_food, map_tonnes),
            "Region": REGION_MAP[c]
        } for c in COUNTRIES]
        b_df = pd.DataFrame(bubble_data)
        fig_bubble = px.scatter(b_df, x="Waste Tonnes", y="Loss", color="Region",
                                size="Loss", hover_name="Country",
                                height=300, size_max=35)
        apply_theme(fig_bubble)
        fig_bubble.update_layout(xaxis_title="Effective Waste Tonnes", yaxis_title="Loss (M USD)")
        st.plotly_chart(fig_bubble, width='stretch')
 
 
# ══════════════════════════════════════════════
# TAB 5 — EXPLORER / SEARCH
# ══════════════════════════════════════════════
with tab5:
    st.markdown('<div class="section-header">🔍 Data Explorer & Scenario Search</div>', unsafe_allow_html=True)
 
    col_s1, col_s2 = st.columns([2, 1])
    with col_s1:
        search_text = st.text_input("🔎 Search scenarios (country, food type, or region)", placeholder="e.g. India Meat or Europe")
 
    with col_s2:
        min_loss = st.number_input("Min loss (M USD)", 0.0, 100.0, 0.0, 0.5)
        max_loss = st.number_input("Max loss (M USD)", 0.0, 500.0, 500.0, 1.0)
 
    # Build full grid for explorer
    @st.cache_data
    def build_explorer_data():
        rows = []
        for c in COUNTRIES:
            for ft in FOOD_TYPES:
                for y in [2018, 2020, 2022, 2024, 2026, 2028, 2030]:
                    loss = predict(c, y, ft, 300)
                    rows.append({
                        "Country": c, "Region": REGION_MAP[c],
                        "Food Type": ft, "Year": y,
                        "Loss (M USD)": loss
                    })
        return pd.DataFrame(rows)
 
    with st.spinner("Loading scenario data…"):
        explorer_df = build_explorer_data()
 
    # Apply filters
    filtered = explorer_df[
        (explorer_df["Loss (M USD)"] >= min_loss) &
        (explorer_df["Loss (M USD)"] <= max_loss)
    ]
 
    if search_text:
        q = search_text.lower()
        mask = (
            filtered["Country"].str.lower().str.contains(q) |
            filtered["Food Type"].str.lower().str.contains(q) |
            filtered["Region"].str.lower().str.contains(q)
        )
        filtered = filtered[mask]
 
    st.caption(f"Showing **{len(filtered):,}** scenarios")
 
    col_ex_chart, col_ex_tbl = st.columns([1.5, 1])
 
    with col_ex_chart:
        # Box plot: loss distribution by food type
        st.markdown("**Loss Distribution by Food Type**")
        fig_box = px.box(filtered, x="Food Type", y="Loss (M USD)",
                         color="Food Type", height=chart_height)
        apply_theme(fig_box)
        fig_box.update_layout(showlegend=False)
        st.plotly_chart(fig_box, width='stretch')
 
    with col_ex_tbl:
        st.markdown("**Top 20 Highest-Loss Scenarios**")
        top20 = filtered.sort_values("Loss (M USD)", ascending=False).head(20).reset_index(drop=True)
        top20.index += 1
        top20["Loss (M USD)"] = top20["Loss (M USD)"].map(lambda x: f"${x:.4f}M")
        st.dataframe(top20, width='stretch', height=chart_height)
 
    # Grouped bar: region × food type
    st.markdown("**Average Loss by Region & Food Type**")
    pivot = filtered.groupby(["Region", "Food Type"])["Loss (M USD)"].mean().reset_index()
    fig_grp = px.bar(pivot, x="Region", y="Loss (M USD)", color="Food Type",
                     barmode="group", height=chart_height)
    apply_theme(fig_grp)
    st.plotly_chart(fig_grp, width='stretch')
 
    # Violin
    st.markdown("**Loss Distribution by Year**")
    filtered["Year"] = filtered["Year"].astype(str)
    fig_vio = px.violin(filtered, x="Year", y="Loss (M USD)",
                        color="Year", box=True, height=chart_height)
    apply_theme(fig_vio)
    fig_vio.update_layout(showlegend=False)
    st.plotly_chart(fig_vio, width='stretch')
 
    if show_raw:
        st.dataframe(filtered.style.format({"Loss (M USD)": "${:.4f}"}), width='stretch')
 
    # CSV download
    csv_data = filtered.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Download filtered scenarios as CSV",
                       data=csv_data, file_name="food_waste_scenarios.csv",
                       mime="text/csv")
 
# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.divider()
st.markdown("""
<div style='text-align:center; color:#4a6fa5; font-size:0.78rem; padding:0.5rem 0'>
    ⚠️ This app uses a synthetic dataset for demonstration purposes only. &nbsp;|&nbsp;
    Food Waste Economic Loss Forecaster &nbsp;|&nbsp;
    Built with Streamlit & Plotly
</div>
""", unsafe_allow_html=True)
