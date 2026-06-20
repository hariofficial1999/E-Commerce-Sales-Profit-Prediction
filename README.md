# 📊 Sales & Profit Analysis — Command Center

> A full-stack data analytics project combining **Exploratory Data Analysis**, **Machine Learning**, **Interactive Streamlit Dashboards**, and **Power BI** reporting on an Indian e-commerce sales dataset.

---

## 🗂️ Project Structure

```
Sales Analysis/
│
├── 📓 Notebooks
│   ├── Data.ipynb                        # Initial data loading & exploration
│   ├── Sales data.ipynb                  # Core sales EDA & visualizations
│   ├── ML_Sales_Analysis.ipynb           # Machine Learning model training
│   └── MYSQL.ipynb                       # MySQL database integration
│
├── 📁 Data Files
│   ├── sales analysis.csv                # Raw sales dataset
│   ├── Orders.csv                        # Order-level transaction data
│   ├── Details.csv                       # Order detail / line-item data
│   ├── cleaned_sales_analysis.csv        # Cleaned & feature-engineered dataset
│   └── sales_ml_prediction_output.csv    # ML model prediction results
│
├── 🤖 ML Models (Pickle Files)
│   ├── classification_model.pkl          # Profit/Loss classification model
│   ├── regression_model.pkl              # Profit regression model
│   └── dropdown_values.pkl               # Encoded dropdown values for inference
│
├── 🖥️ Streamlit Apps
│   ├── app.py                            # Main Sales Analysis Dashboard
│   └── ml_app.py                         # ML Prediction App
│
├── 📊 Power BI Reports
│   ├── sales_analysis.pbix               # Full Sales & Profit analysis report
│   ├── sales.pbix                        # Summary sales report
│   └── IPL.pbix                          # IPL dataset report
│
├── 🖼️ Visualizations / Images
│   ├── actual_vs_predicted_profit.png    # Regression model accuracy plot
│   ├── confusion_matrix.png              # Classification model confusion matrix
│   ├── feature_importance.png            # Feature importance chart
│   └── negative_profit_analysis.png      # Deep-dive into loss-making orders
│
├── 🐍 Utility Scripts
│   ├── why_negative_profit.py            # Script to analyze negative profit causes
│   └── add_cell.py                       # Jupyter cell manipulation helper
│
├── 📋 Documentation
│   ├── PowerBI_Dashboard_Guide.md        # Step-by-step Power BI build guide
│   └── README.md                         # This file
│
└── requirements.txt                      # Python dependencies
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Power BI Desktop (for `.pbix` files) — [Download here](https://powerbi.microsoft.com/desktop)
- MySQL Server (optional, for `MYSQL.ipynb`)

### Installation

```bash
# Clone or navigate to the project directory
cd "d:\Sales Analysis"

# Install Python dependencies
pip install -r requirements.txt
```

### Additional Dependencies

```bash
pip install scikit-learn joblib mysql-connector-python sqlalchemy pymysql jupyter
```

---

## 🖥️ Running the Streamlit Apps

### 1. Main Sales Dashboard (`app.py`)

```bash
streamlit run app.py
```

Features:
- 📈 **Executive Dashboard** — KPI cards, revenue & profit trends
- 🏷️ **Product & Category Insights** — Treemap, sub-category breakdown
- 🌍 **Geographic & Customer Analysis** — City/State bubble maps, top customers
- 💹 **Profit & Loss Analysis** — Monthly P&L bars, heatmaps, loss-maker drill-down
- 🔍 **Transactions Explorer** — Filterable data table with CSV export

### 2. ML Prediction App (`ml_app.py`)

```bash
streamlit run ml_app.py
```

Features:
- Predict whether an order will be **profitable or a loss** (classification)
- Predict the **exact profit value** (regression)
- Interactive input form with dropdowns for Category, Sub-Category, City, State, Payment Mode

---

## 📓 Notebooks Overview

| Notebook | Purpose |
|---|---|
| `Data.ipynb` | Load raw CSVs, inspect shape, dtypes, null values |
| `Sales data.ipynb` | Full EDA — distributions, correlations, category analysis, geographic insights |
| `ML_Sales_Analysis.ipynb` | Feature engineering, model training (Random Forest), evaluation, pickle export |
| `MYSQL.ipynb` | Connect to MySQL, push cleaned data to DB, run SQL queries |

---

## 🤖 Machine Learning Models

### Classification Model (`classification_model.pkl`)
- **Task**: Predict if an order results in a **Profit** or **Loss**
- **Algorithm**: Random Forest Classifier
- **Target**: Binary label derived from `Profit >= 0`
- **Evaluation**: Confusion matrix (`confusion_matrix.png`)

### Regression Model (`regression_model.pkl`)
- **Task**: Predict the **exact profit value** (₹) for an order
- **Algorithm**: Random Forest Regressor
- **Evaluation**: Actual vs Predicted scatter plot (`actual_vs_predicted_profit.png`)

### Key Features Used
- `Category`, `Sub-Category`
- `City`, `State`
- `Payment Mode`
- `Quantity`, `Amount`

---

## 📊 Power BI Reports

| File | Description |
|---|---|
| `sales_analysis.pbix` | 5-page full sales & profit intelligence report |
| `sales.pbix` | Lightweight summary dashboard |
| `IPL.pbix` | IPL cricket dataset report (bonus project) |

Refer to **[`PowerBI_Dashboard_Guide.md`](./PowerBI_Dashboard_Guide.md)** for the complete step-by-step guide to recreate the Streamlit dashboard in Power BI, including:
- DAX measures
- Dark theme colors
- Slicer sync setup
- Conditional formatting rules

---

## 📁 Dataset Description

### `cleaned_sales_analysis.csv` (Primary Dataset)

| Column | Type | Description |
|---|---|---|
| `Order ID` | String | Unique order identifier |
| `Order Date` | Date | Date of order placement |
| `CustomerName` | String | Customer full name |
| `State` | String | Indian state |
| `City` | String | City of delivery |
| `Category` | String | Electronics / Furniture / Clothing |
| `Sub-Category` | String | Product sub-type |
| `PaymentMode` | String | COD / Credit Card / Debit Card / EMI / UPI |
| `Quantity` | Integer | Units ordered |
| `Amount` | Float | Revenue (₹) |
| `Profit` | Float | Profit/Loss (₹) — negative means loss |

---

## 🎨 Design Theme

The Streamlit dashboards use a premium dark-glassmorphism design:

| Element | Color |
|---|---|
| Background | `#0f111a` |
| Sidebar | `#151824` |
| Card Background | `#181b2a` |
| Primary Accent | `#8b5cf6` (violet) |
| Revenue | `#6366f1` (indigo) |
| Profit | `#10b981` (green) |
| Loss | `#ef4444` (red) |
| Warning | `#f59e0b` (amber) |

---

## 🔍 Key Insights (from Analysis)

- **Electronics** drives the highest revenue but has variable profit margins
- **Clothing** has consistent margins with high volume
- **Furniture** shows the most loss-making orders
- **COD (Cash on Delivery)** orders have higher return/loss rates
- Several cities and sub-categories (e.g., Tables, Bookcases) consistently produce negative profit

---

## 📦 Dependencies

```
streamlit
pandas
plotly
scikit-learn
joblib
sqlalchemy
pymysql
mysql-connector-python
jupyter
```

---

## 👤 Author

**Sales Analysis Project**  
Built with Python · Streamlit · Power BI · scikit-learn · MySQL  
Date: June 2026
