import pandas as pd
import numpy as np


def buy_and_hold(close_series):
    """
    Buy-and-Hold baseline:
    Start with $10 000, buy once at the first price, hold until the end.
    Works whether close_series is a Series or a 1-column DataFrame.
    """
    
    if isinstance(close_series, pd.DataFrame):
        close_series = close_series.squeeze(axis=1)

    close_series = close_series.dropna()

   
    start_price = float(close_series.iloc[0])
    values = close_series / start_price * 10000.0

   
    df = pd.DataFrame({
        "date": close_series.index.strftime("%Y-%m-%d"),
        "portfolio_value": values.to_numpy().ravel()
    })

    df.to_csv("results/baseline_AAPL.csv", index=False)
    return df


def sma_crossover(close_series, short_window=5, long_window=20):
    """
    SMA-Crossover baseline:
    Buy when short SMA > long SMA, sell when it drops below.
    Full-in/full-out position, starting capital $10 000.
    """
    if isinstance(close_series, pd.DataFrame):
        close_series = close_series.squeeze(axis=1)

    data = pd.DataFrame({"close": close_series})
    data["SMA_short"] = data["close"].rolling(short_window).mean()
    data["SMA_long"] = data["close"].rolling(long_window).mean()
    data["signal"] = (data["SMA_short"] > data["SMA_long"]).astype(int)
    data["position"] = data["signal"].shift(1).fillna(0)

    cash, shares = 10000.0, 0.0
    portfolio_values = []

    for price, pos in zip(data["close"], data["position"]):
        if np.isnan(price):
            portfolio_values.append(cash)
            continue
        if pos == 1 and shares == 0:
            shares, cash = cash / price, 0.0
        elif pos == 0 and shares > 0:
            cash, shares = shares * price, 0.0
        portfolio_values.append(cash + shares * price)

    data["portfolio_value"] = portfolio_values
    data["date"] = data.index.strftime("%Y-%m-%d")

    data[["date", "portfolio_value"]].to_csv("results/baseline_SMA.csv", index=False)
    return data[["date", "portfolio_value"]]

