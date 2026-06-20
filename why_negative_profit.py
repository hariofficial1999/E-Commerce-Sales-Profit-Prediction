# ── WHY NEGATIVE PROFIT? – REASON ANALYSIS ──────────────────────────

loss_df = df[df["Profit"] < 0].copy()

print(f"Total Negative Profit (Loss) Orders : {len(loss_df)}")
print(f"Total Loss Amount                   : Rs. {loss_df['Profit'].sum():,.2f}")
print()

# REASON 1 : Amount < Loss magnitude  →  Cost > Selling Price
cost_reason = loss_df[loss_df["Amount"] <= abs(loss_df["Profit"])]
print(f"Reason 1 – Cost > Selling Price     : {len(cost_reason)} orders")

# REASON 2 : Small Amount (low selling price → delivery cost eats profit)
small_amt = loss_df[loss_df["Amount"] < 50]
print(f"Reason 2 – Very Small Amount (<50)  : {len(small_amt)} orders")

# REASON 3 : Category with most losses
cat_loss = loss_df["Category"].value_counts()
print(f"\nReason 3 – Loss by Category:")
print(cat_loss.to_string())

# REASON 4 : Sub-Category with most losses
sub_loss = loss_df["Sub-Category"].value_counts().head(5)
print(f"\nReason 4 – Top 5 Loss Sub-Categories:")
print(sub_loss.to_string())

# REASON 5 : Payment Mode with most losses
pay_loss = loss_df["PaymentMode"].value_counts()
print(f"\nReason 5 – Loss by Payment Mode:")
print(pay_loss.to_string())

# SUMMARY TABLE
print("\n" + "="*45)
print("  REASON SUMMARY – WHY NEGATIVE PROFIT?")
print("="*45)
print("  1. Cost price > Selling price")
print("  2. Very low amount orders (delivery loss)")
print("  3. Clothing category – highest loss orders")
print("  4. Hankerchief / Saree – most loss items")
print("  5. COD orders – more returns/losses")
print("="*45)
