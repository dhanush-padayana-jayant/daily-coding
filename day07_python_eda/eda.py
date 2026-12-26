"""Day 7 - Data analysis: pandas groupby / pivot on a small synthetic sales table.

Run:  python eda.py   (writes sales_by_region.png)
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(1)
df = pd.DataFrame({
    "region": rng.choice(["North", "South", "East", "West"], 400),
    "month": rng.integers(1, 13, 400),
    "units": rng.poisson(20, 400),
    "price": rng.uniform(5, 15, 400).round(2),
})
df["revenue"] = df["units"] * df["price"]

print(df.groupby("region")["revenue"].agg(["count", "sum", "mean"]).round(1))
pivot = df.pivot_table(index="month", columns="region", values="revenue", aggfunc="sum").fillna(0)

ax = pivot.plot(figsize=(8, 4.5), marker="o")
ax.set_xlabel("Month"); ax.set_ylabel("Revenue"); ax.set_title("Monthly revenue by region (synthetic data)")
ax.grid(alpha=0.3)
plt.tight_layout(); plt.savefig(__file__.replace("eda.py", "sales_by_region.png"), dpi=130)
print("saved sales_by_region.png")
