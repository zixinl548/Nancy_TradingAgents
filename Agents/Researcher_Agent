# 功能： 收到分析师报告后，正方和反方研究员辩论，并形成结论。
# 输入： Analyst 输出的分析报告。
# 输出： 结论文本（支持/反对/中立 + 理由）。

class ResearcherAgent:
    def __init__(self, llm, stance):  # stance = "bullish" or "bearish"
        self.llm = llm
        self.stance = stance

    def debate(self, analyst_report):
        prompt = f"""
        You are a {self.stance} researcher.
        Based on the analyst report: {analyst_report},
        give your investment argument (BUY, HOLD, or SELL) and explain why.
        """
        argument = self.llm.generate(prompt)
        return {"stance": self.stance, "argument": argument}


def combine_research(llm, bullish, bearish):
    prompt = f"""
    Bullish says: {bullish['argument']}
    Bearish says: {bearish['argument']}
    Summarize both sides and give a balanced conclusion.
    """
    decision = llm.generate(prompt)
    return {"research_summary": decision}


