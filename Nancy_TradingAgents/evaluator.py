import numpy as np

def evaluate(df):
    returns = df["portfolio_value"].pct_change().dropna()
    if returns.std() == 0:
        sharpe = 0.0
    else:
        sharpe = float(np.sqrt(252) * returns.mean() / returns.std())
    max_dd = float((1 - df["portfolio_value"] / df["portfolio_value"].cummax()).max())
    total_ret = float(df["portfolio_value"].iloc[-1] / df["portfolio_value"].iloc[0] - 1)
    return {
        "Final Value": round(df["portfolio_value"].iloc[-1], 2),
        "Total Return %": round(total_ret * 100, 2),
        "Sharpe": round(sharpe, 2),
        "Max Drawdown %": round(max_dd * 100, 2),
    }
