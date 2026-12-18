from fastapi import FastAPI
from datetime import datetime

app = FastAPI(
    title="AI Market Research & Trading Analytics",
    description="API for Indian stock market research and analytics",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to AI Trading Analytics Platform",
        "status": "Running",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.get("/market")
def market():
    return {
        "market": "Indian Stock Market",
        "indices": ["NIFTY 50", "BANK NIFTY", "SENSEX"],
        "message": "Market API is ready"
    }

@app.get("/stock/{symbol}")
def get_stock(symbol: str):
    return {
        "symbol": symbol.upper(),
        "message": "Stock API endpoint is working",
        "price": None
    }