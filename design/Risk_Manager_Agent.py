# 功能： 审核 Trader 的建议，根据波动率或仓位限制调整风险。
# 输入： Trader 的交易信号、当前仓位、波动率数据。
# 输出： 调整后的执行建议。

class RiskManagerAgent:
    def __init__(self, risk_tolerance=0.05):
        self.risk_tolerance = risk_tolerance

    def evaluate(self, trade_signal, volatility, current_position):
        Prompt = f"""
        Evaluate trading signal under current volatility and position.
        If volatility exceeds tolerance, reduce confidence or hold position.
        """
        adjusted_signal = trade_signal.copy()

        if volatility > self.risk_tolerance:
            adjusted_signal["action"] = "HOLD"
            adjusted_signal["confidence"] *= 0.5

        return {"approved_plan": adjusted_signal}

