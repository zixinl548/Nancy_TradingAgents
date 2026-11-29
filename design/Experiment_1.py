# 实验1：删除RiskManagerAgent
# AnalystAgent → ResearcherAgent → TraderAgent → FundManagerAgent
# Trader直接将决策交由FundManager执行，省略了风险调整环节。
# TraderAgent会给出一个交易建议（比如 BUY），并附上一个confidence（比如 0.85）。
# RiskManagerAgent在volatility太高（市场太动荡）时，会让交易别太激进，比如把BUY改成HOLD，把confidence砍一半。
# volatility和confidence成反比。
# 下面是有无RiskManager的系统在不同volatility下，给出的交易建议有何差别。

volatility_levels = [0.02, 0.04, 0.06, 0.10] #假设这是四种不同市场的波动率
risk_tolerance = 0.05 #假设风控最多允许波动率为0.05，超过就采取保守策略
initial_signal = {"action": "BUY", "confidence": 0.85} #假设这是TraderAgent的输出

results = [] #保存结果

for vol in volatility_levels:   #看每一种市场的波动率，一一测试一下
    # 无RiskManager的输出
    no_risk_action = initial_signal["action"]
    no_risk_conf = initial_signal["confidence"]
    
    # 有RiskManager的输出
    if vol > risk_tolerance:   #如果太波动>0.05，就HOLD
        with_risk_action = "HOLD"
        with_risk_conf = initial_signal["confidence"] * 0.5    #confidence值砍一半
    else:        #如果波动不大，就照旧BUY和0.5输出
        with_risk_action = initial_signal["action"]
        with_risk_conf = initial_signal["confidence"]
    
    #把这两个数据存下来
    results.append({
        "Volatility": vol,
        "No RiskManager Action": no_risk_action,
        "No RiskManager Confidence": no_risk_conf,
        "With RiskManager Action": with_risk_action,
        "With RiskManager Confidence": with_risk_conf
    })

import pandas as pd
df = pd.DataFrame(results)      #变成表格形式
print(df)    # print(df.to_string(index=False)) 完整表格


# 我的思考：
# 1. 这项RiskManagerAgent的实验比较有局限，因为它依赖于波动率这一单一指标进行风险评估。
# 但是在实际市场中，可能还会有其他没有反映在波动率里的事件？
# 是否加入其他因素，让评估更为多元？

# 2. 虽然加入RiskManagerAgent可以防风险，但是否会少赚？比如疫情期间。
# 我是否可以加入一个新的agent？来实现风险与收益之间的自适应平衡。 
# 比如实时评估风险调整是否造成收益损失，一旦损失超标，它可以反向修正RiskManagerAgent的过度抑制行为。



