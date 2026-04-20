import yfinance as yf

def load_data(stock):
    data = yf.download(stock, period="6mo")
    return data

def process_data(data):
    close_series = data['Close'].dropna()
    current_price = float(close_series.iloc[-1])
    ma15 = float(close_series.rolling(15).mean().iloc[-1])
    return close_series, current_price, ma15