# 功能： 整合研究员的正反意见，生成最终的交易信号。
# 输入： Bullish 和 Bearish 的输出。
# 输出： 交易指令（Buy/Sell/Hold）+ 目标仓位。

class TraderAgent:
    def __init__(self, llm):
        self.llm = llm

    def make_decision(self, bull_opinion, bear_opinion):
        prompt = f"""
        Combine the following two opinions:
        Bullish: {bull_opinion}
        Bearish: {bear_opinion}
        Decide one unified trading action (BUY, SELL, HOLD)
        with a confidence score between 0 and 1.
        Output JSON: {{'action': str, 'confidence': float}}
        """
        trade_signal = self.llm.generate(prompt)
        return {"trade_signal": trade_signal}




