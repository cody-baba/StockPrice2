from fastapi import FastAPI
import yfinance as yf

app = FastAPI()

@app.get("/")
def root():
    return {"status": "ok"}

@app.get("/quote/{symbol}")
def get_quote(symbol: str):
    t = yf.Ticker(symbol)
    info = t.info or {}
    return {"symbol": symbol, "current_price": info.get("currentPrice")}
