import pandas as pd
from agents.analyst import TechnicalAnalyst
from agents.researcher import BullishResearcher, BearishResearcher
from agents.trader import Trader
from agents.risk_manager import RiskManager
from agents.fund_manager import FundManager
from broker import Broker
from logger import MessageLogger

def run_simulation(prices_series, ticker="AAPL", fee_rate=0.001):
    # prices_series must be a pandas Series with DateTimeIndex
    ta = TechnicalAnalyst()
    bull = BullishResearcher()
    bear = BearishResearcher()
    trader = Trader()
    risk = RiskManager()
    fm = FundManager()
    broker = Broker(trade_log_path=f"logs/{ticker}_trades.csv", fee_rate=fee_rate)
    mlog = MessageLogger(path=f"logs/{ticker}_messages.jsonl")

    cash, position, avg_cost = 10_000.0, 0, 0.0
    log_rows = []
    realized_sum = 0.0

    closes = prices_series.values
    dates = prices_series.index

    for i in range(1, len(closes)):
        if i < 20:
            # not enough data for SMA; still record portfolio
            price = float(closes[i])
            value = cash + position * price
            log_rows.append({"date": dates[i].date(), "price": price, "cash": cash,
                             "position": position, "avg_cost": avg_cost,
                             "portfolio_value": value, "final_action": "hold"})
            continue

        window_prices = closes[:i+1]
        price = float(window_prices[-1])
        date = dates[i]

        # 1) analysts
        msg_a = [ta.analyze(window_prices)]
        for m in msg_a: mlog.log(m)

        # 2) researchers
        msgs_r = [bull.debate(msg_a), bear.debate(msg_a)]
        for m in msgs_r: mlog.log(m)

        # 3) trader
        msg_t = trader.decide(msgs_r)
        mlog.log(msg_t)

        # 4) risk
        msg_r = risk.review(msg_t, position, max_position=2)
        mlog.log(msg_r)

        # 5) fund manager (final approve)
        msg_fm = fm.approve(msg_r, position, max_position=2)
        mlog.log(msg_fm)

        # 6) execution via broker
        final_action = msg_fm["action"] or "hold"
        if final_action == "buy" and position < 2:
            cash, position, avg_cost, realized = broker.execute(date, ticker, "buy", price, cash, position, lot=1, avg_cost=avg_cost)
        elif final_action == "sell" and position > 0:
            cash, position, avg_cost, realized = broker.execute(date, ticker, "sell", price, cash, position, lot=1, avg_cost=avg_cost)
            realized_sum += realized
        # else hold

        value = cash + position * price
        log_rows.append({
            "date": date.date(), "price": price, "cash": cash, "position": position,
            "avg_cost": round(avg_cost,4), "portfolio_value": value,
            "final_action": final_action, "realized_pnl_cum": round(realized_sum,2)
        })

    return pd.DataFrame(log_rows)
