import os, csv
from datetime import datetime

class Broker:
    def __init__(self, trade_log_path="logs/trades.csv", fee_rate=0.001):
        os.makedirs(os.path.dirname(trade_log_path), exist_ok=True)
        self.trade_log_path = trade_log_path
        self.fee_rate = fee_rate
        if not os.path.exists(trade_log_path):
            with open(trade_log_path, "w", newline="") as f:
                w = csv.writer(f)
                w.writerow(["timestamp","date","ticker","action","price","shares","fee","cash_after","position_after","realized_pnl"])

    def execute(self, date, ticker, action, price, cash, position, lot=1, avg_cost=None):
        """
        Returns updated (cash, position, avg_cost, realized_pnl_this_trade)
        avg_cost is the average entry price of current position.
        """
        fee = price * lot * self.fee_rate
        realized = 0.0

        if action == "buy":
            new_total_cost = (avg_cost * position if position>0 else 0.0) + price * lot + fee
            new_position = position + lot
            new_avg_cost = new_total_cost / new_position
            cash -= (price * lot + fee)
        elif action == "sell" and position >= lot:
            # Realized P&L = (sell price - avg_cost) * shares - fee
            realized = (price - (avg_cost or 0.0)) * lot - fee
            new_position = position - lot
            new_avg_cost = avg_cost if new_position>0 else 0.0
            cash += (price * lot - fee)
        else:
            # hold or invalid sell
            new_position = position
            new_avg_cost = avg_cost

        # write trade (only for buy/sell)
        if action in ("buy","sell"):
            ts = int(datetime.now().timestamp())
            with open(self.trade_log_path, "a", newline="") as f:
                w = csv.writer(f)
                w.writerow([ts, date.strftime("%Y-%m-%d"), ticker, action, round(price,4), lot,
                            round(fee,4), round(cash,2), new_position, round(realized,2)])
        return cash, new_position, new_avg_cost, realized
