import nbformat

nb_path = r'D:\Sales Analysis\Sales data.ipynb'
with open(nb_path, 'r', encoding='utf-8') as f:
    nb = nbformat.read(f, as_version=4)

cell_code = (
    "# WHY NEGATIVE PROFIT? - REASON ANALYSIS\n"
    "\n"
    "loss_df = df[df['Profit'] < 0].copy()\n"
    "\n"
    "print(f\"Total Negative Profit (Loss) Orders : {len(loss_df)}\")\n"
    "print(f\"Total Loss Amount                   : Rs. {loss_df['Profit'].sum():,.2f}\")\n"
    "print()\n"
    "\n"
    "# REASON 1 : Cost > Selling Price\n"
    "cost_reason = loss_df[loss_df['Amount'] <= abs(loss_df['Profit'])]\n"
    "print(f\"Reason 1 - Cost > Selling Price     : {len(cost_reason)} orders\")\n"
    "\n"
    "# REASON 2 : Very small amount orders\n"
    "small_amt = loss_df[loss_df['Amount'] < 50]\n"
    "print(f\"Reason 2 - Very Small Amount (<50)  : {len(small_amt)} orders\")\n"
    "\n"
    "# REASON 3 : Category-wise loss\n"
    "print('\\nReason 3 - Loss by Category:')\n"
    "print(loss_df['Category'].value_counts().to_string())\n"
    "\n"
    "# REASON 4 : Top 5 Sub-Category loss\n"
    "print('\\nReason 4 - Top 5 Loss Sub-Categories:')\n"
    "print(loss_df['Sub-Category'].value_counts().head(5).to_string())\n"
    "\n"
    "# REASON 5 : Payment Mode loss\n"
    "print('\\nReason 5 - Loss by Payment Mode:')\n"
    "print(loss_df['PaymentMode'].value_counts().to_string())\n"
    "\n"
    "print('\\n' + '='*45)\n"
    "print('  REASON SUMMARY - WHY NEGATIVE PROFIT?')\n"
    "print('='*45)\n"
    "print('  1. Cost price > Selling price')\n"
    "print('  2. Very low amount (<50) orders')\n"
    "print('  3. Clothing - highest loss category')\n"
    "print('  4. Saree / Hankerchief - most loss items')\n"
    "print('  5. COD orders - more returns and losses')\n"
    "print('='*45)\n"
)

new_cell = nbformat.v4.new_code_cell(source=cell_code)
nb.cells.append(new_cell)

with open(nb_path, 'w', encoding='utf-8') as f:
    nbformat.write(nb, f)

print("Cell added successfully to Sales data.ipynb")
print(f"Total cells now: {len(nb.cells)}")
