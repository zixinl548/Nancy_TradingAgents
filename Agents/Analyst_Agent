# 功能： 从原始市场数据中提取多维分析结果（基本面、情绪面、技术面）。
# 输入： 股票代码、历史数据、新闻文本、财报摘要等。
# 输出： 各方向分析摘要（JSON 格式）。

class AnalystAgent:
    def __init__(self, llm):
        self.llm = llm

    def analyze(self, market_data, news, fundamentals):
        prompt = f"""
        You are a financial analyst. Based on the data below,
        provide concise analysis from three perspectives:
        - Fundamental
        - Sentiment
        - Technical
        Data: {market_data}, News: {news}, Fundamentals: {fundamentals}
        Output JSON with three keys: fundamental, sentiment, technical.
        """
        analysis = self.llm.generate(prompt)
        return {"analyst_report": analysis}
