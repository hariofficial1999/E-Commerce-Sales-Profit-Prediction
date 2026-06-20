import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import textwrap

# India City Coordinates for Interactive Map
INDIA_CITY_COORDS = {
    'Mumbai': (19.0760, 72.8777), 'Delhi': (28.7041, 77.1025),
    'Bengaluru': (12.9716, 77.5946), 'Bangalore': (12.9716, 77.5946),
    'Chennai': (13.0827, 80.2707), 'Kolkata': (22.5726, 88.3639),
    'Hyderabad': (17.3850, 78.4867), 'Pune': (18.5204, 73.8567),
    'Ahmedabad': (23.0225, 72.5714), 'Jaipur': (26.9124, 75.7873),
    'Lucknow': (26.8467, 80.9462), 'Surat': (21.1702, 72.8311),
    'Kanpur': (26.4499, 80.3319), 'Nagpur': (21.1458, 79.0882),
    'Indore': (22.7196, 75.8577), 'Bhopal': (23.2599, 77.4126),
    'Visakhapatnam': (17.6868, 83.2185), 'Patna': (25.5941, 85.1376),
    'Vadodara': (22.3072, 73.1812), 'Ghaziabad': (28.6692, 77.4538),
    'Ludhiana': (30.9010, 75.8573), 'Agra': (27.1767, 78.0081),
    'Nashik': (19.9975, 73.7898), 'Faridabad': (28.4089, 77.3178),
    'Meerut': (28.9845, 77.7064), 'Rajkot': (22.3039, 70.8022),
    'Varanasi': (25.3176, 82.9739), 'Srinagar': (34.0837, 74.7973),
    'Aurangabad': (19.8762, 75.3433), 'Dhanbad': (23.7957, 86.4304),
    'Amritsar': (31.6340, 74.8723), 'Allahabad': (25.4358, 81.8463),
    'Ranchi': (23.3441, 85.3096), 'Howrah': (22.5958, 88.2636),
    'Coimbatore': (11.0168, 76.9558), 'Jabalpur': (23.1815, 79.9864),
    'Gwalior': (26.2183, 78.1828), 'Vijayawada': (16.5062, 80.6480),
    'Jodhpur': (26.2389, 73.0243), 'Madurai': (9.9252, 78.1198),
    'Raipur': (21.2514, 81.6296), 'Kota': (25.2138, 75.8648),
    'Chandigarh': (30.7333, 76.7794), 'Guwahati': (26.1445, 91.7362),
    'Solapur': (17.6599, 75.9064), 'Bareilly': (28.3670, 79.4304),
    'Mysore': (12.2958, 76.6394), 'Mysuru': (12.2958, 76.6394),
    'Gurgaon': (28.4595, 77.0266), 'Gurugram': (28.4595, 77.0266),
    'Aligarh': (27.8974, 78.0880), 'Jalandhar': (31.3260, 75.5762),
    'Bhubaneswar': (20.2961, 85.8245), 'Salem': (11.6643, 78.1460),
    'Thiruvananthapuram': (8.5241, 76.9366), 'Noida': (28.5355, 77.3910),
    'Kochi': (9.9312, 76.2673), 'Cochin': (9.9312, 76.2673),
    'Dehradun': (30.3165, 78.0322), 'Mangalore': (12.9141, 74.8560),
    'Udaipur': (24.5854, 73.7125), 'Kozhikode': (11.2588, 75.7804),
    'Kurnool': (15.8281, 78.0373), 'Warangal': (17.9689, 79.5941),
    'Nellore': (14.4426, 79.9865), 'Jammu': (32.7266, 74.8570),
    'Belgaum': (15.8497, 74.4977), 'Guntur': (16.3067, 80.4365),
    'Bikaner': (28.0229, 73.3119), 'Patiala': (30.3398, 76.3869),
    'Rohtak': (28.8955, 76.6066), 'Muzaffarpur': (26.1209, 85.3647),
    'Mathura': (27.4924, 77.6737), 'Kollam': (8.8932, 76.6141),
    'Bilaspur': (22.0796, 82.1391), 'Latur': (18.4088, 76.5604),
    'Dhule': (20.9013, 74.7749), 'Ujjain': (23.1765, 75.7885),
    'Jamnagar': (22.4707, 70.0577), 'Ajmer': (26.4499, 74.6399),
    'Hubli': (15.3647, 75.1240), 'Kolhapur': (16.7050, 74.2433),
    'Nanded': (19.1383, 77.3210), 'Bhavnagar': (21.7645, 72.1519),
    'Durgapur': (23.4800, 87.3200), 'Asansol': (23.6739, 86.9524),
    'Gorakhpur': (26.7606, 83.3732), 'Saharanpur': (29.9680, 77.5510),
    'Tirunelveli': (8.7139, 77.7567), 'Jamshedpur': (22.8046, 86.2029),
    'Siliguri': (26.7271, 88.3953), 'Bhilai': (21.2090, 81.4285),
    'Gaya': (24.7914, 85.0002), 'Agartala': (23.8315, 91.2868),
    'Amravati': (20.9374, 77.7796), 'Akola': (20.7096, 77.0026),
}

# Set page configurations
st.set_page_config(
    page_title="Sales & Profit Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom premium CSS injection
st.markdown(textwrap.dedent("""
    <style>
        /* Import Outfit typography */
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');
        
        html, body, [class*="css"] {
            font-family: 'Outfit', sans-serif;
        }
        
        /* Main background */
        .stApp {
            background-color: #0f111a;
            color: #e2e8f0;
        }
        
        /* Custom Header Banner */
        .header-banner {
            background: linear-gradient(135deg, #1e1b4b 0%, #311042 50%, #1e1b4b 100%);
            padding: 25px 35px;
            border-radius: 16px;
            border-bottom: 4px solid #8b5cf6;
            margin-bottom: 30px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.4);
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .header-title-container h1 {
            font-size: 36px;
            font-weight: 800;
            margin: 0;
            padding: 0;
            background: linear-gradient(to right, #ffffff, #c7d2fe);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: -0.5px;
        }
        
        .header-title-container p {
            font-size: 15px;
            color: #94a3b8;
            margin: 6px 0 0 0;
            font-weight: 400;
        }
        
        /* Sidebar styling */
        section[data-testid="stSidebar"] {
            background-color: #151824;
            border-right: 1px solid #23273a;
        }
        
        /* Card component container spacing */
        div[data-testid="column"] {
            padding: 0px;
        }
        
        /* Tabs styling */
        button[data-baseweb="tab"] {
            font-size: 16px;
            font-weight: 600;
            color: #94a3b8;
            border-radius: 8px 8px 0 0;
            padding: 10px 20px;
            transition: all 0.3s ease;
        }
        
        button[data-baseweb="tab"]:hover {
            color: #c7d2fe;
            background-color: rgba(255,255,255,0.03);
        }
        
        button[data-baseweb="tab"][aria-selected="true"] {
            color: #8b5cf6 !important;
            border-bottom-color: #8b5cf6 !important;
            background-color: rgba(139, 92, 246, 0.05);
        }
    </style>
"""), unsafe_allow_html=True)

# Helper function to load and clean data
@st.cache_data
def load_data():
    csv_path = "Cleaned_sales_analysis.csv"
    if not pd.io.common.file_exists(csv_path):
        # Fallback to absolute or search if executing context changes
        import os
        base_dir = "d:/Sales Analysis"
        csv_path = os.path.join(base_dir, csv_path)
        
    df = pd.read_csv(csv_path)
    
    # Clean column types
    df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce').fillna(0)
    df['Profit'] = pd.to_numeric(df['Profit'], errors='coerce').fillna(0)
    df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce').fillna(0).astype(int)
    
    # Add calendar fields for grouping
    df['Year'] = df['Order Date'].dt.year
    df['Month'] = df['Order Date'].dt.month
    df['MonthName'] = df['Order Date'].dt.strftime('%b')
    df['YearMonth'] = df['Order Date'].dt.to_period('M').astype(str)
    
    return df

# Load the sales data
try:
    df = load_data()
except Exception as e:
    st.error(f"Error loading sales data: {e}")
    st.info("Please make sure 'Cleaned_sales_analysis.csv' is present in the workspace.")
    st.stop()

# Helper function to generate KPI cards in HTML
def kpi_card(title, value, change=None, icon="📈", gradient="linear-gradient(135deg, #1e1b4b 0%, #0f0c29 100%)", border_color="#312e81"):
    change_html = ""
    if change is not None:
        color = "#10b981" if change >= 0 else "#f43f5e"
        symbol = "▲" if change >= 0 else "▼"
        change_html = f'<span style="color: {color}; font-size: 13px; font-weight: 700; margin-left: 8px;">{symbol} {abs(change):.1f}%</span>'
        
    return f"""<div style="
background: {gradient};
border: 1px solid {border_color};
padding: 20px;
border-radius: 14px;
box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
color: white;
transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
display: flex;
flex-direction: column;
justify-content: space-between;
height: 125px;
margin-bottom: 20px;
">
<div style="display: flex; justify-content: space-between; align-items: center; width: 100%;">
<span style="font-size: 13px; font-weight: 600; color: #a5b4fc; text-transform: uppercase; letter-spacing: 0.8px;">{title}</span>
<span style="font-size: 20px; background-color: rgba(255,255,255,0.08); padding: 5px; border-radius: 8px;">{icon}</span>
</div>
<div style="display: flex; align-items: baseline; margin-top: 15px;">
<span style="font-size: 26px; font-weight: 800; letter-spacing: -0.5px; color: #ffffff;">{value}</span>
{change_html}
</div>
</div>"""

# ----------------- SIDEBAR FILTER SECTION -----------------
st.sidebar.markdown(textwrap.dedent("""
    <div style="display: flex; align-items: center; margin-bottom: 20px;">
        <span style="font-size: 28px; margin-right: 10px;">⚙️</span>
        <h2 style="margin: 0; font-size: 22px; font-weight: 800; color: #ffffff;">Filters Panel</h2>
    </div>
"""), unsafe_allow_html=True)

# Date filter
min_date = df['Order Date'].min().to_pydatetime()
max_date = df['Order Date'].max().to_pydatetime()

st.sidebar.subheader("📅 Date Range Selection")
start_date, end_date = st.sidebar.slider(
    "Select Period:",
    min_value=min_date,
    max_value=max_date,
    value=(min_date, max_date),
    format="DD-MM-YYYY"
)

# Sidebar filters
st.sidebar.subheader("🏷️ Product Category")
selected_categories = st.sidebar.multiselect("Select Category:", options=df['Category'].unique(), default=df['Category'].unique())

# Dynamic Subcategory selection
sub_options = df[df['Category'].isin(selected_categories)]['Sub-Category'].unique() if selected_categories else df['Sub-Category'].unique()
selected_subcats = st.sidebar.multiselect("Select Sub-Category:", options=sub_options, default=sub_options)

st.sidebar.subheader("🌍 Location")
selected_states = st.sidebar.multiselect("Select State:", options=df['State'].unique(), default=[])
selected_cities = st.sidebar.multiselect("Select City:", options=df['City'].unique(), default=[])

st.sidebar.subheader("💳 Transaction Preferences")
selected_payments = st.sidebar.multiselect("Select Payment Mode:", options=df['PaymentMode'].unique(), default=df['PaymentMode'].unique())

st.sidebar.subheader("👤 Customer Selection")
selected_customers = st.sidebar.multiselect("Select Customer Name:", options=sorted(df['CustomerName'].dropna().unique()), default=[])

# Reset Filters logic
if st.sidebar.button("🔄 Reset Filters", use_container_width=True):
    st.rerun()

# ----------------- DATA FILTERING PROCESS -----------------
filtered_df = df[
    (df['Order Date'] >= pd.Timestamp(start_date)) & 
    (df['Order Date'] <= pd.Timestamp(end_date)) & 
    (df['Category'].isin(selected_categories if selected_categories else df['Category'].unique())) &
    (df['Sub-Category'].isin(selected_subcats if selected_subcats else df['Sub-Category'].unique())) &
    (df['PaymentMode'].isin(selected_payments if selected_payments else df['PaymentMode'].unique()))
]

# Apply State/City/Customer filter only if chosen (otherwise default to all)
if selected_states:
    filtered_df = filtered_df[filtered_df['State'].isin(selected_states)]
if selected_cities:
    filtered_df = filtered_df[filtered_df['City'].isin(selected_cities)]
if selected_customers:
    filtered_df = filtered_df[filtered_df['CustomerName'].isin(selected_customers)]

# Calculate Reference Data for Period Comparison (Prior Period)
# Since we have full date filtering, we can check percentage difference to equivalent length of prior period.
days_diff = (end_date - start_date).days
prior_start = start_date - pd.Timedelta(days=days_diff)
prior_end = start_date - pd.Timedelta(days=1)

prior_df = df[
    (df['Order Date'] >= pd.Timestamp(prior_start)) & 
    (df['Order Date'] <= pd.Timestamp(prior_end)) & 
    (df['Category'].isin(selected_categories if selected_categories else df['Category'].unique())) &
    (df['Sub-Category'].isin(selected_subcats if selected_subcats else df['Sub-Category'].unique())) &
    (df['PaymentMode'].isin(selected_payments if selected_payments else df['PaymentMode'].unique()))
]
if selected_states:
    prior_df = prior_df[prior_df['State'].isin(selected_states)]
if selected_cities:
    prior_df = prior_df[prior_df['City'].isin(selected_cities)]
if selected_customers:
    prior_df = prior_df[prior_df['CustomerName'].isin(selected_customers)]

# ----------------- DASHBOARD HEADER BANNER -----------------
st.markdown(textwrap.dedent(f"""
    <div class="header-banner">
        <div class="header-title-container">
            <h1>Sales & Profit Analysis Command Center</h1>
            <p>Interactive sales operations dashboard. Currently displaying records from <b>{start_date.strftime('%d %b %Y')}</b> to <b>{end_date.strftime('%d %b %Y')}</b></p>
        </div>
        <div style="text-align: right;">
            <span style="font-size: 13px; font-weight: 700; color: #a5b4fc; background: rgba(139, 92, 246, 0.15); padding: 8px 16px; border-radius: 30px; border: 1px solid rgba(139, 92, 246, 0.3);">
                ⚡ Active Filters: {len(filtered_df):,} of {len(df):,} Rows
            </span>
        </div>
    </div>
"""), unsafe_allow_html=True)

# ----------------- TOP METRIC KPI CARDS -----------------
# Current metrics
total_sales = filtered_df['Amount'].sum()
total_profit = filtered_df['Profit'].sum()
total_quantity = filtered_df['Quantity'].sum()
total_orders = filtered_df['Order ID'].nunique()
profit_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0
avg_order_value = (total_sales / total_orders) if total_orders > 0 else 0

# Prior metrics for change %
p_sales = prior_df['Amount'].sum()
p_profit = prior_df['Profit'].sum()
p_quantity = prior_df['Quantity'].sum()
p_orders = prior_df['Order ID'].nunique()
p_margin = (p_profit / p_sales * 100) if p_sales > 0 else 0

sales_change = ((total_sales - p_sales) / p_sales * 100) if p_sales > 0 else None
profit_change = ((total_profit - p_profit) / p_profit * 100) if p_profit > 0 else None
qty_change = ((total_quantity - p_quantity) / p_quantity * 100) if p_quantity > 0 else None
orders_change = ((total_orders - p_orders) / p_orders * 100) if p_orders > 0 else None
margin_change = (profit_margin - p_margin) if p_sales > 0 else None

# Render metric cards in 4 columns
kpi_cols = st.columns(4)

with kpi_cols[0]:
    card_html = kpi_card(
        title="Total Revenue", 
        value=f"₹{total_sales:,.0f}", 
        change=sales_change, 
        icon="💰",
        gradient="linear-gradient(135deg, #1e1b4b 0%, #312e81 100%)",
        border_color="#4338ca"
    )
    st.markdown(card_html, unsafe_allow_html=True)

with kpi_cols[1]:
    # Determine gradient color based on profit standing
    prof_gradient = "linear-gradient(135deg, #064e3b 0%, #065f46 100%)" if total_profit >= 0 else "linear-gradient(135deg, #7f1d1d 0%, #991b1b 100%)"
    prof_border = "#059669" if total_profit >= 0 else "#dc2626"
    card_html = kpi_card(
        title="Total Net Profit", 
        value=f"₹{total_profit:,.0f}", 
        change=profit_change, 
        icon="📈" if total_profit >= 0 else "📉",
        gradient=prof_gradient,
        border_color=prof_border
    )
    st.markdown(card_html, unsafe_allow_html=True)

with kpi_cols[2]:
    card_html = kpi_card(
        title="Profit Margin", 
        value=f"{profit_margin:.1f}%", 
        change=margin_change, 
        icon="⚖️",
        gradient="linear-gradient(135deg, #581c87 0%, #4c1d95 100%)",
        border_color="#7c3aed"
    )
    st.markdown(card_html, unsafe_allow_html=True)

with kpi_cols[3]:
    card_html = kpi_card(
        title="Total Orders", 
        value=f"{total_orders:,}", 
        change=orders_change, 
        icon="📦",
        gradient="linear-gradient(135deg, #78350f 0%, #7c2d12 100%)",
        border_color="#d97706"
    )
    st.markdown(card_html, unsafe_allow_html=True)

# ----------------- TABS SETUP -----------------
main_tabs = st.tabs([
    "📈 Executive Dashboard", 
    "🏷️ Product & Category Insights", 
    "🌍 Geographic & Customer Analysis",
    "💹 Profit & Loss Analysis",
    "🔍 Transactions Explorer"
])

# Custom Theme Variables for Plots
plotly_layout_defaults = dict(
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font=dict(family='Outfit, sans-serif', color='#e2e8f0'),
    margin=dict(l=40, r=40, t=55, b=40),
    xaxis=dict(gridcolor='#23273a', zeroline=False),
    yaxis=dict(gridcolor='#23273a', zeroline=False),
    hovermode="closest"
)

# ----------------- TAB 1: EXECUTIVE DASHBOARD -----------------
with main_tabs[0]:
    row1_cols = st.columns([2, 1])
    
    with row1_cols[0]:
        st.markdown("<h3 style='font-size: 20px; font-weight: 700; color:#fff;'>Sales & Profit Trends Over Time</h3>", unsafe_allow_html=True)
        # Aggregate by YearMonth
        time_agg = filtered_df.groupby('YearMonth').agg({'Amount': 'sum', 'Profit': 'sum'}).reset_index()
        time_agg = time_agg.sort_values('YearMonth')
        
        # Dual-axis plotly chart
        fig_trend = go.Figure()
        
        # Sales Area Trace
        fig_trend.add_trace(go.Scatter(
            x=time_agg['YearMonth'], 
            y=time_agg['Amount'],
            name='Revenue',
            mode='lines',
            fill='tozeroy',
            fillcolor='rgba(99, 102, 241, 0.1)',
            line=dict(color='#6366f1', width=3),
            hovertemplate='Month: %{x}<br>Revenue: ₹%{y:,.0f}<extra></extra>'
        ))
        
        # Profit Line Trace
        fig_trend.add_trace(go.Scatter(
            x=time_agg['YearMonth'], 
            y=time_agg['Profit'],
            name='Profit',
            mode='lines+markers',
            line=dict(color='#10b981', width=3, dash='solid'),
            marker=dict(size=6, color='#10b981'),
            hovertemplate='Month: %{x}<br>Profit: ₹%{y:,.0f}<extra></extra>'
        ))
        
        fig_trend.update_layout(
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            **plotly_layout_defaults
        )
        st.plotly_chart(fig_trend, use_container_width=True)
        
    with row1_cols[1]:
        st.markdown("<h3 style='font-size: 20px; font-weight: 700; color:#fff;'>Payment Mode Preference</h3>", unsafe_allow_html=True)
        pay_agg = filtered_df.groupby('PaymentMode').agg({'Amount': 'sum', 'Order ID': 'nunique'}).reset_index()
        
        fig_pie = px.pie(
            pay_agg, 
            values='Amount', 
            names='PaymentMode',
            hole=0.55,
            color_discrete_sequence=['#6366f1', '#10b981', '#8b5cf6', '#f59e0b', '#3b82f6']
        )
        fig_pie.update_traces(
            textinfo='percent+label', 
            hovertemplate='Payment Mode: %{label}<br>Sales: ₹%{value:,.0f}<br>Ratio: %{percent}<extra></extra>'
        )
        fig_pie.update_layout(
            showlegend=False,
            **plotly_layout_defaults
        )
        st.plotly_chart(fig_pie, use_container_width=True)
        
    # Segment analysis cards
    st.markdown("<hr style='border: 0.5px solid #23273a; margin: 30px 0;'>", unsafe_allow_html=True)
    row2_cols = st.columns(3)
    
    with row2_cols[0]:
        st.markdown("<h3 style='font-size: 18px; font-weight: 700; color:#fff;'>Top Performing Category</h3>", unsafe_allow_html=True)
        cat_sales = filtered_df.groupby('Category')['Amount'].sum().reset_index()
        cat_sales = cat_sales.sort_values(by='Amount', ascending=False)
        for i, r in cat_sales.iterrows():
            pct = (r['Amount'] / total_sales * 100) if total_sales > 0 else 0
            st.markdown(textwrap.dedent(f"""
                <div style='background: #181b2a; padding: 12px 18px; border-radius: 10px; margin-bottom: 10px; display: flex; justify-content: space-between; border-left: 4px solid #6366f1;'>
                    <span style='font-weight: 600;'>{r['Category']}</span>
                    <span>₹{r['Amount']:,.0f} <span style='font-size:12px; color:#a5b4fc;'>({pct:.1f}%)</span></span>
                </div>
            """), unsafe_allow_html=True)
            
    with row2_cols[1]:
        st.markdown("<h3 style='font-size: 18px; font-weight: 700; color:#fff;'>Top Profit Drivers</h3>", unsafe_allow_html=True)
        cat_profit = filtered_df.groupby('Category')['Profit'].sum().reset_index()
        cat_profit = cat_profit.sort_values(by='Profit', ascending=False)
        for i, r in cat_profit.iterrows():
            margin_pct = (r['Profit'] / filtered_df[filtered_df['Category'] == r['Category']]['Amount'].sum() * 100) if filtered_df[filtered_df['Category'] == r['Category']]['Amount'].sum() > 0 else 0
            border_col = "#10b981" if r['Profit'] >= 0 else "#f43f5e"
            st.markdown(textwrap.dedent(f"""
                <div style='background: #181b2a; padding: 12px 18px; border-radius: 10px; margin-bottom: 10px; display: flex; justify-content: space-between; border-left: 4px solid {border_col};'>
                    <span style='font-weight: 600;'>{r['Category']}</span>
                    <span>Profit: <b style='color:{border_col};'>₹{r['Profit']:,.0f}</b> <span style='font-size:12px; color:#94a3b8;'>({margin_pct:.1f}% margin)</span></span>
                </div>
            """), unsafe_allow_html=True)
            
    with row2_cols[2]:
        st.markdown("<h3 style='font-size: 18px; font-weight: 700; color:#fff;'>Key Transaction Statistics</h3>", unsafe_allow_html=True)
        st.markdown(textwrap.dedent(f"""
            <div style='background: #181b2a; padding: 15px; border-radius: 10px; height: 100%;'>
                <p style='margin: 0; font-size:13px; color:#94a3b8;'>Average Order Value</p>
                <h4 style='margin: 2px 0 12px 0; font-size:22px; font-weight:700; color:#fff;'>₹{avg_order_value:,.2f}</h4>
                <p style='margin: 0; font-size:13px; color:#94a3b8;'>Average Items per Transaction</p>
                <h4 style='margin: 2px 0 0 0; font-size:22px; font-weight:700; color:#fff;'>{total_quantity / total_orders if total_orders > 0 else 0:.1f} items</h4>
            </div>
        """), unsafe_allow_html=True)

# ----------------- TAB 2: PRODUCT & CATEGORY INSIGHTS -----------------
with main_tabs[1]:
    st.markdown("<h3 style='font-size: 22px; font-weight: 800; color:#fff; margin-bottom: 15px;'>Hierarchical Sales Breakdown</h3>", unsafe_allow_html=True)
    
    # Category / Sub Category Treemap
    fig_tree = px.treemap(
        filtered_df, 
        path=['Category', 'Sub-Category'], 
        values='Amount',
        color='Profit', 
        color_continuous_scale='RdYlGn',
        color_continuous_midpoint=0,
        labels={'Amount': 'Sales', 'Profit': 'Profitability (₹)'}
    )
    fig_tree.update_layout(
        **plotly_layout_defaults
    )
    fig_tree.update_traces(
        hovertemplate='Name: %{label}<br>Sales: ₹{value:,.0f}<br>Profit: %{color:₹,.0f}<extra></extra>'
    )
    st.plotly_chart(fig_tree, use_container_width=True)
    
    col_sub_trend = st.columns([1, 1])
    
    with col_sub_trend[0]:
        st.markdown("<h3 style='font-size: 20px; font-weight: 700; color:#fff;'>Sub-Category Revenue Performance</h3>", unsafe_allow_html=True)
        sub_agg = filtered_df.groupby(['Category', 'Sub-Category']).agg({'Amount': 'sum', 'Profit': 'sum'}).reset_index()
        sub_agg = sub_agg.sort_values(by='Amount', ascending=True)
        
        fig_sub_rev = px.bar(
            sub_agg,
            x='Amount',
            y='Sub-Category',
            color='Category',
            orientation='h',
            color_discrete_map={'Electronics': '#6366f1', 'Furniture': '#8b5cf6', 'Clothing': '#ec4899'},
            labels={'Amount': 'Revenue (₹)', 'Sub-Category': 'Sub-Category'}
        )
        fig_sub_rev.update_layout(
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
            **plotly_layout_defaults
        )
        st.plotly_chart(fig_sub_rev, use_container_width=True)
        
    with col_sub_trend[1]:
        st.markdown("<h3 style='font-size: 20px; font-weight: 700; color:#fff;'>Revenue vs. Profitability Distribution</h3>", unsafe_allow_html=True)
        # Scatter of Subcategory sales vs profit
        fig_scatter = px.scatter(
            sub_agg,
            x='Amount',
            y='Profit',
            color='Category',
            size='Amount',
            hover_name='Sub-Category',
            color_discrete_map={'Electronics': '#6366f1', 'Furniture': '#8b5cf6', 'Clothing': '#ec4899'},
            labels={'Amount': 'Revenue (₹)', 'Profit': 'Profit (₹)'}
        )
        # Draw horizontal zero profit line
        fig_scatter.add_hline(y=0, line_dash="dash", line_color="#ef4444", annotation_text="Profit Threshold")
        fig_scatter.update_layout(
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
            **plotly_layout_defaults
        )
        st.plotly_chart(fig_scatter, use_container_width=True)

# ----------------- TAB 3: GEOGRAPHIC & CUSTOMER ANALYSIS -----------------
with main_tabs[2]:
    st.markdown("<h3 style='font-size: 22px; font-weight: 800; color:#fff; margin-bottom: 20px;'>Regional Sales & Revenue Centers</h3>", unsafe_allow_html=True)

    # ---- INTERACTIVE INDIA SALES MAP ----
    st.markdown("<h4 style='font-size: 18px; font-weight: 700; color:#a5b4fc; margin-bottom: 8px;'>🗺️ City-wise Sales & Profit Map</h4>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:13px; color:#64748b; margin-bottom: 15px;'>Bubble size = Revenue &nbsp;|&nbsp; Color = Profit (🟢 Profit / 🔴 Loss) &nbsp;|&nbsp; Hover for details</p>", unsafe_allow_html=True)

    # Aggregate city-level data
    city_map_agg = filtered_df.groupby('City').agg(
        Amount=('Amount', 'sum'),
        Profit=('Profit', 'sum'),
        Orders=('Order ID', 'nunique'),
        Quantity=('Quantity', 'sum')
    ).reset_index()

    # Map lat/lon from dictionary
    city_map_agg['lat'] = city_map_agg['City'].map(
        lambda x: INDIA_CITY_COORDS.get(x, (None, None))[0]
    )
    city_map_agg['lon'] = city_map_agg['City'].map(
        lambda x: INDIA_CITY_COORDS.get(x, (None, None))[1]
    )
    city_map_agg = city_map_agg.dropna(subset=['lat', 'lon'])
    city_map_agg['Profit Margin %'] = (
        city_map_agg['Profit'] / city_map_agg['Amount'] * 100
    ).round(1)

    if len(city_map_agg) > 0:
        fig_map = px.scatter_mapbox(
            city_map_agg,
            lat='lat',
            lon='lon',
            size='Amount',
            color='Profit',
            hover_name='City',
            custom_data=['Amount', 'Profit', 'Orders', 'Quantity', 'Profit Margin %'],
            color_continuous_scale=[
                [0.0, '#ef4444'],
                [0.4, '#f59e0b'],
                [0.5, '#fbbf24'],
                [0.65, '#84cc16'],
                [1.0, '#10b981']
            ],
            color_continuous_midpoint=0,
            size_max=55,
            zoom=4,
            center={"lat": 22.5, "lon": 80.5},
            mapbox_style="carto-darkmatter"
        )
        fig_map.update_traces(
            hovertemplate=(
                "<b>%{hovertext}</b><br>"
                "────────────────<br>"
                "💰 Revenue : ₹%{customdata[0]:,.0f}<br>"
                "📈 Profit  : ₹%{customdata[1]:,.0f}<br>"
                "📦 Orders  : %{customdata[2]:,}<br>"
                "🛒 Qty Sold: %{customdata[3]:,}<br>"
                "⚖️ Margin  : %{customdata[4]:.1f}%"
                "<extra></extra>"
            )
        )
        fig_map.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Outfit, sans-serif', color='#e2e8f0'),
            margin=dict(l=0, r=0, t=0, b=0),
            height=520
        )
        fig_map.update_coloraxes(
            colorbar=dict(
                title=dict(text="Profit (₹)", font=dict(color='#a5b4fc', size=13)),
                tickfont=dict(color='#e2e8f0'),
                bgcolor='rgba(15,17,26,0.8)',
                bordercolor='#23273a',
                borderwidth=1,
                lenmode='fraction',
                len=0.75
            )
        )
        st.plotly_chart(fig_map, use_container_width=True)
    else:
        st.info("🗺️ No city coordinate matches found for the current filter selection. Try adjusting filters.")

    st.markdown("<hr style='border: 0.5px solid #23273a; margin: 25px 0;'>", unsafe_allow_html=True)

    geo_cols = st.columns([1, 1])
    
    with geo_cols[0]:
        st.markdown("<h4 style='font-size: 18px; font-weight: 700; color:#fff;'>State Performance Leaderboard</h4>", unsafe_allow_html=True)
        state_agg = filtered_df.groupby('State').agg({'Amount': 'sum', 'Profit': 'sum'}).reset_index()
        state_agg = state_agg.sort_values(by='Amount', ascending=True).tail(12)  # top 12
        
        fig_state = go.Figure()
        fig_state.add_trace(go.Bar(
            y=state_agg['State'],
            x=state_agg['Amount'],
            name='Revenue',
            orientation='h',
            marker=dict(color='#8b5cf6'),
            hovertemplate='State: %{y}<br>Revenue: ₹%{x:,.0f}<extra></extra>'
        ))
        fig_state.add_trace(go.Bar(
            y=state_agg['State'],
            x=state_agg['Profit'],
            name='Profit',
            orientation='h',
            marker=dict(color='#10b981'),
            hovertemplate='State: %{y}<br>Profit: ₹%{x:,.0f}<extra></extra>'
        ))
        fig_state.update_layout(
            barmode='group',
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
            **plotly_layout_defaults
        )
        st.plotly_chart(fig_state, use_container_width=True)
        
    with geo_cols[1]:
        st.markdown("<h4 style='font-size: 18px; font-weight: 700; color:#fff;'>Top Revenue Generating Cities</h4>", unsafe_allow_html=True)
        city_agg = filtered_df.groupby(['City', 'State']).agg({'Amount': 'sum', 'Profit': 'sum'}).reset_index()
        city_agg = city_agg.sort_values(by='Amount', ascending=False).head(10)
        
        fig_city = px.bar(
            city_agg,
            x='Amount',
            y='City',
            color='Profit',
            color_continuous_scale='Viridis',
            orientation='h',
            labels={'Amount': 'Revenue (₹)', 'City': 'City'},
            hover_data=['State']
        )
        fig_city.update_layout(
            coloraxis_showscale=True,
            **plotly_layout_defaults
        )
        fig_city.update_traces(
            hovertemplate='City: %{y}<br>Sales: ₹%{x:,.0f}<br>Profit: ₹%{customdata[0]:,.0f}<extra></extra>'
        )
        st.plotly_chart(fig_city, use_container_width=True)
        
    st.markdown("<hr style='border: 0.5px solid #23273a; margin: 30px 0;'>", unsafe_allow_html=True)
    st.markdown("<h3 style='font-size: 22px; font-weight: 800; color:#fff; margin-bottom: 20px;'>Customer Leaderboards</h3>", unsafe_allow_html=True)
    
    cust_cols = st.columns([1, 1])
    
    with cust_cols[0]:
        st.markdown("<h4 style='font-size: 18px; font-weight: 700; color:#fff;'>Top 10 Valued Customers (Revenue by Category)</h4>", unsafe_allow_html=True)
        # Get top 10 customers by revenue
        top_10_cust_names = filtered_df.groupby('CustomerName')['Amount'].sum().nlargest(10).index
        cust_rev_filtered = filtered_df[filtered_df['CustomerName'].isin(top_10_cust_names)]
        cust_rev_cat = cust_rev_filtered.groupby(['CustomerName', 'Category'])['Amount'].sum().reset_index()
        
        fig_cust_rev = px.bar(
            cust_rev_cat,
            x='Amount',
            y='CustomerName',
            color='Category',
            orientation='h',
            labels={'Amount': 'Revenue (₹)', 'CustomerName': 'Customer', 'Category': 'Category'},
            color_discrete_map={'Electronics': '#6366f1', 'Furniture': '#8b5cf6', 'Clothing': '#ec4899'}
        )
        fig_cust_rev.update_layout(
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
            **plotly_layout_defaults
        )
        fig_cust_rev.update_yaxes(categoryorder="total ascending")
        st.plotly_chart(fig_cust_rev, use_container_width=True)
        
    with cust_cols[1]:
        st.markdown("<h4 style='font-size: 18px; font-weight: 700; color:#fff;'>Top 10 Most Profitable Customers (Profit by Category)</h4>", unsafe_allow_html=True)
        # Get top 10 customers by profit
        top_10_prof_names = filtered_df.groupby('CustomerName')['Profit'].sum().nlargest(10).index
        cust_prof_filtered = filtered_df[filtered_df['CustomerName'].isin(top_10_prof_names)]
        cust_prof_cat = cust_prof_filtered.groupby(['CustomerName', 'Category'])['Profit'].sum().reset_index()
        
        fig_cust_prof = px.bar(
            cust_prof_cat,
            x='Profit',
            y='CustomerName',
            color='Category',
            orientation='h',
            labels={'Profit': 'Profit (₹)', 'CustomerName': 'Customer', 'Category': 'Category'},
            color_discrete_map={'Electronics': '#6366f1', 'Furniture': '#8b5cf6', 'Clothing': '#ec4899'}
        )
        fig_cust_prof.update_layout(
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
            **plotly_layout_defaults
        )
        fig_cust_prof.update_yaxes(categoryorder="total ascending")
        st.plotly_chart(fig_cust_prof, use_container_width=True)

# ----------------- TAB 4: PROFIT & LOSS ANALYSIS -----------------
with main_tabs[3]:
    st.markdown("<h3 style='font-size: 22px; font-weight: 800; color:#fff; margin-bottom: 5px;'>💹 Profit & Loss Deep Dive</h3>", unsafe_allow_html=True)
    st.markdown("<p style='color:#64748b; font-size:13px; margin-bottom: 25px;'>Detailed breakdown of profitability — identify winners, losers, and trends across time, categories, and geography.</p>", unsafe_allow_html=True)

    # ── P&L Summary KPI Row ──
    pnl_total_profit  = filtered_df[filtered_df['Profit'] >= 0]['Profit'].sum()
    pnl_total_loss    = filtered_df[filtered_df['Profit'] <  0]['Profit'].sum()
    pnl_net           = pnl_total_profit + pnl_total_loss
    pnl_profit_orders = (filtered_df['Profit'] >= 0).sum()
    pnl_loss_orders   = (filtered_df['Profit'] <  0).sum()
    pnl_profit_pct    = pnl_profit_orders / len(filtered_df) * 100 if len(filtered_df) > 0 else 0

    pnl_col1, pnl_col2, pnl_col3, pnl_col4 = st.columns(4)
    with pnl_col1:
        st.markdown(textwrap.dedent(f"""
        <div style='background:linear-gradient(135deg,#064e3b,#065f46);border:1px solid #059669;
        padding:18px;border-radius:14px;box-shadow:0 4px 15px rgba(0,0,0,0.3);'>
            <p style='margin:0;font-size:12px;color:#6ee7b7;font-weight:700;text-transform:uppercase;letter-spacing:1px;'>✅ Total Profit Earned</p>
            <h2 style='margin:8px 0 0;color:#fff;font-size:24px;font-weight:800;'>₹{pnl_total_profit:,.0f}</h2>
        </div>"""), unsafe_allow_html=True)
    with pnl_col2:
        st.markdown(textwrap.dedent(f"""
        <div style='background:linear-gradient(135deg,#7f1d1d,#991b1b);border:1px solid #dc2626;
        padding:18px;border-radius:14px;box-shadow:0 4px 15px rgba(0,0,0,0.3);'>
            <p style='margin:0;font-size:12px;color:#fca5a5;font-weight:700;text-transform:uppercase;letter-spacing:1px;'>❌ Total Loss Incurred</p>
            <h2 style='margin:8px 0 0;color:#fff;font-size:24px;font-weight:800;'>₹{pnl_total_loss:,.0f}</h2>
        </div>"""), unsafe_allow_html=True)
    with pnl_col3:
        net_color = '#064e3b' if pnl_net >= 0 else '#7f1d1d'
        net_border = '#059669' if pnl_net >= 0 else '#dc2626'
        net_label_color = '#6ee7b7' if pnl_net >= 0 else '#fca5a5'
        st.markdown(textwrap.dedent(f"""
        <div style='background:linear-gradient(135deg,{net_color},{net_border});border:1px solid {net_border};
        padding:18px;border-radius:14px;box-shadow:0 4px 15px rgba(0,0,0,0.3);'>
            <p style='margin:0;font-size:12px;color:{net_label_color};font-weight:700;text-transform:uppercase;letter-spacing:1px;'>⚖️ Net P&L</p>
            <h2 style='margin:8px 0 0;color:#fff;font-size:24px;font-weight:800;'>₹{pnl_net:,.0f}</h2>
        </div>"""), unsafe_allow_html=True)
    with pnl_col4:
        st.markdown(textwrap.dedent(f"""
        <div style='background:linear-gradient(135deg,#1e1b4b,#312e81);border:1px solid #4338ca;
        padding:18px;border-radius:14px;box-shadow:0 4px 15px rgba(0,0,0,0.3);'>
            <p style='margin:0;font-size:12px;color:#a5b4fc;font-weight:700;text-transform:uppercase;letter-spacing:1px;'>🎯 Profitable Transactions</p>
            <h2 style='margin:8px 0 0;color:#fff;font-size:24px;font-weight:800;'>{pnl_profit_pct:.1f}%</h2>
            <p style='margin:4px 0 0;font-size:11px;color:#94a3b8;'>{pnl_profit_orders:,} profit | {pnl_loss_orders:,} loss</p>
        </div>"""), unsafe_allow_html=True)

    st.markdown("<hr style='border:0.5px solid #23273a;margin:28px 0;'>", unsafe_allow_html=True)

    # ── Row 1: Monthly P&L Bar + Category Split ──
    row_pnl1 = st.columns([3, 2])

    with row_pnl1[0]:
        st.markdown("<h4 style='font-size:18px;font-weight:700;color:#fff;margin-bottom:8px;'>📅 Monthly Profit & Loss Trend</h4>", unsafe_allow_html=True)
        monthly_pnl = filtered_df.groupby('YearMonth')['Profit'].sum().reset_index().sort_values('YearMonth')
        monthly_pnl['Color']  = monthly_pnl['Profit'].apply(lambda x: '#10b981' if x >= 0 else '#ef4444')
        monthly_pnl['Status'] = monthly_pnl['Profit'].apply(lambda x: 'Profit' if x >= 0 else 'Loss')

        fig_monthly_pnl = go.Figure()
        for status, color in [('Profit', '#10b981'), ('Loss', '#ef4444')]:
            mask = monthly_pnl['Status'] == status
            fig_monthly_pnl.add_trace(go.Bar(
                x=monthly_pnl[mask]['YearMonth'],
                y=monthly_pnl[mask]['Profit'],
                name=status,
                marker_color=color,
                marker_line_width=0,
                hovertemplate=f'Month: %{{x}}<br>{status}: ₹%{{y:,.0f}}<extra></extra>'
            ))
        # Zero reference line
        fig_monthly_pnl.add_hline(y=0, line_color='#f59e0b', line_dash='dot', line_width=1.5,
                                   annotation_text='Break-even', annotation_font_color='#f59e0b')
        fig_monthly_pnl.update_layout(
            barmode='relative',
            legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1),
            **plotly_layout_defaults
        )
        st.plotly_chart(fig_monthly_pnl, use_container_width=True)

    with row_pnl1[1]:
        st.markdown("<h4 style='font-size:18px;font-weight:700;color:#fff;margin-bottom:8px;'>🏷️ Category P&L Split</h4>", unsafe_allow_html=True)
        cat_pnl = filtered_df.groupby('Category').agg(
            Profit_Sum=('Profit', lambda x: x[x >= 0].sum()),
            Loss_Sum=('Profit',   lambda x: x[x <  0].sum())
        ).reset_index()

        fig_cat_pnl = go.Figure()
        fig_cat_pnl.add_trace(go.Bar(
            name='Profit', x=cat_pnl['Category'], y=cat_pnl['Profit_Sum'],
            marker_color='#10b981',
            hovertemplate='Category: %{x}<br>Profit: ₹%{y:,.0f}<extra></extra>'
        ))
        fig_cat_pnl.add_trace(go.Bar(
            name='Loss', x=cat_pnl['Category'], y=cat_pnl['Loss_Sum'],
            marker_color='#ef4444',
            hovertemplate='Category: %{x}<br>Loss: ₹%{y:,.0f}<extra></extra>'
        ))
        fig_cat_pnl.update_layout(
            barmode='group',
            legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1),
            **plotly_layout_defaults
        )
        st.plotly_chart(fig_cat_pnl, use_container_width=True)

    # ── Row 2: Sub-Category P&L + Profit Margin Bars ──
    st.markdown("<hr style='border:0.5px solid #23273a;margin:20px 0;'>", unsafe_allow_html=True)
    row_pnl2 = st.columns([1, 1])

    with row_pnl2[0]:
        st.markdown("<h4 style='font-size:18px;font-weight:700;color:#fff;margin-bottom:8px;'>📦 Sub-Category Net Profit/Loss</h4>", unsafe_allow_html=True)
        subcat_pnl = filtered_df.groupby(['Sub-Category', 'Category'])['Profit'].sum().reset_index()
        subcat_pnl = subcat_pnl.sort_values('Profit', ascending=True)
        subcat_pnl['Bar_Color'] = subcat_pnl['Profit'].apply(lambda x: '#10b981' if x >= 0 else '#ef4444')

        fig_subcat_pnl = go.Figure(go.Bar(
            x=subcat_pnl['Profit'],
            y=subcat_pnl['Sub-Category'],
            orientation='h',
            marker_color=subcat_pnl['Bar_Color'],
            marker_line_width=0,
            text=subcat_pnl['Profit'].apply(lambda x: f'₹{x:,.0f}'),
            textposition='outside',
            textfont=dict(color='#e2e8f0', size=11),
            hovertemplate='Sub-Category: %{y}<br>Net P&L: ₹%{x:,.0f}<extra></extra>'
        ))
        fig_subcat_pnl.add_vline(x=0, line_color='#f59e0b', line_dash='dot', line_width=1.5)
        fig_subcat_pnl.update_layout(
            showlegend=False,
            **plotly_layout_defaults
        )
        st.plotly_chart(fig_subcat_pnl, use_container_width=True)

    with row_pnl2[1]:
        st.markdown("<h4 style='font-size:18px;font-weight:700;color:#fff;margin-bottom:8px;'>📊 Sub-Category Profit Margin %</h4>", unsafe_allow_html=True)
        subcat_margin = filtered_df.groupby('Sub-Category').agg(
            Amount=('Amount', 'sum'), Profit=('Profit', 'sum')
        ).reset_index()
        subcat_margin['Margin'] = (subcat_margin['Profit'] / subcat_margin['Amount'] * 100).round(1)
        subcat_margin = subcat_margin.sort_values('Margin', ascending=True)
        subcat_margin['Bar_Color'] = subcat_margin['Margin'].apply(
            lambda x: '#10b981' if x >= 10 else ('#f59e0b' if x >= 0 else '#ef4444')
        )

        fig_margin = go.Figure(go.Bar(
            x=subcat_margin['Margin'],
            y=subcat_margin['Sub-Category'],
            orientation='h',
            marker_color=subcat_margin['Bar_Color'],
            marker_line_width=0,
            text=subcat_margin['Margin'].apply(lambda x: f'{x:.1f}%'),
            textposition='outside',
            textfont=dict(color='#e2e8f0', size=11),
            hovertemplate='Sub-Category: %{y}<br>Margin: %{x:.1f}%<extra></extra>'
        ))
        fig_margin.add_vline(x=0, line_color='#ef4444', line_dash='dot', line_width=1.5,
                             annotation_text='0%', annotation_font_color='#ef4444')
        fig_margin.add_vline(x=10, line_color='#10b981', line_dash='dash', line_width=1,
                             annotation_text='10% target', annotation_font_color='#10b981')
        fig_margin.update_layout(
            showlegend=False,
            **plotly_layout_defaults
        )
        st.plotly_chart(fig_margin, use_container_width=True)

    # ── Row 3: Loss-making Cities + Monthly Heatmap ──
    st.markdown("<hr style='border:0.5px solid #23273a;margin:20px 0;'>", unsafe_allow_html=True)
    row_pnl3 = st.columns([1, 1])

    with row_pnl3[0]:
        st.markdown("<h4 style='font-size:18px;font-weight:700;color:#fff;margin-bottom:8px;'>🔴 Top Loss-Making Cities</h4>", unsafe_allow_html=True)
        city_pnl = filtered_df.groupby('City')['Profit'].sum().reset_index()
        loss_cities = city_pnl[city_pnl['Profit'] < 0].sort_values('Profit').head(10)

        if len(loss_cities) > 0:
            fig_loss_city = go.Figure(go.Bar(
                x=loss_cities['Profit'],
                y=loss_cities['City'],
                orientation='h',
                marker_color='#ef4444',
                marker_line_width=0,
                text=loss_cities['Profit'].apply(lambda x: f'₹{x:,.0f}'),
                textposition='outside',
                textfont=dict(color='#fca5a5', size=11),
                hovertemplate='City: %{y}<br>Loss: ₹%{x:,.0f}<extra></extra>'
            ))
            fig_loss_city.update_layout(
                showlegend=False,
                **plotly_layout_defaults
            )
            st.plotly_chart(fig_loss_city, use_container_width=True)
        else:
            st.success('🎉 No loss-making cities in the selected period!')

    with row_pnl3[1]:
        st.markdown("<h4 style='font-size:18px;font-weight:700;color:#fff;margin-bottom:8px;'>🌡️ Monthly Profit Heatmap by Category</h4>", unsafe_allow_html=True)
        heatmap_data = filtered_df.groupby(['MonthName', 'Month', 'Category'])['Profit'].sum().reset_index()
        heatmap_pivot = heatmap_data.pivot_table(
            index='Category', columns='MonthName', values='Profit', aggfunc='sum'
        )
        # Sort columns by month number
        month_order_map = {'Jan':1,'Feb':2,'Mar':3,'Apr':4,'May':5,'Jun':6,
                           'Jul':7,'Aug':8,'Sep':9,'Oct':10,'Nov':11,'Dec':12}
        sorted_cols = sorted(heatmap_pivot.columns, key=lambda m: month_order_map.get(m, 13))
        heatmap_pivot = heatmap_pivot[sorted_cols].fillna(0)

        fig_heatmap = go.Figure(go.Heatmap(
            z=heatmap_pivot.values,
            x=heatmap_pivot.columns.tolist(),
            y=heatmap_pivot.index.tolist(),
            colorscale=[
                [0.0, '#7f1d1d'], [0.4, '#ef4444'],
                [0.5, '#fbbf24'],
                [0.6, '#84cc16'], [1.0, '#064e3b']
            ],
            zmid=0,
            text=[[f'₹{v:,.0f}' for v in row] for row in heatmap_pivot.values],
            texttemplate='%{text}',
            textfont=dict(color='white', size=10),
            hovertemplate='Category: %{y}<br>Month: %{x}<br>Profit: ₹%{z:,.0f}<extra></extra>',
            colorbar=dict(
                title=dict(text='Profit (₹)', font=dict(color='#a5b4fc')),
                tickfont=dict(color='#e2e8f0'),
                bgcolor='rgba(15,17,26,0.8)',
                bordercolor='#23273a'
            )
        ))
        fig_heatmap.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Outfit, sans-serif', color='#e2e8f0'),
            margin=dict(l=40, r=40, t=30, b=40),
            xaxis=dict(gridcolor='#23273a'),
            yaxis=dict(gridcolor='#23273a')
        )
        st.plotly_chart(fig_heatmap, use_container_width=True)

# ----------------- TAB 5: TRANSACTIONS EXPLORER -----------------
with main_tabs[4]:
    st.markdown("<h3 style='font-size: 22px; font-weight: 800; color:#fff; margin-bottom: 10px;'>Transaction Query & Data Export</h3>", unsafe_allow_html=True)
    st.markdown("<p style='color:#a0aec0; font-size:14px; margin-bottom: 25px;'>Utilize this explorer to inspect, sort, and download individual transactional records matching your sidebar criteria.</p>", unsafe_allow_html=True)
    
    # Statistical Summary Card Grid
    stat_cols = st.columns(4)
    with stat_cols[0]:
        st.metric(label="Selected Total Transactions", value=f"{len(filtered_df):,}")
    with stat_cols[1]:
        st.metric(label="Average Transaction Revenue", value=f"₹{filtered_df['Amount'].mean():,.2f}" if len(filtered_df) > 0 else "₹0.00")
    with stat_cols[2]:
        st.metric(label="Average Transaction Profit", value=f"₹{filtered_df['Profit'].mean():,.2f}" if len(filtered_df) > 0 else "₹0.00")
    with stat_cols[3]:
        st.metric(label="Total Items Selected", value=f"{filtered_df['Quantity'].sum():,}")
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Raw dataframe
    display_df = filtered_df[[
        'Order ID', 'Order Date', 'CustomerName', 'State', 'City', 
        'Category', 'Sub-Category', 'PaymentMode', 'Amount', 'Profit', 'Quantity'
    ]].copy()
    
    # Reformat Date for presentation
    display_df['Order Date'] = display_df['Order Date'].dt.strftime('%d-%m-%Y')
    
    # Data Table
    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Amount": st.column_config.NumberColumn(format="₹%d"),
            "Profit": st.column_config.NumberColumn(format="₹%d"),
            "Quantity": st.column_config.NumberColumn(format="%d pcs")
        }
    )
    
    # Export options
    st.markdown("<br>", unsafe_allow_html=True)
    export_col1, export_col2 = st.columns([1, 4])
    with export_col1:
        # Convert df to csv bytes
        csv_bytes = filtered_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Filtered CSV",
            data=csv_bytes,
            file_name=f"sales_filtered_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
            use_container_width=True
        )
