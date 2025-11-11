# 实验2: 合并ResearcherAgent和TraderAgent
# 原因：Trader如果只是重新总结Researcher的内容，那么信息重复。
# 两个agent依赖同一个LLM，是否可以只在一次prompt中完成？
# 如果不需要中间过渡输出（如"BUY with reason"），系统是否可以更精简？
# 我尝试将ResearcherAgent与TraderAgent合并，叫它DecisionAgent：在辩论中同时得出交易决策。
# AnalystAgent → DecisionAgent → FundManagerAgent

class DecisionAgent:
    def __init__(self, llm):
        self.llm = llm

    def decide(self, analyst_report):
        prompt = f"""
        You are a decision-making expert. Based on the analyst report below, perform:
        1. A bullish argument.
        2. A bearish argument.
        3. Your final trading decision: BUY, SELL or HOLD.
        4. Assign a confidence score between 0 and 1.

        Analyst Report: {analyst_report}
        Output JSON:
        {{
            "bull_case": "...",     #仍保留两个观点
            "bear_case": "...",
            "final_decision": "...",
            "confidence": 0.XX
        }}
        """
        result = self.llm.generate(prompt)
        return {"decision_output": result}


#测试：
import random    #加入随机性，这样不同实验就有不同结果

class DummyLLM:
    def generate(self, prompt):
        actions = ["BUY", "SELL", "HOLD"]
        action = random.choice(actions)
        confidence = round(random.uniform(0.6, 0.95), 2)

        return {
            "bull_case": "Positive earnings and social trends.",
            "bear_case": "Geopolitical risks and inflation.",
            "final_decision": action,
            "confidence": confidence
        }

if __name__ == "__main__":
    llm = DummyLLM()
    agent = DecisionAgent(llm)

    sample_report = "The company reported 10% revenue growth, stable margins, and increasing social me