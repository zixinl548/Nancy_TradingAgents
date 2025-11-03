import pandas as pd
import matplotlib
matplotlib.use("Agg")  
import matplotlib.pyplot as plt
from pathlib import Path

csv_path = Path("results/AAPL_daily_portfolio.csv")
df = pd.read_csv(csv_path)

plt.figure(figsize=(8,5))
plt.plot(df["portfolio_value"], color="navy")
plt.title("Portfolio Value – AAPL (Jan–Mar 2024)")
plt.xlabel("Day")
plt.ylabel("Portfolio Value ($)")
plt.tight_layout()

out_path = Path("results/portfolio_value_AAPL.png")
plt.savefig(out_path, dpi=300)
print(f"✅ Saved chart to: {out_path.resolve()}")
