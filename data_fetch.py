import yfinance as yf

def get_stock_data(symbol):
    stock = yf.Ticker(symbol)
    df = stock.history(period="30d")
    df.reset_index(inplace=True)
    return df