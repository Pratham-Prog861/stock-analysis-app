import os

# App Configuration
APP_NAME = "Stock Analysis Dashboard"
APP_VERSION = "1.0.0"

# Data Source Configuration
# Options: "yfinance", "finnhub", "alpaca"
DATA_SOURCE = "yfinance"

# Finnhub (if you switch later)
FINNHUB_API_KEY = os.environ.get("FINNHUB_API_KEY", "")

# Alpaca (if you switch later)
ALPACA_API_KEY = os.environ.get("ALPACA_API_KEY", "")
ALPACA_SECRET_KEY = os.environ.get("ALPACA_SECRET_KEY", "")

# Analysis Configuration
RSI_OVERSOLD = 30
RSI_OVERBOUGHT = 70
TARGET_GAIN_PERCENT = 10  # 10% target gain
MA_SHORT = 20
MA_LONG = 50

# Supported markets (for global coverage)
SUPPORTED_MARKETS = ["US", "IN", "HK", "JP", "GB", "CN"]