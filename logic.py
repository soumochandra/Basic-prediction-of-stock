
def get_decision(current_price, ma15, buy_price):

    if buy_price > 0:
        loss = ((buy_price - current_price) / buy_price) * 100

        if loss > 5 and current_price < ma15:
            return "EXIT", "High loss + downtrend", loss

        elif loss > 5:
            return "RISKY ⚠️", "Loss increasing", loss

        elif current_price > ma15:
            return "HOLD ✅", "Uptrend", loss

        else:
            return "WAIT", "Unclear trend", loss

    else:
        if current_price > ma15:
            return "BUY 📈", "Price above average", 0
        else:
            return "SELL 📉", "Price below average", 0