import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


agent = pd.read_csv("results/AAPL_daily_portfolio.csv")
bnh   = pd.read_csv("results/baseline_AAPL.csv")
sma   = pd.read_csv("results/baseline_SMA.csv")


plt.figure(figsize=(8,5))
plt.plot(agent["portfolio_value"], label="Trading Agent", linewidth=2)
plt.plot(bnh["portfolio_value"], label="Buy & Hold", linestyle="--")
plt.plot(sma["portfolio_value"], label="SMA(5,20)", linestyle=":")
plt.title("AAPL – Agent vs. Baselines (Jan–Mar 2024)")
plt.xlabel("Days")
plt.ylabel("Portfolio Value ($)")
plt.legend()
plt.tight_layout()

out_path = Path("results/compare_AAPL.png")
plt.savefig(out_path, dpi=300)
print(f"✅ Saved comparison chart to: {out_path.resolve()}")
