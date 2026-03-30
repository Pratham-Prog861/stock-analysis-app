"""
Data fetching module - gets stock data from various free sources
"""

import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import streamlit as st
import config

class StockDataFetcher:
    """Fetch stock data from free APIs"""
    
    def __init__(self, source=config.DATA_SOURCE):
        self.source = source
    
    def get_realtime_price(self, ticker):
        """Get current real-time price"""
        if self.source == "yfinance":
            stock = yf.Ticker(ticker)
            # Get 1-day data with 1-minute intervals
            data = stock.history(period="1d", interval="1m")
            if not data.empty:
                return data['Close'].iloc[-1]
        return None
    
    def get_historical_data(self, ticker, period="1mo", interval="1d"):
        """
        Get historical stock data
        period: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max
        interval: 1m, 2m, 5m, 15m, 30m, 60m, 90m, 1h, 1d, 5d, 1wk, 1mo, 3mo
        """
        if self.source == "yfinance":
            ticker_obj = yf.Ticker(ticker)
            data = ticker_obj.history(period=period, interval=interval)
            
            # Reset index to make Date a column
            if not data.empty:
                data.reset_index(inplace=True)
                # Remove timezone info for consistency
                if 'Date' in data.columns:
                    data['Date'] = pd.to_datetime(data['Date']).dt.tz_localize(None)
            
            return data
        return pd.DataFrame()
    
    def get_company_info(self, ticker):
        """Get company information"""
        if self.source == "yfinance":
            ticker_obj = yf.Ticker(ticker)
            info = ticker_obj.info
            return {
                "name": info.get("longName", ticker),
                "sector": info.get("sector", "N/A"),
                "industry": info.get("industry", "N/A"),
                "market_cap": info.get("marketCap", 0),
                "pe_ratio": info.get("forwardPE", info.get("trailingPE", 0)),
                "dividend_yield": info.get("dividendYield", 0),
                "52_week_high": info.get("fiftyTwoWeekHigh", 0),
                "52_week_low": info.get("fiftyTwoWeekLow", 0),
            }
        return {}
    
    def get_multiple_stocks(self, tickers, period="1d"):
        """Get data for multiple stocks at once"""
        if self.source == "yfinance":
            data = yf.download(tickers, period=period, group_by='ticker')
            return data
        return pd.DataFrame()

# Helper function for quick access
@st.cache_data(ttl=300)  # Cache for 5 minutes
def fetch_stock_data(ticker, period="1mo"):
    """Cached version for Streamlit"""
    fetcher = StockDataFetcher()
    return fetcher.get_historical_data(ticker, period)