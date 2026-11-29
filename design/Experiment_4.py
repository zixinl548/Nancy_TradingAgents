# 在现有系统中，每个Agent的行为都是固定的。但实际市场是非静态、非线性的，计划赶不上变化。
# 我想是否可以加入一个新的agent叫做LearningAgent来监控整个agent链条的表现，并定期基于过去表现对参数做出自我优化。

class LearningAgent:
    def __init__(self):
        self.memory = []

    def record(self, market_data, decision, result):
        self.memory.append({
            "market": market_data,
            "decision": decision,
            "result": result
        })

    def retrain(self):
        success_rate = sum(1 for m in self.memory if m["result"] == "success") / len(self.memory)   # 有多少次交易是成功的
        if success_rate < 0.5:    #成功率不到50%，效果不好，可能需要优化
            print("LearningAgent: Adjusting confidence threshold...")


# 我的思考：
# 在Experiment_3里面，我增加ComplianceAgent是因为它可以强行阻止不合规交易，但不改变策略。
# 而在这里，我提到可以增加LearningAgent是因为它能随着成功率下降，自动调整交易逻辑（如提高信心阈值、避免频繁BUY）。
# 前者保证不犯错，后者追求更聪明。所以在未来，是否可以两者并行？
# 如果两者并行，那么就是AnalystAgent -> ResearcherAgent → TraderAgent → RiskManagerAgent → FundManagerAgent -> ComplianceAgent -> Execution -> LearningAgent （根据成功率更新前面的参数）
# 但是这样的系统虽然完整，但是否过于复杂？如何在效率与复杂性之间权衡呢？