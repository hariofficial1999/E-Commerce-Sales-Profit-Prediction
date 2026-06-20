
# ╔══════════════════════════════════════════════════════════════════════════════╗
# ║         E-Commerce Sales ML Prediction App  ·  Streamlit                   ║
# ║         Models: RandomForestRegressor + RandomForestClassifier              ║
# ╚══════════════════════════════════════════════════════════════════════════════╝

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import plotly.graph_objects as go
import plotly.express as px
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import Pipeline

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Sales ML Predictor",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Global CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif !important; }

/* ── App Background ── */
.stApp {
    background: linear-gradient(135deg, #020817 0%, #0f172a 50%, #0a0f1e 100%);
    min-height: 100vh;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1b2e 0%, #111827 100%);
    border-right: 1px solid rgba(99,102,241,0.2);
}
section[data-testid="stSidebar"] * { color: #e2e8f0 !important; }
section[data-testid="stSidebar"] .stSelectbox label,
section[data-testid="stSidebar"] .stNumberInput label {
    color: #94a3b8 !important;
    font-size: 0.78rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.06em !important;
    text-transform: uppercase !important;
}

/* ── Number & Select inputs ── */
section[data-testid="stSidebar"] input,
section[data-testid="stSidebar"] select,
section[data-testid="stSidebar"] [data-baseweb="select"] {
    background: rgba(30,41,59,0.8) !important;
    border: 1px solid rgba(99,102,241,0.3) !important;
    border-radius: 8px !important;
    color: #f1f5f9 !important;
}
section[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: rgba(30,41,59,0.9) !important;
    border: 1px solid rgba(99,102,241,0.3) !important;
    border-radius: 8px !important;
}

/* ── Predict Button ── */
section[data-testid="stSidebar"] .stButton > button {
    background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    padding: 0.75rem !important;
    letter-spacing: 0.04em !important;
    box-shadow: 0 4px 20px rgba(99,102,241,0.4) !important;
    transition: all 0.3s ease !important;
}
section[data-testid="stSidebar"] .stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 28px rgba(99,102,241,0.6) !important;
}

/* ── Main area text ── */
.stApp h1, .stApp h2, .stApp h3 { color: #f1f5f9 !important; }
.stApp p, .stApp li { color: #cbd5e1 !important; }

/* ── Metric cards ── */
[data-testid="metric-container"] {
    background: rgba(30,41,59,0.6) !important;
    border: 1px solid rgba(99,102,241,0.2) !important;
    border-radius: 12px !important;
    padding: 1rem !important;
}
[data-testid="metric-container"] label { color: #94a3b8 !important; font-size: 0.75rem !important; }
[data-testid="metric-container"] [data-testid="stMetricValue"] { color: #f1f5f9 !important; font-weight: 700 !important; }

/* ── Divider ── */
hr { border-color: rgba(99,102,241,0.2) !important; }

/* ── Dataframe ── */
.stDataFrame { border: 1px solid rgba(99,102,241,0.2) !important; border-radius: 12px !important; }

/* ── Info / Success / Error boxes ── */
.stAlert { border-radius: 12px !important; border: none !important; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #0f172a; }
::-webkit-scrollbar-thumb { background: #6366f1; border-radius: 3px; }

/* ── Result Cards ── */
.result-card {
    background: linear-gradient(135deg, rgba(99,102,241,0.15), rgba(139,92,246,0.1));
    border: 1px solid rgba(99,102,241,0.35);
    border-radius: 20px;
    padding: 2rem;
    text-align: center;
    position: relative;
    overflow: hidden;
}
.result-card::before {
    content: '';
    position: absolute; top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, #6366f1, #8b5cf6, #ec4899);
}
.result-card-label {
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #94a3b8;
    margin-bottom: 0.75rem;
}
.result-card-value {
    font-size: 2.8rem;
    font-weight: 900;
    line-height: 1.1;
    margin-bottom: 0.5rem;
}
.profit-green  { color: #34d399; text-shadow: 0 0 20px rgba(52,211,153,0.4); }
.profit-red    { color: #f87171; text-shadow: 0 0 20px rgba(248,113,113,0.4); }
.badge {
    display: inline-block;
    padding: 0.35rem 1.2rem;
    border-radius: 999px;
    font-size: 0.85rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    margin-top: 0.5rem;
}
.badge-profit  { background: rgba(52,211,153,0.18); color: #34d399; border: 1px solid rgba(52,211,153,0.4); }
.badge-loss    { background: rgba(248,113,113,0.18); color: #f87171; border: 1px solid rgba(248,113,113,0.4); }
.badge-neutral { background: rgba(251,191,36,0.18);  color: #fbbf24; border: 1px solid rgba(251,191,36,0.4); }

/* ── Summary row pills ── */
.pill-row { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 1rem; }
.pill {
    background: rgba(30,41,59,0.8);
    border: 1px solid rgba(99,102,241,0.25);
    border-radius: 999px;
    padding: 0.3rem 0.9rem;
    font-size: 0.78rem;
    color: #cbd5e1;
    font-weight: 500;
}
.pill span { color: #a78bfa; font-weight: 700; }

/* ── Model pills ── */
.model-badge {
    display: inline-flex; align-items: center; gap: 0.4rem;
    background: rgba(99,102,241,0.12);
    border: 1px solid rgba(99,102,241,0.3);
    border-radius: 999px;
    padding: 0.25rem 0.8rem;
    font-size: 0.75rem;
    color: #a5b4fc;
    font-weight: 600;
    margin: 0.15rem;
}

/* ── Section headings ── */
.section-title {
    font-size: 1.1rem;
    font-weight: 700;
    color: #e2e8f0;
    margin: 1.5rem 0 0.75rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.section-title::after {
    content: '';
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, rgba(99,102,241,0.4), transparent);
    margin-left: 0.5rem;
}

/* ── Hero header ── */
.hero-header {
    background: linear-gradient(135deg, rgba(99,102,241,0.12) 0%, rgba(139,92,246,0.08) 100%);
    border: 1px solid rgba(99,102,241,0.2);
    border-radius: 20px;
    padding: 2rem 2.5rem;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}
.hero-header::after {
    content: '🤖';
    position: absolute;
    right: 2rem; top: 50%;
    transform: translateY(-50%);
    font-size: 5rem;
    opacity: 0.08;
}

/* ── Idle placeholder ── */
.idle-box {
    background: rgba(15,23,42,0.6);
    border: 2px dashed rgba(99,102,241,0.25);
    border-radius: 20px;
    padding: 4rem 2rem;
    text-align: center;
}
.idle-icon { font-size: 4rem; margin-bottom: 1rem; }
.idle-title { font-size: 1.25rem; font-weight: 700; color: #e2e8f0; margin-bottom: 0.5rem; }
.idle-sub { font-size: 0.9rem; color: #64748b; }

/* ── Step badges in sidebar ── */
.step-badge {
    display: inline-flex; align-items: center; justify-content: center;
    width: 22px; height: 22px;
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    border-radius: 50%;
    font-size: 0.65rem;
    font-weight: 800;
    color: white;
    margin-right: 0.4rem;
    flex-shrink: 0;
}
</style>
""", unsafe_allow_html=True)


# ─── Hard-coded dropdown values from dataset ──────────────────────────────────
HARDCODED_DROPDOWNS = {
    "Category"    : ["Clothing", "Electronics", "Furniture"],
    "Sub-Category": [
        "Accessories", "Bookcases", "Chairs", "Electronic Games",
        "Furnishings", "Hankerchief", "Kurti", "Leggings",
        "Phones", "Printers", "Saree", "Shirt", "Skirt",
        "Stole", "T-shirt", "Tables", "Trousers"
    ],
    "PaymentMode" : ["COD", "Credit Card", "Debit Card", "EMI", "UPI"],
    "State"       : [
        "Andhra Pradesh", "Bihar", "Delhi", "Goa", "Gujarat",
        "Haryana", "Himachal Pradesh", "Jammu and Kashmir",
        "Karnataka", "Kerala", "Madhya Pradesh", "Maharashtra",
        "Nagaland", "Punjab", "Rajasthan", "Sikkim",
        "Tamil Nadu", "Uttar Pradesh", "West Bengal"
    ],
    "City"        : [
        "Ahmedabad", "Amritsar", "Bangalore", "Bhopal", "Chandigarh",
        "Chennai", "Delhi", "Gangtok", "Goa", "Hyderabad",
        "Indore", "Jaipur", "Kashmir", "Kohima", "Kolkata",
        "Lucknow", "Mathura", "Mumbai", "Patna", "Prayagraj",
        "Pune", "Simla", "Surat", "Thiruvananthapuram", "Udaipur"
    ],
}


# ─── Load models ─────────────────────────────────────────────────────────────
@st.cache_resource(show_spinner=False)
def load_models():
    reg_model = joblib.load("regression_model.pkl")
    clf_model = joblib.load("classification_model.pkl")
    # Try loading saved dropdowns; fall back to hardcoded
    try:
        dropdowns = joblib.load("dropdown_values.pkl")
    except FileNotFoundError:
        dropdowns = HARDCODED_DROPDOWNS
    return reg_model, clf_model, dropdowns


# ─── Check model files exist ──────────────────────────────────────────────────
MODELS_EXIST = os.path.exists("regression_model.pkl") and os.path.exists("classification_model.pkl")

if MODELS_EXIST:
    try:
        reg_model, clf_model, dropdowns = load_models()
        LOAD_OK = True
    except Exception as e:
        LOAD_OK = False
        LOAD_ERROR = str(e)
else:
    LOAD_OK = False
    LOAD_ERROR = "Model .pkl files not found."


# ══════════════════════════════════════════════════════════════════════════════
# ── HERO HEADER ──────────────────────────────────────────────────────────────
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="hero-header">
    <div style="display:flex; align-items:center; gap:1rem; margin-bottom:0.5rem;">
        <div style="font-size:2rem;">🤖</div>
        <div>
            <div style="font-size:1.6rem; font-weight:900; color:#f1f5f9; line-height:1.1;">
                E-Commerce Sales ML Predictor
            </div>
            <div style="font-size:0.9rem; color:#64748b; margin-top:0.3rem;">
                Predict <strong style="color:#a78bfa;">Profit</strong> and
                <strong style="color:#34d399;">Profit Status</strong> for any order using Machine Learning
            </div>
        </div>
    </div>
    <div style="margin-top:1rem;">
        <span class="model-badge">🌲 RandomForestRegressor</span>
        <span class="model-badge">🌲 RandomForestClassifier</span>
        <span class="model-badge">⚙️ Scikit-learn Pipeline</span>
        <span class="model-badge">🔢 OneHotEncoder</span>
    </div>
</div>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# ── MODEL NOT FOUND WARNING ──────────────────────────────────────────────────
# ══════════════════════════════════════════════════════════════════════════════
if not LOAD_OK:
    st.markdown("""
    <div style="
        background: rgba(248,113,113,0.1);
        border: 1px solid rgba(248,113,113,0.4);
        border-radius: 16px; padding: 1.5rem; margin-bottom: 1rem;
    ">
        <div style="font-size:1.1rem; font-weight:700; color:#f87171; margin-bottom:0.5rem;">
            ⚠️ Model Files Not Found
        </div>
        <div style="color:#fca5a5; font-size:0.9rem; line-height:1.6;">
            Please run the <strong>ML_Sales_Analysis.ipynb</strong> notebook first (Steps 1–12)
            to train and save the models. The following files are required:
            <ul style="margin-top:0.5rem;">
                <li><code>regression_model.pkl</code></li>
                <li><code>classification_model.pkl</code></li>
                <li><code>dropdown_values.pkl</code></li>
            </ul>
        </div>
    </div>
    """, unsafe_allow_html=True)

    with st.expander("📋 Quick Setup Instructions"):
        st.markdown("""
        **Step 1** — Open `ML_Sales_Analysis.ipynb` in Jupyter Notebook or VS Code

        **Step 2** — Run all cells from Step 1 to Step 12

        **Step 3** — Come back here and run: `streamlit run ml_app.py`
        """)
    st.stop()


# ══════════════════════════════════════════════════════════════════════════════
# ── SIDEBAR ──────────────────────────────────────────────────────────────────
# ══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding: 1rem 0 0.5rem;">
        <div style="font-size:2rem;">🛒</div>
        <div style="font-size:1rem; font-weight:800; color:#e2e8f0; letter-spacing:0.04em;">
            Order Details
        </div>
        <div style="font-size:0.75rem; color:#64748b; margin-top:0.25rem;">
            Fill in all fields and click Predict
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # ── Numerical Inputs ──────────────────────────────────────────────────────
    st.markdown("<div style='font-size:0.7rem; color:#6366f1; font-weight:700; letter-spacing:0.1em; text-transform:uppercase; margin-bottom:0.25rem;'>💰 Financial Details</div>", unsafe_allow_html=True)

    amount = st.number_input(
        "Amount (₹)",
        min_value=1,
        max_value=100_000,
        value=2000,
        step=50,
        help="Total sale amount of the order in Rupees"
    )
    quantity = st.number_input(
        "Quantity",
        min_value=1,
        max_value=20,
        value=5,
        step=1,
        help="Number of items in the order"
    )

    st.divider()

    # ── Category Dropdowns ────────────────────────────────────────────────────
    st.markdown("<div style='font-size:0.7rem; color:#6366f1; font-weight:700; letter-spacing:0.1em; text-transform:uppercase; margin-bottom:0.25rem;'>🏷️ Product Details</div>", unsafe_allow_html=True)

    category = st.selectbox(
        "Category",
        options=dropdowns["Category"],
        help="Main product category"
    )
    sub_cat = st.selectbox(
        "Sub-Category",
        options=dropdowns["Sub-Category"],
        help="Product sub-category"
    )

    st.divider()

    # ── Payment ───────────────────────────────────────────────────────────────
    st.markdown("<div style='font-size:0.7rem; color:#6366f1; font-weight:700; letter-spacing:0.1em; text-transform:uppercase; margin-bottom:0.25rem;'>💳 Payment</div>", unsafe_allow_html=True)

    payment = st.selectbox(
        "Payment Mode",
        options=dropdowns["PaymentMode"],
        help="Mode of payment used for the order"
    )

    st.divider()

    # ── Location ──────────────────────────────────────────────────────────────
    st.markdown("<div style='font-size:0.7rem; color:#6366f1; font-weight:700; letter-spacing:0.1em; text-transform:uppercase; margin-bottom:0.25rem;'>📍 Location</div>", unsafe_allow_html=True)

    state = st.selectbox(
        "State",
        options=dropdowns["State"],
        help="State where the order was placed"
    )
    city = st.selectbox(
        "City",
        options=dropdowns["City"],
        help="City where the order was placed"
    )

    st.divider()

    # ── Predict Button ────────────────────────────────────────────────────────
    predict_clicked = st.button("🔮  Predict Now", use_container_width=True, type="primary")

    st.markdown("""
    <div style="text-align:center; margin-top:1.5rem; color:#334155; font-size:0.7rem;">
        Powered by RandomForest ML<br>Scikit-learn · Streamlit
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# ── TABS ─────────────────────────────────────────────────────────────────────
# ══════════════════════════════════════════════════════════════════════════════

tab1, tab2, tab3 = st.tabs(["🔮  Order Predictor", "📈  Next Year Revenue Forecast", "👤  Customer Intelligence"])

with tab1:
    predict_clicked = st.session_state.get("predict_clicked", False)

if not predict_clicked:
    # ── Idle state ────────────────────────────────────────────────────────────
    col_idle, col_info = st.columns([3, 2], gap="large")

    with col_idle:
        st.markdown("""
        <div class="idle-box">
            <div class="idle-icon">🎯</div>
            <div class="idle-title">Ready to Predict</div>
            <div class="idle-sub">
                Fill in the order details in the sidebar<br>
                and click <strong>Predict Now</strong> to see results
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col_info:
        st.markdown("#### 📌 What This App Does")
        st.divider()

        st.markdown("🔵 **Regression Model**")
        st.markdown(
            "Predicts the exact **Profit (₹)** for a given order using a "
            "RandomForestRegressor trained on historical sales data."
        )

        st.markdown("🟢 **Classification Model**")
        st.markdown(
            "Predicts the **Profit Status** label — Profit, Loss, or "
            "No Profit No Loss — using a RandomForestClassifier."
        )

        st.divider()
        st.markdown("**Input features used:**")
        st.markdown(
            "`Amount` · `Quantity` · `Category` · `Sub-Category`  \n"
            "`PaymentMode` · `State` · `City`"
        )

        st.divider()
        mc1, mc2, mc3 = st.columns(3)
        mc1.metric("Training Rows", "1,200")
        mc2.metric("Test Rows", "300")
        mc3.metric("Trees", "100")

else:
    # ══════════════════════════════════════════════════════════════════════════
    # ── PREDICTION LOGIC ─────────────────────────────────────────────────────
    # ══════════════════════════════════════════════════════════════════════════
    input_data = pd.DataFrame([{
        "Amount"      : amount,
        "Quantity"    : quantity,
        "Category"    : category,
        "Sub-Category": sub_cat,
        "PaymentMode" : payment,
        "State"       : state,
        "City"        : city,
    }])

    with st.spinner("🤖 Running ML models..."):
        pred_profit = float(reg_model.predict(input_data)[0])
        pred_status = clf_model.predict(input_data)[0]
        proba_arr   = clf_model.predict_proba(input_data)[0]
        classes     = clf_model.classes_

    # ── Determine colors & styles ─────────────────────────────────────────────
    if pred_status == "Profit":
        status_badge  = "badge-profit"
        status_icon   = "✅"
        status_color  = "#34d399"
    elif pred_status == "Loss":
        status_badge  = "badge-loss"
        status_icon   = "❌"
        status_color  = "#f87171"
    else:
        status_badge  = "badge-neutral"
        status_icon   = "⚖️"
        status_color  = "#fbbf24"

    profit_class = "profit-green" if pred_profit >= 0 else "profit-red"
    profit_sign  = "+" if pred_profit >= 0 else ""
    profit_color = "#34d399"   if pred_profit >= 0 else "#f87171"

    # ══════════════════════════════════════════════════════════════════════════
    # ── ORDER SUMMARY ────────────────────────────────────────────────────────
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown("<div class='section-title'>📋 Order Summary</div>", unsafe_allow_html=True)

    pills_html = f"""
    <div class="pill-row">
        <div class="pill">💰 Amount: <span>₹{amount:,}</span></div>
        <div class="pill">📦 Qty: <span>{quantity}</span></div>
        <div class="pill">🏷️ Category: <span>{category}</span></div>
        <div class="pill">📌 Sub-Cat: <span>{sub_cat}</span></div>
        <div class="pill">💳 Payment: <span>{payment}</span></div>
        <div class="pill">🗺️ State: <span>{state}</span></div>
        <div class="pill">🏙️ City: <span>{city}</span></div>
    </div>
    """
    st.markdown(pills_html, unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════════════════════════
    # ── RESULT CARDS ─────────────────────────────────────────────────────────
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown("<div class='section-title'>🎯 Prediction Results</div>", unsafe_allow_html=True)

    card_col1, card_col2 = st.columns(2, gap="large")

    with card_col1:
        st.markdown(f"""
        <div class="result-card">
            <div class="result-card-label">🔵 Predicted Profit</div>
            <div class="result-card-value {profit_class}">
                {profit_sign}₹{abs(pred_profit):,.2f}
            </div>
            <div style="font-size:0.8rem; color:#64748b; margin-top:0.5rem;">
                Regression Model Output
            </div>
            <div style="margin-top:1rem;">
                <span class="badge {'badge-profit' if pred_profit >= 0 else 'badge-loss'}">
                    {'📈 Positive Return' if pred_profit >= 0 else '📉 Negative Return'}
                </span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with card_col2:
        st.markdown(f"""
        <div class="result-card">
            <div class="result-card-label">🟢 Predicted Profit Status</div>
            <div class="result-card-value" style="font-size:4rem; margin:0.5rem 0;">
                {status_icon}
            </div>
            <div style="font-size:0.8rem; color:#64748b; margin-bottom:0.75rem;">
                Classification Model Output
            </div>
            <span class="badge {status_badge}" style="font-size:1rem; padding:0.5rem 1.5rem;">
                {pred_status}
            </span>
        </div>
        """, unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════════════════════════
    # ── CONFIDENCE + GAUGE ───────────────────────────────────────────────────
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown("<div class='section-title'>📊 Model Confidence Analysis</div>", unsafe_allow_html=True)

    chart_col1, chart_col2 = st.columns([3, 2], gap="large")

    with chart_col1:
        # Horizontal bar chart for class probabilities
        prob_pct = [round(p * 100, 1) for p in proba_arr]
        colors_map = {"Profit": "#34d399", "Loss": "#f87171", "No Profit No Loss": "#fbbf24"}
        bar_colors = [colors_map.get(c, "#a78bfa") for c in classes]

        fig_bar = go.Figure(go.Bar(
            x=prob_pct,
            y=list(classes),
            orientation="h",
            marker=dict(
                color=bar_colors,
                line=dict(width=0),
            ),
            text=[f"{p}%" for p in prob_pct],
            textposition="outside",
            textfont=dict(color="#e2e8f0", size=13, family="Inter"),
            hovertemplate="%{y}: %{x:.1f}%<extra></extra>",
        ))
        fig_bar.update_layout(
            title=dict(text="Confidence per Class (%)", font=dict(color="#94a3b8", size=13), x=0),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            xaxis=dict(
                range=[0, 115],
                showgrid=False,
                showticklabels=False,
                zeroline=False,
            ),
            yaxis=dict(
                tickfont=dict(color="#e2e8f0", size=12),
                gridcolor="rgba(99,102,241,0.1)",
            ),
            margin=dict(l=0, r=40, t=35, b=0),
            height=200,
            font=dict(family="Inter"),
        )
        st.plotly_chart(fig_bar, use_container_width=True, config={"displayModeBar": False})

    with chart_col2:
        # Donut / Gauge for top confidence
        top_idx = int(np.argmax(proba_arr))
        top_prob = float(proba_arr[top_idx]) * 100
        top_class = classes[top_idx]
        gauge_color = colors_map.get(top_class, "#a78bfa")

        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=top_prob,
            number=dict(suffix="%", font=dict(color="#f1f5f9", size=28, family="Inter")),
            title=dict(text=f"Top Confidence<br><span style='color:{gauge_color}; font-size:0.9em;'>{top_class}</span>",
                       font=dict(color="#94a3b8", size=12, family="Inter")),
            gauge=dict(
                axis=dict(range=[0, 100], tickcolor="#475569",
                          tickfont=dict(color="#64748b", size=10)),
                bar=dict(color=gauge_color, thickness=0.6),
                bgcolor="rgba(30,41,59,0.5)",
                borderwidth=0,
                steps=[
                    dict(range=[0, 50],  color="rgba(99,102,241,0.08)"),
                    dict(range=[50, 75], color="rgba(99,102,241,0.12)"),
                    dict(range=[75, 100],color="rgba(99,102,241,0.18)"),
                ],
                threshold=dict(
                    line=dict(color="rgba(99,102,241,0.6)", width=2),
                    thickness=0.75,
                    value=75
                ),
            )
        ))
        fig_gauge.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=10, r=10, t=30, b=10),
            height=200,
            font=dict(family="Inter"),
        )
        st.plotly_chart(fig_gauge, use_container_width=True, config={"displayModeBar": False})

    # ══════════════════════════════════════════════════════════════════════════
    # ── INTERPRETATION ───────────────────────────────────────────────────────
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown("<div class='section-title'>💡 Interpretation</div>", unsafe_allow_html=True)

    if pred_profit >= 0 and pred_status == "Profit":
        st.success(f"✅ **Great order!** The model predicts a **profit of ₹{pred_profit:,.2f}** with status classified as **{pred_status}**. The model is **{max(proba_arr)*100:.1f}% confident** in this classification.")
    elif pred_profit < 0 or pred_status == "Loss":
        st.error(f"❌ **Loss-making order.** The model predicts a **loss of ₹{abs(pred_profit):,.2f}** and classifies this as **{pred_status}**. Consider revising the pricing or reducing quantity.")
    else:
        st.warning(f"⚖️ **Break-even order.** The model predicts a profit/loss of **₹{pred_profit:,.2f}** with status **{pred_status}**. The margins are very thin for this order.")

    # ══════════════════════════════════════════════════════════════════════════
    # ── PROBABILITY TABLE ────────────────────────────────────════════════════
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown("<div class='section-title'>📋 Detailed Confidence Breakdown</div>", unsafe_allow_html=True)

    prob_df = pd.DataFrame({
        "Profit Status"   : list(classes),
        "Confidence (%)"  : [f"{p*100:.2f}%" for p in proba_arr],
        "Raw Probability" : [f"{p:.4f}" for p in proba_arr],
        "Prediction"      : ["✅ Predicted" if c == pred_status else "—" for c in classes],
    })
    prob_df = prob_df.sort_values("Confidence (%)", ascending=False).reset_index(drop=True)
    st.dataframe(prob_df, use_container_width=True, hide_index=True)

    # ══════════════════════════════════════════════════════════════════════════
    # ── WHAT-IF ANALYSIS ─────────────────────────────────────────────────────
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown("<div class='section-title'>🔬 What-If Analysis — Amount vs Predicted Profit</div>", unsafe_allow_html=True)
    st.markdown("<div style='font-size:0.82rem; color:#64748b; margin-bottom:0.75rem;'>See how changing the order Amount affects the predicted profit (keeping all other inputs the same).</div>", unsafe_allow_html=True)

    amounts_range = list(range(100, 6000, 200))
    predicted_profits = []
    for amt in amounts_range:
        row = input_data.copy()
        row["Amount"] = amt
        predicted_profits.append(float(reg_model.predict(row)[0]))

    fig_whatif = go.Figure()
    fig_whatif.add_trace(go.Scatter(
        x=amounts_range,
        y=predicted_profits,
        mode="lines+markers",
        line=dict(color="#6366f1", width=2.5),
        marker=dict(color="#a78bfa", size=5, line=dict(color="#6366f1", width=1)),
        fill="tozeroy",
        fillcolor="rgba(99,102,241,0.08)",
        hovertemplate="Amount: ₹%{x:,}<br>Predicted Profit: ₹%{y:,.1f}<extra></extra>",
    ))
    # Highlight current amount
    fig_whatif.add_vline(
        x=amount, line_dash="dash",
        line_color="rgba(251,191,36,0.7)", line_width=1.5
    )
    fig_whatif.add_annotation(
        x=amount, y=pred_profit,
        text=f"  You: ₹{pred_profit:,.0f}",
        showarrow=True, arrowhead=2,
        arrowcolor="#fbbf24", font=dict(color="#fbbf24", size=11),
    )
    # Zero line
    fig_whatif.add_hline(y=0, line_color="rgba(248,113,113,0.4)", line_dash="dot", line_width=1)

    fig_whatif.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(
            title=dict(text="Order Amount (₹)", font=dict(color="#64748b", size=12)),
            tickfont=dict(color="#64748b"), gridcolor="rgba(99,102,241,0.08)",
            showline=False, zeroline=False,
        ),
        yaxis=dict(
            title=dict(text="Predicted Profit (₹)", font=dict(color="#64748b", size=12)),
            tickfont=dict(color="#64748b"), gridcolor="rgba(99,102,241,0.08)",
            showline=False, zeroline=False,
        ),
        margin=dict(l=0, r=0, t=10, b=0),
        height=280,
        font=dict(family="Inter"),
        hovermode="x unified",
    )
    st.plotly_chart(fig_whatif, use_container_width=True, config={"displayModeBar": False})


# ══════════════════════════════════════════════════════════════════════════════
# ── FOOTER ───────────────────────────────────────────────────────────────────
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("<div style='height:2rem;'></div>", unsafe_allow_html=True)
st.divider()
st.markdown("""
<div style="text-align:center; color:#334155; font-size:0.78rem; padding:0.5rem 0 1.5rem;">
    Built with
    <span style="color:#6366f1; font-weight:700;">RandomForest ML</span> ·
    <span style="color:#6366f1; font-weight:700;">Scikit-learn</span> ·
    <span style="color:#6366f1; font-weight:700;">Streamlit</span> ·
    <span style="color:#6366f1; font-weight:700;">Plotly</span>
    &nbsp;|&nbsp; E-Commerce Sales Analysis
</div>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# ── TAB 2 : NEXT YEAR REVENUE FORECAST ───────────────────────────────────────
# ══════════════════════════════════════════════════════════════════════════════
with tab2:

    # ── Load & prepare historical data ───────────────────────────────────────
    @st.cache_data(show_spinner=False)
    def get_historical():
        CSV = "cleaned_sales_analysis(2).csv" if os.path.exists("cleaned_sales_analysis(2).csv") else "cleaned_sales_analysis.csv"
        df = pd.read_csv(CSV)
        df["Order Date"] = pd.to_datetime(df["Order Date"])
        return df

    df_hist = get_historical()

    # Monthly aggregates (2018)
    monthly = (
        df_hist.groupby(df_hist["Order Date"].dt.to_period("M"))
        .agg(Revenue=("Amount", "sum"), Profit=("Profit", "sum"), Orders=("Amount", "count"))
        .reset_index()
    )
    monthly["Month_Num"] = range(1, len(monthly) + 1)
    monthly["Month_Label"] = monthly["Order Date"].dt.strftime("%b %Y").astype(str)

    # Category aggregates
    cat_monthly = (
        df_hist.groupby([df_hist["Order Date"].dt.to_period("M"), "Category"])
        .agg(Revenue=("Amount", "sum"), Profit=("Profit", "sum"))
        .reset_index()
    )
    cat_monthly["Month_Num"] = cat_monthly.groupby("Category").cumcount() + 1
    cat_monthly["Month_Label"] = cat_monthly["Order Date"].dt.strftime("%b").astype(str)

    CATEGORIES  = df_hist["Category"].unique().tolist()
    MONTHS_2019 = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    MONTH_NUMS_NEXT = list(range(13, 25))  # months 13-24 for forecasting

    # ── ML Forecasting helper ─────────────────────────────────────────────────
    def forecast_series(x_train, y_train, x_future, degree=2):
        """Polynomial regression forecast."""
        model = Pipeline([
            ("poly", PolynomialFeatures(degree=degree, include_bias=False)),
            ("lr",   LinearRegression())
        ])
        model.fit(x_train.reshape(-1, 1), y_train)
        preds = model.predict(x_future.reshape(-1, 1))
        return preds, model

    X_hist   = monthly["Month_Num"].values
    X_future = np.array(MONTH_NUMS_NEXT)

    rev_pred,    _ = forecast_series(X_hist, monthly["Revenue"].values,  X_future)
    profit_pred, _ = forecast_series(X_hist, monthly["Profit"].values,   X_future)

    # Clip unrealistic negatives gently
    rev_pred    = np.maximum(rev_pred,    0)
    profit_pred = profit_pred  # keep negative to show loss months honestly

    # Category forecasts
    cat_forecasts = {}
    for cat in CATEGORIES:
        sub = cat_monthly[cat_monthly["Category"] == cat].copy()
        xc  = sub["Month_Num"].values
        yrc = sub["Revenue"].values
        ypc = sub["Profit"].values
        x_fc = np.array(range(13, 25))
        rp, _ = forecast_series(xc, yrc, x_fc, degree=2)
        pp, _ = forecast_series(xc, ypc, x_fc, degree=2)
        cat_forecasts[cat] = {"revenue": np.maximum(rp, 0), "profit": pp}

    # ── KPI Calculations ──────────────────────────────────────────────────────
    total_rev_2018  = int(monthly["Revenue"].sum())
    total_rev_2019  = int(rev_pred.sum())
    total_prof_2018 = int(monthly["Profit"].sum())
    total_prof_2019 = int(profit_pred.sum())
    rev_growth      = ((total_rev_2019 - total_rev_2018) / total_rev_2018) * 100
    prof_growth     = ((total_prof_2019 - total_prof_2018) / abs(total_prof_2018)) * 100 if total_prof_2018 != 0 else 0
    best_month_idx  = int(np.argmax(rev_pred))
    worst_month_idx = int(np.argmin(rev_pred))

    # ══════════════════════════════════════════════════════════════════════════
    # ── PAGE HEADER ──────────────────────────────────────────────────────────
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, rgba(16,185,129,0.12) 0%, rgba(99,102,241,0.08) 100%);
        border: 1px solid rgba(16,185,129,0.25);
        border-radius: 20px; padding: 2rem 2.5rem; margin-bottom: 1.5rem;
        position: relative; overflow: hidden;
    ">
        <div style="font-size:1.6rem; font-weight:900; color:#f1f5f9; margin-bottom:0.4rem;">
            📈 Next Year Revenue Forecast — 2019
        </div>
        <div style="font-size:0.9rem; color:#64748b;">
            ML-powered forecast using <strong style="color:#a78bfa;">Polynomial Regression</strong>
            trained on 2018 monthly sales data · Predicts Revenue &amp; Profit for all 12 months of 2019
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════════════════════════
    # ── KPI ROW ──────────────────────────────────────────────────────────────
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown("<div class='section-title'>📊 2019 Forecast KPIs</div>", unsafe_allow_html=True)

    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("2019 Predicted Revenue",
              f"₹{total_rev_2019:,}",
              delta=f"{rev_growth:+.1f}% vs 2018")
    k2.metric("2019 Predicted Profit",
              f"₹{total_prof_2019:,}",
              delta=f"{prof_growth:+.1f}% vs 2018")
    k3.metric("2018 Actual Revenue",   f"₹{total_rev_2018:,}")
    k4.metric("Best Month (2019)",     MONTHS_2019[best_month_idx],
              delta=f"₹{int(rev_pred[best_month_idx]):,}")
    k5.metric("Weakest Month (2019)",  MONTHS_2019[worst_month_idx],
              delta=f"₹{int(rev_pred[worst_month_idx]):,}")

    st.markdown("<div style='height:0.5rem;'></div>", unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════════════════════════
    # ── MAIN FORECAST CHART ───────────────────────────────────────────────────
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown("<div class='section-title'>📅 Monthly Revenue — 2018 Actual vs 2019 Forecast</div>", unsafe_allow_html=True)

    fig_main = go.Figure()

    # 2018 Actual Revenue
    fig_main.add_trace(go.Scatter(
        x=MONTHS_2019,
        y=monthly["Revenue"].tolist(),
        name="2018 Actual Revenue",
        mode="lines+markers",
        line=dict(color="#6366f1", width=2.5, dash="dot"),
        marker=dict(size=7, color="#a78bfa", line=dict(color="#6366f1", width=1.5)),
        fill="tozeroy",
        fillcolor="rgba(99,102,241,0.06)",
        hovertemplate="2018 %{x}: ₹%{y:,}<extra></extra>",
    ))

    # 2019 Forecast Revenue
    fig_main.add_trace(go.Scatter(
        x=MONTHS_2019,
        y=[int(v) for v in rev_pred],
        name="2019 Forecast Revenue",
        mode="lines+markers",
        line=dict(color="#10b981", width=3),
        marker=dict(size=9, color="#34d399",
                    symbol="diamond",
                    line=dict(color="#10b981", width=1.5)),
        fill="tozeroy",
        fillcolor="rgba(16,185,129,0.08)",
        hovertemplate="2019 Forecast %{x}: ₹%{y:,}<extra></extra>",
    ))

    # 2018 Actual Profit
    fig_main.add_trace(go.Bar(
        x=MONTHS_2019,
        y=monthly["Profit"].tolist(),
        name="2018 Actual Profit",
        marker_color=["rgba(99,102,241,0.5)" if v >= 0 else "rgba(248,113,113,0.5)"
                      for v in monthly["Profit"].tolist()],
        yaxis="y2",
        hovertemplate="2018 Profit %{x}: ₹%{y:,}<extra></extra>",
        width=0.35,
        offset=-0.2,
    ))

    # 2019 Forecast Profit bars
    fig_main.add_trace(go.Bar(
        x=MONTHS_2019,
        y=[int(v) for v in profit_pred],
        name="2019 Forecast Profit",
        marker_color=["rgba(52,211,153,0.6)" if v >= 0 else "rgba(251,113,133,0.6)"
                      for v in profit_pred],
        yaxis="y2",
        hovertemplate="2019 Profit %{x}: ₹%{y:,}<extra></extra>",
        width=0.35,
        offset=0.2,
    ))

    fig_main.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        legend=dict(
            orientation="h", y=1.12, x=0,
            font=dict(color="#94a3b8", size=11),
            bgcolor="rgba(0,0,0,0)",
        ),
        xaxis=dict(
            tickfont=dict(color="#94a3b8", size=11),
            gridcolor="rgba(99,102,241,0.08)",
            showline=False, zeroline=False,
        ),
        yaxis=dict(
            title=dict(text="Revenue (₹)", font=dict(color="#64748b", size=12)),
            tickfont=dict(color="#64748b", size=10),
            gridcolor="rgba(99,102,241,0.08)",
            showline=False, zeroline=False,
        ),
        yaxis2=dict(
            title=dict(text="Profit (₹)", font=dict(color="#64748b", size=12)),
            tickfont=dict(color="#64748b", size=10),
            overlaying="y", side="right",
            showgrid=False, zeroline=True,
            zerolinecolor="rgba(248,113,113,0.3)",
        ),
        barmode="overlay",
        margin=dict(l=0, r=0, t=20, b=0),
        height=360,
        font=dict(family="Inter"),
        hovermode="x unified",
    )
    st.plotly_chart(fig_main, use_container_width=True, config={"displayModeBar": False})

    # ══════════════════════════════════════════════════════════════════════════
    # ── CATEGORY BREAKDOWN ────────────────────────────────────────────────────
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown("<div class='section-title'>🏷️ Category-Wise 2019 Revenue Forecast</div>", unsafe_allow_html=True)

    cc1, cc2, cc3 = st.columns(3)
    cat_colors = {"Clothing": "#f59e0b", "Electronics": "#6366f1", "Furniture": "#10b981"}
    cat_cols   = [cc1, cc2, cc3]

    for idx, cat in enumerate(CATEGORIES):
        frev  = cat_forecasts[cat]["revenue"]
        fprof = cat_forecasts[cat]["profit"]
        hist_rev  = cat_monthly[cat_monthly["Category"] == cat]["Revenue"].values
        hist_prof = cat_monthly[cat_monthly["Category"] == cat]["Profit"].values
        col   = cat_colors.get(cat, "#a78bfa")

        with cat_cols[idx]:
            # KPI
            total_frev  = int(frev.sum())
            total_hrev  = int(hist_rev.sum())
            growth_pct  = ((total_frev - total_hrev) / total_hrev) * 100 if total_hrev else 0
            st.metric(
                f"{cat} 2019 Revenue",
                f"₹{total_frev:,}",
                delta=f"{growth_pct:+.1f}% vs 2018"
            )

            fig_cat = go.Figure()
            fig_cat.add_trace(go.Scatter(
                x=MONTHS_2019, y=hist_rev.tolist(),
                name="2018 Actual",
                mode="lines",
                line=dict(color=col, width=1.5, dash="dot"),
                opacity=0.5,
                hovertemplate="%{x} 2018: ₹%{y:,}<extra></extra>",
            ))
            fig_cat.add_trace(go.Scatter(
                x=MONTHS_2019, y=[int(v) for v in frev],
                name="2019 Forecast",
                mode="lines+markers",
                line=dict(color=col, width=2.5),
                marker=dict(size=6, color=col),
                fill="tozeroy",
                fillcolor=f"rgba({int(col[1:3],16)},{int(col[3:5],16)},{int(col[5:7],16)},0.1)",
                hovertemplate="%{x} 2019: ₹%{y:,}<extra></extra>",
            ))
            fig_cat.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                showlegend=False,
                xaxis=dict(tickfont=dict(color="#475569", size=9),
                           showgrid=False, zeroline=False, showline=False),
                yaxis=dict(tickfont=dict(color="#475569", size=9),
                           gridcolor="rgba(99,102,241,0.06)",
                           zeroline=False, showline=False),
                margin=dict(l=0, r=0, t=5, b=0),
                height=160,
                font=dict(family="Inter"),
                hovermode="x unified",
            )
            st.plotly_chart(fig_cat, use_container_width=True, config={"displayModeBar": False})

    # ══════════════════════════════════════════════════════════════════════════
    # ── FORECAST TABLE ────────────────────────────────────────────────────────
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown("<div class='section-title'>📋 Month-by-Month Forecast Table — 2019</div>", unsafe_allow_html=True)

    forecast_df = pd.DataFrame({
        "Month"                   : MONTHS_2019,
        "2018 Actual Revenue (₹)" : monthly["Revenue"].astype(int).tolist(),
        "2019 Forecast Revenue (₹)": [int(v) for v in rev_pred],
        "2018 Actual Profit (₹)"  : monthly["Profit"].astype(int).tolist(),
        "2019 Forecast Profit (₹)": [int(v) for v in profit_pred],
        "Revenue Growth"          : [
            f"{((f-a)/a*100):+.1f}%" if a != 0 else "N/A"
            for f, a in zip(rev_pred, monthly["Revenue"])
        ],
    })
    st.dataframe(forecast_df, use_container_width=True, hide_index=True)

    # ══════════════════════════════════════════════════════════════════════════
    # ── CUMULATIVE REVENUE ────────────────────────────────────────────────────
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown("<div class='section-title'>📈 Cumulative Revenue — 2018 vs 2019 Forecast</div>", unsafe_allow_html=True)

    cum_2018 = np.cumsum(monthly["Revenue"].values)
    cum_2019 = np.cumsum(rev_pred)

    fig_cum = go.Figure()
    fig_cum.add_trace(go.Scatter(
        x=MONTHS_2019, y=cum_2018.tolist(),
        name="2018 Cumulative",
        mode="lines",
        line=dict(color="#6366f1", width=2, dash="dot"),
        fill="tozeroy", fillcolor="rgba(99,102,241,0.06)",
        hovertemplate="2018 Cumulative %{x}: ₹%{y:,}<extra></extra>",
    ))
    fig_cum.add_trace(go.Scatter(
        x=MONTHS_2019, y=[int(v) for v in cum_2019],
        name="2019 Forecast Cumulative",
        mode="lines+markers",
        line=dict(color="#10b981", width=3),
        marker=dict(size=7, color="#34d399", symbol="circle"),
        fill="tozeroy", fillcolor="rgba(16,185,129,0.08)",
        hovertemplate="2019 Forecast Cumulative %{x}: ₹%{y:,}<extra></extra>",
    ))
    fig_cum.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        legend=dict(orientation="h", y=1.1, x=0,
                    font=dict(color="#94a3b8", size=11),
                    bgcolor="rgba(0,0,0,0)"),
        xaxis=dict(tickfont=dict(color="#94a3b8", size=11),
                   gridcolor="rgba(99,102,241,0.07)", showline=False, zeroline=False),
        yaxis=dict(
            title=dict(text="Cumulative Revenue (₹)", font=dict(color="#64748b", size=12)),
            tickfont=dict(color="#64748b", size=10),
            gridcolor="rgba(99,102,241,0.07)", showline=False, zeroline=False,
        ),
        margin=dict(l=0, r=0, t=20, b=0),
        height=280,
        font=dict(family="Inter"),
        hovermode="x unified",
    )
    st.plotly_chart(fig_cum, use_container_width=True, config={"displayModeBar": False})

    # ══════════════════════════════════════════════════════════════════════════
    # ── DONUT: 2019 Revenue Share by Category ─────────────────────────────────
    # ══════════════════════════════════════════════════════════════════════════
    pie_col1, pie_col2 = st.columns(2)

    with pie_col1:
        st.markdown("<div class='section-title'>🍩 2019 Revenue Share — By Category</div>", unsafe_allow_html=True)
        cat_totals_2019 = {cat: int(cat_forecasts[cat]["revenue"].sum()) for cat in CATEGORIES}
        fig_donut = go.Figure(go.Pie(
            labels=list(cat_totals_2019.keys()),
            values=list(cat_totals_2019.values()),
            hole=0.55,
            marker=dict(colors=["#f59e0b", "#6366f1", "#10b981"],
                        line=dict(color="#0f172a", width=3)),
            textinfo="label+percent",
            textfont=dict(color="#e2e8f0", size=12),
            hovertemplate="%{label}: ₹%{value:,} (%{percent})<extra></extra>",
        ))
        fig_donut.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            showlegend=False,
            annotations=[dict(
                text=f"₹{sum(cat_totals_2019.values()):,}",
                x=0.5, y=0.5, font=dict(size=14, color="#f1f5f9", family="Inter"),
                showarrow=False
            )],
            margin=dict(l=0, r=0, t=10, b=0),
            height=260,
        )
        st.plotly_chart(fig_donut, use_container_width=True, config={"displayModeBar": False})

    with pie_col2:
        st.markdown("<div class='section-title'>📊 2019 Profit Split — By Category</div>", unsafe_allow_html=True)
        cat_prof_2019 = {cat: int(cat_forecasts[cat]["profit"].sum()) for cat in CATEGORIES}
        pos_cats  = {k: v for k, v in cat_prof_2019.items() if v > 0}
        neg_cats  = {k: abs(v) for k, v in cat_prof_2019.items() if v <= 0}

        bar_cats   = list(cat_prof_2019.keys())
        bar_vals   = list(cat_prof_2019.values())
        bar_colors2 = [cat_colors.get(c, "#a78bfa") for c in bar_cats]

        fig_catprof = go.Figure(go.Bar(
            x=bar_cats, y=bar_vals,
            marker_color=bar_colors2,
            marker_line=dict(width=0),
            text=[f"₹{v:,}" for v in bar_vals],
            textposition="outside",
            textfont=dict(color="#e2e8f0", size=12),
            hovertemplate="%{x}: ₹%{y:,}<extra></extra>",
        ))
        fig_catprof.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            xaxis=dict(tickfont=dict(color="#94a3b8", size=12),
                       showgrid=False, zeroline=False, showline=False),
            yaxis=dict(tickfont=dict(color="#64748b", size=10),
                       gridcolor="rgba(99,102,241,0.07)",
                       zeroline=True, zerolinecolor="rgba(248,113,113,0.4)",
                       showline=False),
            margin=dict(l=0, r=0, t=10, b=0),
            height=260,
            font=dict(family="Inter"),
            showlegend=False,
        )
        st.plotly_chart(fig_catprof, use_container_width=True, config={"displayModeBar": False})

    # ── Insight banner ────────────────────────────────────────────────────────
    st.markdown("<div class='section-title'>💡 Key Forecast Insights</div>", unsafe_allow_html=True)

    i1, i2, i3 = st.columns(3)
    with i1:
        top_cat = max(cat_totals_2019, key=cat_totals_2019.get)
        st.info(f"**🏆 Top Category 2019**\n\n{top_cat} is forecast to generate the highest revenue of ₹{cat_totals_2019[top_cat]:,}")
    with i2:
        best_m = MONTHS_2019[best_month_idx]
        st.success(f"**🚀 Peak Month 2019**\n\n{best_m} is projected as the strongest month with ₹{int(rev_pred[best_month_idx]):,} in revenue")
    with i3:
        if rev_growth > 0:
            st.success(f"**📈 Revenue Growth**\n\nOverall revenue is forecast to grow by **{rev_growth:.1f}%** from 2018 to 2019")
        else:
            st.warning(f"**📉 Revenue Trend**\n\nRevenue is forecast to change by **{rev_growth:.1f}%** from 2018 to 2019")

    st.markdown("<div style='height:1rem;'></div>", unsafe_allow_html=True)
    st.caption("⚠️ Forecast uses Polynomial Regression (degree 2) trained on 12 months of 2018 data. Treat as indicative projections, not guarantees.")


# ══════════════════════════════════════════════════════════════════════════════
# ── TAB 3 : CUSTOMER INTELLIGENCE ────────────────────────────────────────────
# ══════════════════════════════════════════════════════════════════════════════
with tab3:

    # ── Load & build customer profile table ───────────────────────────────────
    @st.cache_data(show_spinner=False)
    def build_customer_profiles():
        CSV = "cleaned_sales_analysis(2).csv" if os.path.exists("cleaned_sales_analysis(2).csv") else "cleaned_sales_analysis.csv"
        df = pd.read_csv(CSV)
        df["Order Date"] = pd.to_datetime(df["Order Date"])

        cust = (
            df.groupby("CustomerName")
            .agg(
                Orders        = ("Order ID",      "count"),
                Total_Amount  = ("Amount",         "sum"),
                Total_Profit  = ("Profit",         "sum"),
                Avg_Amount    = ("Amount",         "mean"),
                Avg_Quantity  = ("Quantity",        "mean"),
                Fav_Category  = ("Category",        lambda x: x.value_counts().index[0]),
                Fav_SubCat    = ("Sub-Category",    lambda x: x.value_counts().index[0]),
                Fav_Payment   = ("PaymentMode",     lambda x: x.value_counts().index[0]),
                State         = ("State",           "first"),
                City          = ("City",            "first"),
                Profit_Orders = ("Profit_Status",   lambda x: (x == "Profit").sum()),
                Loss_Orders   = ("Profit_Status",   lambda x: (x == "Loss").sum()),
                NoPNL_Orders  = ("Profit_Status",   lambda x: (x == "No Profit No Loss").sum()),
                Last_Order    = ("Order Date",       "max"),
                First_Order   = ("Order Date",       "min"),
            )
            .reset_index()
        )
        cust["Profit_Rate"]   = (cust["Profit_Orders"] / cust["Orders"] * 100).round(1)
        cust["CLV"]           = (cust["Total_Amount"] * cust["Profit_Rate"] / 100).round(0).astype(int)
        cust["Avg_Order_Val"] = cust["Avg_Amount"].round(0).astype(int)

        def segment(row):
            if row["Total_Amount"] >= 5000:  return "💎 Premium"
            elif row["Total_Amount"] >= 2000: return "⭐ Regular"
            else:                             return "🛍️ Budget"
        cust["Segment"] = cust.apply(segment, axis=1)
        return df, cust

    df_raw, cust_df = build_customer_profiles()
    all_names = sorted(cust_df["CustomerName"].tolist())

    # ── ML: train a quick profit-prediction model per customer features ────────
    @st.cache_resource(show_spinner=False)
    def build_cust_model():
        CSV = "cleaned_sales_analysis(2).csv" if os.path.exists("cleaned_sales_analysis(2).csv") else "cleaned_sales_analysis.csv"
        df = pd.read_csv(CSV)
        from sklearn.ensemble import GradientBoostingRegressor
        from sklearn.preprocessing import LabelEncoder
        features = ["Amount", "Quantity", "Category", "Sub-Category", "PaymentMode", "State", "City"]
        encs = {}
        X = df[features].copy()
        for c in ["Category", "Sub-Category", "PaymentMode", "State", "City"]:
            le = LabelEncoder()
            X[c] = le.fit_transform(X[c].astype(str))
            encs[c] = le
        y = df["Profit"].values
        model = GradientBoostingRegressor(n_estimators=80, random_state=42)
        model.fit(X, y)
        return model, encs, df

    gb_model, label_encs, df_all = build_cust_model()

    # ── Page Header ───────────────────────────────────────────────────────────
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, rgba(245,158,11,0.12) 0%, rgba(99,102,241,0.08) 100%);
        border: 1px solid rgba(245,158,11,0.25);
        border-radius: 20px; padding: 2rem 2.5rem; margin-bottom: 1.5rem;
    ">
        <div style="font-size:1.6rem; font-weight:900; color:#f1f5f9; margin-bottom:0.4rem;">
            👤 Customer Intelligence
        </div>
        <div style="font-size:0.9rem; color:#64748b;">
            Search any customer · View their order history · Get ML-predicted profit &amp;
            customer lifetime value · See segment classification and next-buy recommendations
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Search bar + overview KPIs ────────────────────────────────────────────
    search_col, stat_col = st.columns([2, 3], gap="large")

    with search_col:
        st.markdown("<div class='section-title'>🔍 Search Customer</div>", unsafe_allow_html=True)
        selected_name = st.selectbox(
            "Select or type a customer name",
            options=all_names,
            index=0,
            help="Type to filter customers"
        )

    with stat_col:
        st.markdown("<div class='section-title'>📊 Database Overview</div>", unsafe_allow_html=True)
        ov1, ov2, ov3, ov4 = st.columns(4)
        ov1.metric("Total Customers", f"{len(cust_df):,}")
        ov2.metric("Premium",  str(len(cust_df[cust_df["Segment"]=="💎 Premium"])))
        ov3.metric("Regular",  str(len(cust_df[cust_df["Segment"]=="⭐ Regular"])))
        ov4.metric("Budget",   str(len(cust_df[cust_df["Segment"]=="🛍️ Budget"])))

    st.divider()

    # ── Get selected customer data ─────────────────────────────────────────────
    cust_row  = cust_df[cust_df["CustomerName"] == selected_name].iloc[0]
    cust_orders = df_raw[df_raw["CustomerName"] == selected_name].copy().sort_values("Order Date")

    seg       = cust_row["Segment"]
    seg_color = {"💎 Premium": "#f59e0b", "⭐ Regular": "#6366f1", "🛍️ Budget": "#10b981"}.get(seg, "#94a3b8")

    # ── ML Prediction for this customer's next order ───────────────────────────
    # Use their average amount, quantity, and favourite category/payment for prediction
    pred_row = {
        "Amount"      : int(cust_row["Avg_Amount"]),
        "Quantity"    : int(round(cust_row["Avg_Quantity"])),
        "Category"    : cust_row["Fav_Category"],
        "Sub-Category": cust_row["Fav_SubCat"],
        "PaymentMode" : cust_row["Fav_Payment"],
        "State"       : cust_row["State"],
        "City"        : cust_row["City"],
    }
    pred_input_df = pd.DataFrame([pred_row])
    # Encode for GB model
    pred_enc = pred_input_df.copy()
    for c in ["Category", "Sub-Category", "PaymentMode", "State", "City"]:
        le = label_encs[c]
        val = pred_enc[c].astype(str)
        # handle unseen labels
        pred_enc[c] = val.apply(lambda v: le.transform([v])[0] if v in le.classes_ else 0)
    next_profit_pred = float(gb_model.predict(pred_enc[["Amount","Quantity","Category","Sub-Category","PaymentMode","State","City"]])[0])

    # Also use the loaded RandomForest pipeline for profit_status prediction
    rf_input = pd.DataFrame([{
        "Amount"      : int(cust_row["Avg_Amount"]),
        "Quantity"    : int(round(cust_row["Avg_Quantity"])),
        "Category"    : cust_row["Fav_Category"],
        "Sub-Category": cust_row["Fav_SubCat"],
        "PaymentMode" : cust_row["Fav_Payment"],
        "State"       : cust_row["State"],
        "City"        : cust_row["City"],
    }])
    next_status_pred = clf_model.predict(rf_input)[0]
    next_status_proba = clf_model.predict_proba(rf_input)[0]

    # ── Profile Header Card ────────────────────────────────────────────────────
    st.markdown("<div class='section-title'>🪪 Customer Profile</div>", unsafe_allow_html=True)

    prof_col1, prof_col2, prof_col3 = st.columns([1, 2, 2], gap="large")

    with prof_col1:
        # Avatar circle
        initials = "".join([w[0].upper() for w in selected_name.split()[:2]])
        st.markdown(f"""
        <div style="
            width:110px; height:110px;
            background: linear-gradient(135deg, {seg_color}, #6366f1);
            border-radius: 50%;
            display:flex; align-items:center; justify-content:center;
            font-size:2.5rem; font-weight:900; color:white;
            margin: 0 auto 1rem;
            box-shadow: 0 8px 32px rgba(99,102,241,0.35);
        ">{initials}</div>
        <div style="text-align:center; font-size:1.2rem; font-weight:800; color:#f1f5f9;">{selected_name}</div>
        <div style="text-align:center; margin-top:0.4rem;">
            <span style="
                background:rgba(99,102,241,0.15); color:{seg_color};
                border:1px solid {seg_color}40;
                border-radius:999px; padding:0.25rem 0.9rem;
                font-size:0.85rem; font-weight:700;
            ">{seg}</span>
        </div>
        """, unsafe_allow_html=True)

    with prof_col2:
        st.markdown("**📦 Purchase Summary**")
        p1, p2 = st.columns(2)
        p1.metric("Total Orders",      cust_row["Orders"])
        p2.metric("Total Revenue",     f"₹{int(cust_row['Total_Amount']):,}")
        p3, p4 = st.columns(2)
        p3.metric("Total Profit",      f"₹{int(cust_row['Total_Profit']):,}")
        p4.metric("Profit Rate",       f"{cust_row['Profit_Rate']}%")
        p5, p6 = st.columns(2)
        p5.metric("Avg Order Value",   f"₹{cust_row['Avg_Order_Val']:,}")
        p6.metric("Customer LTV",      f"₹{cust_row['CLV']:,}")

    with prof_col3:
        st.markdown("**📍 Customer Details**")
        st.markdown(f"🗺️ **State:** {cust_row['State']}")
        st.markdown(f"🏙️ **City:** {cust_row['City']}")
        st.markdown(f"🏷️ **Fav. Category:** {cust_row['Fav_Category']}")
        st.markdown(f"📌 **Fav. Sub-Category:** {cust_row['Fav_SubCat']}")
        st.markdown(f"💳 **Fav. Payment:** {cust_row['Fav_Payment']}")
        st.markdown(f"📅 **First Order:** {cust_row['First_Order'].strftime('%d %b %Y')}")
        st.markdown(f"📅 **Last Order:** {cust_row['Last_Order'].strftime('%d %b %Y')}")

    st.markdown("<div style='height:0.5rem;'></div>", unsafe_allow_html=True)

    # ── ML Next-Order Prediction ───────────────────────────────────────────────
    st.markdown("<div class='section-title'>🤖 ML Prediction — Next Order</div>", unsafe_allow_html=True)
    st.markdown(
        f"<div style='font-size:0.8rem; color:#64748b; margin-bottom:0.75rem;'>"
        f"Based on {selected_name}'s average order pattern: "
        f"<strong style='color:#a78bfa;'>₹{int(cust_row['Avg_Amount']):,}</strong> amount · "
        f"<strong style='color:#a78bfa;'>{int(round(cust_row['Avg_Quantity']))}</strong> qty · "
        f"<strong style='color:#a78bfa;'>{cust_row['Fav_Category']}</strong> category · "
        f"<strong style='color:#a78bfa;'>{cust_row['Fav_Payment']}</strong> payment"
        f"</div>",
        unsafe_allow_html=True
    )

    ml_c1, ml_c2, ml_c3 = st.columns(3)

    profit_color2 = "#34d399" if next_profit_pred >= 0 else "#f87171"
    profit_sign2  = "+" if next_profit_pred >= 0 else ""
    if next_status_pred == "Profit":
        status_icon2, status_badge2 = "✅", "badge-profit"
    elif next_status_pred == "Loss":
        status_icon2, status_badge2 = "❌", "badge-loss"
    else:
        status_icon2, status_badge2 = "⚖️", "badge-neutral"

    with ml_c1:
        st.markdown(f"""
        <div class="result-card">
            <div class="result-card-label">🔵 Predicted Next Profit</div>
            <div class="result-card-value" style="color:{profit_color2}; font-size:2rem;">
                {profit_sign2}₹{abs(next_profit_pred):,.0f}
            </div>
            <div style="font-size:0.75rem; color:#64748b; margin-top:0.4rem;">GradientBoosting Model</div>
        </div>
        """, unsafe_allow_html=True)

    with ml_c2:
        st.markdown(f"""
        <div class="result-card">
            <div class="result-card-label">🟢 Predicted Profit Status</div>
            <div class="result-card-value" style="font-size:3rem;">{status_icon2}</div>
            <span class="badge {status_badge2}">{next_status_pred}</span>
            <div style="font-size:0.75rem; color:#64748b; margin-top:0.5rem;">RandomForest Classifier</div>
        </div>
        """, unsafe_allow_html=True)

    with ml_c3:
        st.markdown(f"""
        <div class="result-card">
            <div class="result-card-label">💎 Customer Lifetime Value</div>
            <div class="result-card-value" style="color:#fbbf24; font-size:2rem;">₹{cust_row['CLV']:,}</div>
            <span class="badge badge-neutral">{seg}</span>
            <div style="font-size:0.75rem; color:#64748b; margin-top:0.5rem;">
                Profit Rate: {cust_row['Profit_Rate']}%
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height:0.5rem;'></div>", unsafe_allow_html=True)

    # ── Order History Charts ───────────────────────────────────────────────────
    st.markdown("<div class='section-title'>📦 Order History</div>", unsafe_allow_html=True)

    hist_c1, hist_c2 = st.columns([3, 2], gap="large")

    with hist_c1:
        # Amount & Profit over orders
        fig_hist = go.Figure()
        fig_hist.add_trace(go.Bar(
            x=list(range(1, len(cust_orders)+1)),
            y=cust_orders["Amount"].tolist(),
            name="Amount",
            marker_color="rgba(99,102,241,0.7)",
            hovertemplate="Order %{x}: ₹%{y:,}<extra>Amount</extra>",
        ))
        fig_hist.add_trace(go.Scatter(
            x=list(range(1, len(cust_orders)+1)),
            y=cust_orders["Profit"].tolist(),
            name="Profit",
            mode="lines+markers",
            line=dict(color="#34d399", width=2.5),
            marker=dict(size=7, color=[
                "#34d399" if p >= 0 else "#f87171" for p in cust_orders["Profit"]
            ]),
            yaxis="y2",
            hovertemplate="Order %{x}: ₹%{y:,}<extra>Profit</extra>",
        ))
        fig_hist.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            title=dict(text="Amount & Profit per Order", font=dict(color="#94a3b8", size=12), x=0),
            legend=dict(orientation="h", y=1.12, x=0,
                        font=dict(color="#94a3b8", size=10), bgcolor="rgba(0,0,0,0)"),
            xaxis=dict(title="Order #", tickfont=dict(color="#64748b", size=10),
                       gridcolor="rgba(99,102,241,0.07)", showline=False, zeroline=False),
            yaxis=dict(title="Amount (₹)", tickfont=dict(color="#64748b", size=10),
                       gridcolor="rgba(99,102,241,0.07)", showline=False, zeroline=False),
            yaxis2=dict(title="Profit (₹)", tickfont=dict(color="#64748b", size=10),
                        overlaying="y", side="right", showgrid=False,
                        zeroline=True, zerolinecolor="rgba(248,113,113,0.3)"),
            margin=dict(l=0, r=0, t=30, b=0),
            height=240,
            font=dict(family="Inter"),
            hovermode="x unified",
        )
        st.plotly_chart(fig_hist, use_container_width=True, config={"displayModeBar": False})

    with hist_c2:
        # Profit status donut
        status_counts = {
            "Profit"           : int(cust_row["Profit_Orders"]),
            "Loss"             : int(cust_row["Loss_Orders"]),
            "No Profit No Loss": int(cust_row["NoPNL_Orders"]),
        }
        fig_donut2 = go.Figure(go.Pie(
            labels=list(status_counts.keys()),
            values=list(status_counts.values()),
            hole=0.58,
            marker=dict(
                colors=["#34d399", "#f87171", "#fbbf24"],
                line=dict(color="#0f172a", width=3)
            ),
            textinfo="label+percent",
            textfont=dict(color="#e2e8f0", size=11),
            hovertemplate="%{label}: %{value} orders (%{percent})<extra></extra>",
        ))
        fig_donut2.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            showlegend=False,
            title=dict(text="Profit Status Mix", font=dict(color="#94a3b8", size=12), x=0.1),
            annotations=[dict(
                text=f"{int(cust_row['Orders'])}<br>orders",
                x=0.5, y=0.5,
                font=dict(size=13, color="#f1f5f9", family="Inter"),
                showarrow=False
            )],
            margin=dict(l=0, r=0, t=30, b=0),
            height=240,
        )
        st.plotly_chart(fig_donut2, use_container_width=True, config={"displayModeBar": False})

    # ── Category Breakdown ─────────────────────────────────────────────────────
    st.markdown("<div class='section-title'>🏷️ Spending by Category</div>", unsafe_allow_html=True)

    cat_spend = cust_orders.groupby("Category")[["Amount", "Profit"]].sum().reset_index()
    cat_colors_map = {"Clothing": "#f59e0b", "Electronics": "#6366f1", "Furniture": "#10b981"}
    bar_c = [cat_colors_map.get(c, "#a78bfa") for c in cat_spend["Category"]]

    cat_c1, cat_c2 = st.columns(2)
    with cat_c1:
        fig_catbar = go.Figure(go.Bar(
            x=cat_spend["Category"].tolist(),
            y=cat_spend["Amount"].tolist(),
            marker_color=bar_c,
            text=[f"₹{v:,}" for v in cat_spend["Amount"].astype(int)],
            textposition="outside",
            textfont=dict(color="#e2e8f0", size=12),
            hovertemplate="%{x}: ₹%{y:,}<extra>Revenue</extra>",
        ))
        fig_catbar.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            title=dict(text="Revenue by Category", font=dict(color="#94a3b8", size=12), x=0),
            xaxis=dict(tickfont=dict(color="#94a3b8"), showgrid=False, zeroline=False, showline=False),
            yaxis=dict(tickfont=dict(color="#64748b", size=9),
                       gridcolor="rgba(99,102,241,0.07)", zeroline=False, showline=False),
            margin=dict(l=0, r=0, t=30, b=0), height=200,
            font=dict(family="Inter"), showlegend=False,
        )
        st.plotly_chart(fig_catbar, use_container_width=True, config={"displayModeBar": False})

    with cat_c2:
        fig_profbar = go.Figure(go.Bar(
            x=cat_spend["Category"].tolist(),
            y=cat_spend["Profit"].astype(int).tolist(),
            marker_color=["#34d399" if v >= 0 else "#f87171" for v in cat_spend["Profit"]],
            text=[f"₹{int(v):,}" for v in cat_spend["Profit"]],
            textposition="outside",
            textfont=dict(color="#e2e8f0", size=12),
            hovertemplate="%{x}: ₹%{y:,}<extra>Profit</extra>",
        ))
        fig_profbar.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            title=dict(text="Profit by Category", font=dict(color="#94a3b8", size=12), x=0),
            xaxis=dict(tickfont=dict(color="#94a3b8"), showgrid=False, zeroline=False, showline=False),
            yaxis=dict(tickfont=dict(color="#64748b", size=9),
                       gridcolor="rgba(99,102,241,0.07)",
                       zeroline=True, zerolinecolor="rgba(248,113,113,0.3)", showline=False),
            margin=dict(l=0, r=0, t=30, b=0), height=200,
            font=dict(family="Inter"), showlegend=False,
        )
        st.plotly_chart(fig_profbar, use_container_width=True, config={"displayModeBar": False})

    # ── Order History Table ────────────────────────────────────────────────────
    st.markdown("<div class='section-title'>📋 All Orders</div>", unsafe_allow_html=True)
    display_orders = cust_orders[["Order Date", "Category", "Sub-Category",
                                   "Amount", "Profit", "Quantity",
                                   "PaymentMode", "Profit_Status"]].copy()
    display_orders["Order Date"] = display_orders["Order Date"].dt.strftime("%d %b %Y")
    display_orders = display_orders.sort_values("Order Date", ascending=False).reset_index(drop=True)
    st.dataframe(display_orders, use_container_width=True, hide_index=True)

    # ── Next-Buy Recommendation ────────────────────────────────────────────────
    st.markdown("<div class='section-title'>💡 Smart Recommendations</div>", unsafe_allow_html=True)

    rec1, rec2, rec3 = st.columns(3)

    # Best category for this customer = highest profit category
    best_cat_row = cat_spend.sort_values("Profit", ascending=False).iloc[0]
    worst_cat_row = cat_spend.sort_values("Profit").iloc[0]

    with rec1:
        st.success(
            f"**🎯 Best Category**\n\n"
            f"Focus on **{best_cat_row['Category']}** — generated "
            f"₹{int(best_cat_row['Profit']):,} profit for this customer."
        )
    with rec2:
        if cust_row["Profit_Rate"] >= 70:
            st.success(
                f"**⭐ High-Value Customer**\n\n"
                f"{selected_name} has a **{cust_row['Profit_Rate']}% profit rate**. "
                f"Offer loyalty rewards to retain."
            )
        elif cust_row["Profit_Rate"] >= 40:
            st.info(
                f"**📈 Growth Opportunity**\n\n"
                f"Profit rate is **{cust_row['Profit_Rate']}%**. "
                f"Suggest higher-margin products."
            )
        else:
            st.warning(
                f"**⚠️ At-Risk Customer**\n\n"
                f"Only **{cust_row['Profit_Rate']}% profit rate**. "
                f"Review pricing or offer discounts on profitable items."
            )
    with rec3:
        st.info(
            f"**💳 Preferred Payment**\n\n"
            f"This customer mostly uses **{cust_row['Fav_Payment']}**. "
            f"Offer cashback or EMI options to increase basket size."
        )

    st.markdown("<div style='height:1rem;'></div>", unsafe_allow_html=True)

    # ── Top 10 Customers Leaderboard ──────────────────────────────────────────
    st.markdown("<div class='section-title'>🏆 Top 10 Customers by Revenue</div>", unsafe_allow_html=True)

    top10 = cust_df.sort_values("Total_Amount", ascending=False).head(10).reset_index(drop=True)
    top10["Rank"] = ["🥇","🥈","🥉"] + [f"#{i}" for i in range(4, 11)]
    top10_display = top10[["Rank", "CustomerName", "Segment", "Orders",
                            "Total_Amount", "Total_Profit", "Profit_Rate", "Fav_Category", "City"]].copy()
    top10_display.columns = ["Rank", "Customer", "Segment", "Orders",
                              "Revenue (₹)", "Profit (₹)", "Profit Rate (%)", "Top Category", "City"]

    # Highlight selected customer
    def highlight_selected(row):
        if row["Customer"] == selected_name:
            return ["background-color: rgba(99,102,241,0.18); color: #a78bfa; font-weight:700"] * len(row)
        return [""] * len(row)

    styled = top10_display.style.apply(highlight_selected, axis=1)
    st.dataframe(styled, use_container_width=True, hide_index=True)
