# 功能：接收 Risk Manager 的批准结果，决定是否执行交易。
# 输入：风险审核后的交易计划
# 输出：执行决策（执行/拒绝）及理由

class FundManagerAgent:
    def __init__(self, llm):
        self.llm = llm

    def decide_execution(self, approved_plan):
        prompt = f"""
        You are a Fund Manager receiving the following approved trading plan:
        {approved_plan}
        Decide whether to EXECUTE or REJECT this trade.
        Consider liquidity, conviction, and portfolio constraints.
        Output JSON:
        {{
          "decision": "executed" or "rejected",
          "reason": "short reasoning text"
        }}
        """
        decision = self.llm.generate(prompt)
        return {"execution_decision": decision}
