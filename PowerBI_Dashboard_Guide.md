# 📊 Power BI Dashboard — Complete Guide
### Recreating the Streamlit "Sales & Profit Analysis Command Center" in Power BI

---

> [!IMPORTANT]
> **Requirement:** Power BI Desktop (Free) — Download from https://powerbi.microsoft.com/desktop
> **Data File:** `Cleaned_sales_analysis.csv` (already in your workspace at `d:\Sales Analysis\`)

---

## 🗺️ Overview — What We Are Building

| Streamlit Tab | Power BI Page |
|---|---|
| 📈 Executive Dashboard | Page 1 — Executive Overview |
| 🏷️ Product & Category Insights | Page 2 — Product Analysis |
| 🌍 Geographic & Customer Analysis | Page 3 — Geo & Customer |
| 💹 Profit & Loss Analysis | Page 4 — P&L Deep Dive |
| 🔍 Transactions Explorer | Page 5 — Data Explorer |

---

## ✅ STEP 1 — Load the CSV Data

1. Open **Power BI Desktop**
2. Click **Home → Get Data → Text/CSV**
3. Browse to: `d:\Sales Analysis\Cleaned_sales_analysis.csv`
4. Click **Load**

> [!NOTE]
> If Power BI shows a preview, check the data looks correct (1500 rows, columns like Order ID, Amount, Profit etc.), then click **Load**.

---

## ✅ STEP 2 — Clean Data in Power Query

Click **Home → Transform Data** to open Power Query Editor.

### Change Column Data Types

| Column | Action | How |
|---|---|---|
| `Order Date` | Change to **Date** | Right-click column → Change Type → Date |
| `Amount` | Change to **Decimal Number** | Right-click column → Change Type → Decimal Number |
| `Profit` | Change to **Decimal Number** | Right-click column → Change Type → Decimal Number |
| `Quantity` | Change to **Whole Number** | Right-click column → Change Type → Whole Number |

### Add Calculated Date Columns

Go to **Add Column → Date** for each:

```
Add Column → Date → Year          → Rename to "Year"
Add Column → Date → Month         → Rename to "Month Number"
Add Column → Date → Month Name    → Rename to "MonthName"
Add Column → Date → Start of Month → Rename to "YearMonth"
```

Click **Close & Apply** ✅

---

## ✅ STEP 3 — Create DAX Measures

In the **Data panel** (right side), right-click the table → **New Measure**.
Create these one by one:

### 💰 Revenue & Profit Measures

```dax
Total Revenue =
SUM('Cleaned_sales_analysis'[Amount])
```

```dax
Total Profit =
SUM('Cleaned_sales_analysis'[Profit])
```

```dax
Profit Margin % =
DIVIDE([Total Profit], [Total Revenue], 0) * 100
```

```dax
Total Orders =
DISTINCTCOUNT('Cleaned_sales_analysis'[Order ID])
```

```dax
Total Quantity =
SUM('Cleaned_sales_analysis'[Quantity])
```

```dax
Avg Order Value =
DIVIDE([Total Revenue], [Total Orders], 0)
```

### 📉 P&L Measures

```dax
Total Profit Earned =
CALCULATE(
    SUM('Cleaned_sales_analysis'[Profit]),
    'Cleaned_sales_analysis'[Profit] >= 0
)
```

```dax
Total Loss Incurred =
CALCULATE(
    SUM('Cleaned_sales_analysis'[Profit]),
    'Cleaned_sales_analysis'[Profit] < 0
)
```

```dax
Net PnL =
[Total Profit Earned] + [Total Loss Incurred]
```

```dax
Profitable Transactions % =
DIVIDE(
    COUNTROWS(FILTER('Cleaned_sales_analysis', 'Cleaned_sales_analysis'[Profit] >= 0)),
    COUNTROWS('Cleaned_sales_analysis'),
    0
) * 100
```

```dax
Loss Transactions Count =
COUNTROWS(FILTER('Cleaned_sales_analysis', 'Cleaned_sales_analysis'[Profit] < 0))
```

---

## ✅ STEP 4 — Apply Dark Theme

```
View → Themes → Browse for Themes
```

**OR** customize manually:
```
View → Themes → Customize Current Theme

Background:      #0f111a
Text:            #e2e8f0
Accent 1:        #8b5cf6  (violet)
Accent 2:        #10b981  (green)
Accent 3:        #ef4444  (red)
Font:            Segoe UI  (or import Outfit from custom visual)
```

> [!TIP]
> Go to **View → Page Background** on each page → set color to `#0f111a` and transparency to 0%.

---

## ✅ STEP 5 — Setup Slicers (Sidebar Filters)

Add these **Slicer visuals** on the LEFT side of each page (like a sidebar):

| Slicer | Field | Style |
|---|---|---|
| 📅 Date Range | `Order Date` | **Between** (shows slider) |
| 🏷️ Category | `Category` | **Dropdown** |
| 📦 Sub-Category | `Sub-Category` | **Dropdown** |
| 🌍 State | `State` | **Dropdown** |
| 🏙️ City | `City` | **Dropdown** |
| 💳 Payment Mode | `PaymentMode` | **List** |

**Format slicers:**
- Background: `#151824`
- Font color: `#e2e8f0`
- Border: `1px solid #23273a`

> [!TIP]
> To sync slicers across all pages: **View → Sync Slicers** → select all pages for each slicer.

---

## ✅ STEP 6 — Page 1: Executive Dashboard

### 🔢 KPI Cards (Top Row — 4 Cards)

Insert 4 **Card visuals**:

| Card | Measure | Format |
|---|---|---|
| 💰 Total Revenue | `[Total Revenue]` | ₹ Currency, 0 decimal |
| 📈 Total Profit | `[Total Profit]` | ₹ Currency, 0 decimal |
| ⚖️ Profit Margin | `[Profit Margin %]` | % with 1 decimal |
| 📦 Total Orders | `[Total Orders]` | Whole number |

**Format each card:**
- Background: dark gradient (use conditional formatting)
- Font color: White
- Label color: `#a5b4fc`
- Border: colored (Revenue=`#4338ca`, Profit=`#059669`, Margin=`#7c3aed`, Orders=`#d97706`)

---

### 📈 Sales & Profit Trend (Line Chart)

```
Visual: Line Chart
X-axis:  YearMonth
Y-axis:  [Total Revenue]  (line 1 — color #6366f1)
Y-axis:  [Total Profit]   (line 2 — color #10b981)
```

Format:
- Background: transparent
- Grid lines: `#23273a`
- Data labels: ON

---

### 🍩 Payment Mode Donut Chart

```
Visual: Donut Chart
Legend:  PaymentMode
Values:  [Total Revenue]
Colors:  #6366f1, #10b981, #8b5cf6, #f59e0b, #3b82f6
```

---

### 📊 Top Performing Categories (Table or Bar)

```
Visual: Stacked Bar Chart
Y-axis:  Category
X-axis:  [Total Revenue]
Color:   per category
```

---

## ✅ STEP 7 — Page 2: Product & Category Insights

### 🌳 Treemap — Category > Sub-Category

```
Visual: Treemap
Category:  Category → Sub-Category
Values:    [Total Revenue]
Color:     [Profit Margin %] (diverging Red → Green)
```

---

### 📊 Sub-Category Revenue Bar Chart

```
Visual: Clustered Bar Chart
Y-axis:  Sub-Category
X-axis:  [Total Revenue]
Legend:  Category
Colors:  Electronics=#6366f1, Furniture=#8b5cf6, Clothing=#ec4899
```

---

### 🔵 Revenue vs Profit Scatter

```
Visual: Scatter Chart
X-axis:  [Total Revenue]
Y-axis:  [Total Profit]
Size:    [Total Revenue]
Legend:  Category
Details: Sub-Category
```

Add a **Reference Line** at Y=0 (profit threshold line):
```
Analytics → Constant Line → Value=0 → Color=Red, Dashed
```

---

## ✅ STEP 8 — Page 3: Geographic & Customer Analysis

### 🗺️ City Bubble Map

```
Visual: Map  OR  Azure Maps (recommended)
Location:  City
Size:      [Total Revenue]
Color:     [Total Profit]
Tooltips:  City, Revenue, Profit, Orders
```

Format:
- Map style: Dark
- Bubble color scale: Red (loss) → Green (profit)

> [!NOTE]
> Power BI uses Bing Maps by default. For India-specific maps, enable **Azure Maps** in Settings → Preview Features.

---

### 📊 State Performance Bar Chart

```
Visual: Clustered Bar Chart
Y-axis:  State (Top 12 by revenue)
X-axis:  [Total Revenue] and [Total Profit]
Colors:  Revenue=#8b5cf6, Profit=#10b981
```

Use **Top N Filter** on State:
```
Filters pane → State → Filter type: Top N → Show: Top 12 → By value: [Total Revenue]
```

---

### 🏙️ Top 10 Cities Bar

```
Visual: Bar Chart
Y-axis:  City
X-axis:  [Total Revenue]
Color:   [Total Profit] (diverging color scale)
Top N Filter: Top 10 cities by revenue
```

---

### 👥 Top 10 Customers Charts

```
Visual 1: Stacked Bar
Y-axis:  CustomerName
X-axis:  [Total Revenue]
Legend:  Category
Top N Filter: Top 10 by revenue

Visual 2: Stacked Bar
Y-axis:  CustomerName
X-axis:  [Total Profit]
Legend:  Category
Top N Filter: Top 10 by profit
```

---

## ✅ STEP 9 — Page 4: Profit & Loss Deep Dive

### 🔢 P&L KPI Cards (4 Cards)

| Card | Measure | Color |
|---|---|---|
| ✅ Total Profit Earned | `[Total Profit Earned]` | Green background |
| ❌ Total Loss Incurred | `[Total Loss Incurred]` | Red background |
| ⚖️ Net P&L | `[Net PnL]` | Green/Red conditional |
| 🎯 Profitable Tx % | `[Profitable Transactions %]` | Purple background |

---

### 📅 Monthly P&L Bar Chart (Green/Red bars)

```
Visual: Clustered Column Chart
X-axis:  YearMonth
Y-axis:  [Total Profit]
Color:   Use Conditional Formatting:
         Rules → If value >= 0 → #10b981 (green)
                 If value < 0  → #ef4444 (red)
```

Add Reference Line at 0:
```
Analytics → Constant Line → 0 → Color=#f59e0b → Dashed
```

---

### 🏷️ Category P&L Split (Grouped Bar)

```
Visual: Clustered Bar Chart
Y-axis:  Category
X-axis:  [Total Profit Earned] (green bar)
         [Total Loss Incurred] (red bar)
```

---

### 📦 Sub-Category Net P&L (Diverging Bar)

```
Visual: Bar Chart
Y-axis:  Sub-Category
X-axis:  [Total Profit]
Color:   Conditional → Green if positive, Red if negative
Sort:    By [Total Profit] Ascending
```

---

### 📊 Sub-Category Margin % Bar

```
Visual: Bar Chart
Y-axis:  Sub-Category
X-axis:  [Profit Margin %]
Color:   Conditional:
         >= 10% → #10b981 (green, good)
         0-10%  → #f59e0b (amber, ok)
         < 0%   → #ef4444 (red, loss)
```

Add Reference Lines:
```
Analytics → Constant Line at 0  → Red dashed
Analytics → Constant Line at 10 → Green dashed (target)
```

---

### 🔴 Loss-Making Cities Bar

```
Visual: Bar Chart
Y-axis:  City
X-axis:  [Total Profit]
Filter:  [Total Profit] < 0
Color:   #ef4444 (red)
Top N:   Bottom 10 by Profit
```

---

### 🌡️ Profit Heatmap (Matrix)

```
Visual: Matrix
Rows:    Category
Columns: MonthName
Values:  [Total Profit]
```

Format:
```
Cell elements → Background color → Diverging scale:
  Minimum: #7f1d1d (dark red)
  Center:  #fbbf24 (amber)   at value 0
  Maximum: #064e3b (dark green)
Font color: White
```

---

## ✅ STEP 10 — Page 5: Transactions Explorer

### 📋 Transaction Table

```
Visual: Table
Columns:
  Order ID | Order Date | CustomerName | State | City |
  Category | Sub-Category | PaymentMode | Amount | Profit | Quantity

Format:
  Amount → ₹ currency
  Profit → ₹ currency (conditional red if negative)
  Quantity → Whole number
```

### 📊 Summary Stats Cards (top row)

```
Card 1: Total Transactions    = COUNT(Order ID)
Card 2: Avg Transaction Value = [Avg Order Value]
Card 3: Avg Profit/Tx         = DIVIDE([Total Profit], COUNT(Order ID))
Card 4: Total Items           = [Total Quantity]
```

### 📥 Export Data

```
Right-click on Table visual → Export Data → CSV
```

> [!NOTE]
> Power BI applies all active slicer filters before exporting, just like the Streamlit Download CSV button.

---

## ✅ STEP 11 — Header Banner (Title Bar)

On each page, add a **Text Box** at the top:

```
Insert → Text Box

Text:   "Sales & Profit Analysis Command Center"
Font:   Segoe UI, 28px, Bold, White
```

Add a **Shape** behind it:
```
Insert → Shapes → Rectangle
Fill:     #1e1b4b  (dark purple gradient effect)
Border:   #8b5cf6 (violet), bottom only, 4px
```

For the "Active Filters" badge effect:
```
Insert → Text Box → "Active Records"
Background: #8b5cf6 with 15% transparency
Border:     #8b5cf6
Font:       White, Bold
```

---

## ✅ STEP 12 — Publish to Power BI Service

```
Home → Publish → Sign in with Microsoft Account
→ Select Workspace → Publish

URL: https://app.powerbi.com
→ Your report is now shareable online!
```

---

## 🔁 Streamlit vs Power BI — Full Feature Map

| Feature | Streamlit Code | Power BI Equivalent |
|---|---|---|
| `load_data()` | `pd.read_csv(...)` | Get Data → CSV |
| `@st.cache_data` | Cache decorator | Auto query cache |
| Column type fix | `pd.to_datetime()` | Power Query → Change Type |
| Calculated columns | `df['Year'] = ...` | Power Query → Add Column |
| KPI values | Python variables | DAX Measures |
| `filtered_df` | Pandas boolean filter | Slicer selections |
| Prior period % | Python delta calc | DAX `CALCULATE` + `DATEADD` |
| `plotly go.Scatter` | Line chart | Line Chart visual |
| `px.pie` | Donut chart | Donut Chart visual |
| `px.treemap` | Treemap | Treemap visual |
| `go.Bar` | Bar chart | Bar/Column Chart visual |
| `px.scatter_mapbox` | Map with bubbles | Azure Maps / Map visual |
| `go.Heatmap` | Color matrix | Matrix + conditional bg color |
| `st.tabs([...])` | Tab navigation | Report Pages |
| `st.sidebar` | Sidebar filters | Slicer Panel (left side) |
| `st.download_button` | CSV export | Right-click → Export Data |
| `kpi_card()` HTML | Custom HTML card | Card visual + formatting |
| `st.dataframe()` | Data table | Table visual |
| CSS dark theme | `#0f111a` bg | Theme + Page Background |

---

## 🎨 Color Reference (Match the Streamlit Theme)

| Purpose | Color Code |
|---|---|
| Background | `#0f111a` |
| Sidebar bg | `#151824` |
| Card bg | `#181b2a` |
| Primary accent | `#8b5cf6` (violet) |
| Revenue color | `#6366f1` (indigo) |
| Profit color | `#10b981` (green) |
| Loss color | `#ef4444` (red) |
| Warning/amber | `#f59e0b` |
| Text primary | `#ffffff` |
| Text secondary | `#94a3b8` |
| Text muted | `#64748b` |
| Grid lines | `#23273a` |

---

> [!TIP]
> Save this file as your reference. Work through one page at a time — start with Page 1 (Executive Dashboard), get it right, then copy the slicer panel to the other pages using **Sync Slicers**.
