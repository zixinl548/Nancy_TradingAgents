from communication import send_message

class FundManager:
    """
    Final approval agent. Receives RiskManager’s recommendation,
    applies final constraints, and sends executable action to Broker.
    """
    def approve(self, risk_msg, current_position, max_position=2):
        # Extract proposed action
        proposed = (risk_msg.get("action") or risk_msg.get("content") or "").lower()

        # Simple approval rules
        if "buy" in proposed and current_position < max_position:
            decision = "buy 1 share"
            act = "buy"
        elif "sell" in proposed and current_position > 0:
            decision = "sell 1 share"
            act = "sell"
        else:
            decision = "hold"
            act = "hold"

        # Send structured message back into communication chain
        return send_message(
            sender="FundManager",
            receiver="Broker",
            intent="approval",
            content=decision,
            action=act,
            confidence=0.9,
            trace_id=risk_msg.get("trace_id")
        )
