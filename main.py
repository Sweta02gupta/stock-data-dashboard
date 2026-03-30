from fastapi import FastAPI
import yfinance as yf
import pandas as pd

app = FastAPI()

# Sample companies
companies = ["TCS.NS", "INFY.NS", "RELIANCE.NS"]

@app.get("/")
def home():
    return {"message": "Stock Data API Running"}

@app.get("/companies")
def get_companies():
    return {"companies": companies}

@app.get("/data/{symbol}")
def get_stock_data(symbol: str):
    stock = yf.Ticker(symbol)
    df = stock.history(period="30d")
    df.reset_index(inplace=True)
    return df.to_dict(orient="records")

@app.get("/summary/{symbol}")
def get_summary(symbol: str):
    stock = yf.Ticker(symbol)
    df = stock.history(period="1y")

    high = df["High"].max()
    low = df["Low"].min()
    avg = df["Close"].mean()

    return {
        "52_week_high": high,
        "52_week_low": low,
        "average_close": avg
    }