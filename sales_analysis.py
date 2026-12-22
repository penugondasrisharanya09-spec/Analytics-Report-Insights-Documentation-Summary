from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
df = pd.read_csv(ROOT / "data" / "sales_data.csv")
print("Dataset shape:", df.shape)
print("Missing values:", int(df.isna().sum().sum()))
print("Duplicate rows:", int(df.duplicated().sum()))
monthly = df.groupby("month", as_index=False)[["revenue_inr", "profit_inr"]].sum()
category = df.groupby("category", as_index=False)[["revenue_inr", "profit_inr"]].sum()
region = df.groupby("region", as_index=False)[["revenue_inr", "profit_inr"]].sum()
product = df.groupby("product", as_index=False)[["revenue_inr", "profit_inr"]].sum()
for name, frame in [("monthly_summary", monthly), ("category_summary", category), ("region_summary", region), ("product_summary", product)]:
    frame.to_csv(OUT / f"{name}.csv", index=False)
print("Revenue:", df.revenue_inr.sum())
print("Profit:", df.profit_inr.sum())
print("Profit margin (%):", round(df.profit_inr.sum()/df.revenue_inr.sum()*100, 2))
plots = [(monthly, "month", "revenue_inr", "Monthly Sales Revenue", "monthly_revenue_trend.png"),
         (category, "category", "revenue_inr", "Revenue by Product Category", "revenue_by_category.png"),
         (region, "region", "revenue_inr", "Revenue by Region", "revenue_by_region.png"),
         (product, "product", "profit_inr", "Profit by Product", "profit_by_product.png")]
for frame, x, y, title, filename in plots:
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(frame[x].astype(str), frame[y]) if x != "month" else ax.plot(frame[x], frame[y], marker="o")
    ax.set_title(title); ax.set_ylabel("INR"); ax.tick_params(axis="x", rotation=15)
    fig.tight_layout(); fig.savefig(OUT / filename, dpi=150); plt.close(fig)
print("Charts and summary files saved in outputs/.")
