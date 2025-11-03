import pandas as pd
import yfinance as yf
from simulator import run_simulation
from evaluator import evaluate

from baselines import buy_and_hold, sma_crossover

TICKERS = ["AAPL", "NVDA", "MSFT", "META", "GOOGL"]
START = "2024-01-01"
END   = "2024-03-29"

def load_close_series(ticker, start, end):
    df = yf.download(ticker, start=start, end=end, progress=False)
    s = df["Close"].dropna()
    s.index = pd.to_datetime(s.index)
    return s

if __name__ == "__main__":
    all_metrics = []
    for t in TICKERS:
        s = load_close_series(t, START, END)
        df = run_simulation(s, ticker=t, fee_rate=0.001)
        m = evaluate(df)
        m["Ticker"] = t
        print(t, m)
        df.to_csv(f"results/{t}_daily_portfolio.csv", index=False)
        all_metrics.append(m)

    
    pd.DataFrame(all_metrics).to_csv("results/summary_all.csv", index=False)
    print("Saved per-ticker daily logs in results/, trade & message logs in logs/, and a combined metrics table at results/summary_all.csv")

    
    aapl = load_close_series("AAPL", START, END)
    bnh_df = buy_and_hold(aapl)
    sma_df = sma_crossover(aapl)

    bnh_metrics = evaluate(bnh_df.rename(columns={"portfolio_value": "portfolio_value"}))
    sma_metrics = evaluate(sma_df.rename(columns={"portfolio_value": "portfolio_value"}))

    print("\nBaseline Results for AAPL:")
    print("Buy & Hold :", bnh_metrics)
    print("SMA(5,20) :", sma_metrics)

    pd.DataFrame([bnh_metrics, sma_metrics]).to_csv("results/baselines_AAPL.csv", index=False)
    print("Saved baseline metrics to results/baselines_AAPL.csv")
