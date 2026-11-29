from communication import send_message

class RiskManager:
    def review(self, trade_msg, current_position, max_position=2):
        action = trade_msg["content"]
        if action == "buy" and current_position < max_position:
            final_action = "buy 1 share"
        elif action == "sell" and current_position > 0:
            final_action = "sell 1 share"
        else:
            final_action = "hold"
        return send_message("RiskManager", "Simulator", "final_action", final_action)
