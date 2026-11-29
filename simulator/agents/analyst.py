import numpy as np
from communication import send_message

class TechnicalAnalyst:
    def __init__(self, name="TechnicalAnalyst"):
        self.name = name

    def analyze(self, prices):
        if len(prices) < 20:
            return send_message(self.name, "Researcher", "analysis", "not enough data")
        short = np.mean(prices[-5:])
        long = np.mean(prices[-20:])
        signal = "buy" if short > long else "sell"
        return send_message(self.name, "Researcher", "analysis", f"SMA says {signal}")
