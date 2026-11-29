from communication import send_message

class BullishResearcher:
    def debate(self, analyst_msgs):
        if any("buy" in (m["content"] or "").lower() for m in analyst_msgs):
            opinion = "I support buying."
        else:
            opinion = "Neutral from bull side."
        return send_message("BullishResearcher", "Trader", "opinion", opinion)

class BearishResearcher:
    def debate(self, analyst_msgs):
        if any("sell" in (m["content"] or "").lower() for m in analyst_msgs):
            opinion = "I suggest caution / sell."
        else:
            opinion = "No strong bearish signal."
        return send_message("BearishResearcher", "Trader", "opinion", opinion)
