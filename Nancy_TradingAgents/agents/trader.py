from communication import send_message

class Trader:
    def decide(self, research_msgs):
        text = " ".join(m["content"].lower() for m in research_msgs if m["content"])
        buy_signals = text.count("buy")
        sell_signals = text.count("sell")
        if buy_signals > sell_signals:
            decision = "buy"
        elif sell_signals > buy_signals:
            decision = "sell"
        else:
            decision = "hold"
        return send_message("Trader", "RiskManager", "decision", decision)
