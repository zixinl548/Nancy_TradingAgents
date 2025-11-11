# 实验3: 增加ComplianceAgent，在FundManager之后检查是否符合法规或ESG等准则，把关一下。
# 输入：FundManager的执行决策（executed or rejected）
# 输出：compliant or non-compliant 加解释

class ComplianceAgent:
    def __init__(self, llm):
        self.llm = llm

    def screen(self, execution_plan):
        prompt = f"""
        You are a compliance officer. Review the following plan:
        {execution_plan}
        Check for any ESG or legal violation.
        Output: "compliant" or "non-compliant" + explanation
        """
        result = self.llm.generate(prompt)
        return {"compliance_check": result}


decision = fund_manager.decide_execution(trade_signal)   #执行FundManager的交易策略
compliance = compliance_agent.screen(decision)      #让ComplianceAgent审查

#根据审查结果做进一步判断
if compliance["compliance_check"]["status"] == "non-compliant":
    print("Trade blocked due to compliance issue:", compliance["compliance_check"]["explanation"])
else:
    print("Trade passes compliance check and is executed.")


# 我的思考：
# 我觉得输出compliant或non-compliant比直接修改交易策略更有弹性。
# 比如我们可以选择自动阻止不合规交易或交由人工审批或调降confidence值。
# 这比完全依赖FundManager决策可能更稳健？



