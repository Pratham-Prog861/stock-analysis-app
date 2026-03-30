"""
Stock analysis module - calculates indicators and generates recommendations
"""

from typing import TypedDict, Optional, cast
import pandas as pd
import numpy as np
import ta
import config


class CurrentIndicators(TypedDict):
    current_price: float
    sma_20: Optional[float]
    sma_50: Optional[float]
    rsi: Optional[float]
    macd: Optional[float]
    volume: int
    high: float
    low: float


class Recommendation(TypedDict):
    recommendation: str
    confidence: float
    score: float
    reasons: list[str]
    target_price: Optional[float]
    stop_loss: Optional[float]
    risk_level: str


class AnalysisResult(TypedDict, total=False):
    ticker: str
    current_indicators: CurrentIndicators
    recommendation: Recommendation
    trend: str
    data: pd.DataFrame
    error: str

class StockAnalyzer:
    """Analyzes stock data and generates buy/sell recommendations"""
    
    def __init__(self, data):
        """
        data: DataFrame with stock data (must have Open, High, Low, Close, Volume)
        """
        self.data = data.copy()
        self.add_indicators()
    
    def add_indicators(self):
        """Add technical indicators to the dataframe"""
        # Moving Averages
        self.data['SMA_20'] = ta.trend.sma_indicator(  # type: ignore[attr-defined]
            self.data['Close'], window=config.MA_SHORT
        )
        self.data['SMA_50'] = ta.trend.sma_indicator(  # type: ignore[attr-defined]
            self.data['Close'], window=config.MA_LONG
        )
        self.data['EMA_12'] = ta.trend.ema_indicator(  # type: ignore[attr-defined]
            self.data['Close'], window=12
        )
        self.data['EMA_26'] = ta.trend.ema_indicator(  # type: ignore[attr-defined]
            self.data['Close'], window=26
        )
        
        # RSI - Relative Strength Index
        self.data['RSI'] = ta.momentum.rsi(  # type: ignore[attr-defined]
            self.data['Close'], window=14
        )
        
        # MACD
        self.data['MACD'] = ta.trend.macd(self.data['Close'])  # type: ignore[attr-defined]
        self.data['MACD_signal'] = ta.trend.macd_signal(self.data['Close'])  # type: ignore[attr-defined]
        self.data['MACD_diff'] = ta.trend.macd_diff(self.data['Close'])  # type: ignore[attr-defined]
        
        # Bollinger Bands
        self.data['BB_upper'] = ta.volatility.bollinger_hband(  # type: ignore[attr-defined]
            self.data['Close']
        )
        self.data['BB_lower'] = ta.volatility.bollinger_lband(  # type: ignore[attr-defined]
            self.data['Close']
        )
        
        # Volume indicators
        self.data['Volume_SMA'] = ta.trend.sma_indicator(  # type: ignore[attr-defined]
            self.data['Volume'], window=20
        )
        
        # ATR - Average True Range (for volatility)
        self.data['ATR'] = ta.volatility.average_true_range(  # type: ignore[attr-defined]
            self.data['High'], self.data['Low'], self.data['Close']
        )
    
    def get_current_indicators(self) -> CurrentIndicators:
        """Get the latest values of all indicators"""
        latest = self.data.iloc[-1]
        return {
            "current_price": round(latest['Close'], 2),
            "sma_20": round(latest['SMA_20'], 2) if pd.notna(latest['SMA_20']) else None,
            "sma_50": round(latest['SMA_50'], 2) if pd.notna(latest['SMA_50']) else None,
            "rsi": round(latest['RSI'], 2) if pd.notna(latest['RSI']) else None,
            "macd": round(latest['MACD'], 4) if pd.notna(latest['MACD']) else None,
            "volume": int(latest['Volume']),
            "high": round(latest['High'], 2),
            "low": round(latest['Low'], 2),
        }
    
    def generate_recommendation(self) -> Recommendation:
        """
        Generate buy/hold/sell recommendation based on indicators
        Returns: dict with recommendation, confidence, and reasoning
        """
        latest = self.data.iloc[-1]
        score = 0
        reasons = []
        
        # 1. Moving Average Crossover
        if latest['SMA_20'] > latest['SMA_50']:
            score += 2
            reasons.append("20-day MA above 50-day MA (bullish)")
        elif latest['SMA_20'] < latest['SMA_50']:
            score -= 1
            reasons.append("20-day MA below 50-day MA (bearish)")
        
        # 2. RSI Conditions
        if latest['RSI'] < config.RSI_OVERSOLD:
            score += 3
            reasons.append(f"RSI oversold ({latest['RSI']:.1f}) - potential buy")
        elif latest['RSI'] > config.RSI_OVERBOUGHT:
            score -= 2
            reasons.append(f"RSI overbought ({latest['RSI']:.1f}) - potential sell")
        elif latest['RSI'] < 50:
            score += 1
            reasons.append(f"RSI below 50 ({latest['RSI']:.1f}) - upward momentum possible")
        
        # 3. MACD Signal
        if latest['MACD'] > latest['MACD_signal']:
            score += 1.5
            reasons.append("MACD above signal line (bullish)")
        elif latest['MACD'] < latest['MACD_signal']:
            score -= 1
            reasons.append("MACD below signal line (bearish)")
        
        # 4. Bollinger Bands
        if latest['Close'] <= latest['BB_lower']:
            score += 2
            reasons.append("Price near lower Bollinger Band - potentially oversold")
        elif latest['Close'] >= latest['BB_upper']:
            score -= 1
            reasons.append("Price near upper Bollinger Band - potentially overbought")
        
        # 5. Volume trend
        if latest['Volume'] > latest['Volume_SMA']:
            score += 1
            reasons.append("Above average volume supporting movement")
        
        # Determine recommendation
        if score >= 3:
            recommendation = "STRONG BUY"
            confidence = min(95, 70 + (score * 5))
        elif score >= 1:
            recommendation = "BUY"
            confidence = 60 + (score * 5)
        elif score >= -1:
            recommendation = "HOLD"
            confidence = 50
        elif score >= -3:
            recommendation = "SELL"
            confidence = 60 + (abs(score) * 5)
        else:
            recommendation = "STRONG SELL"
            confidence = min(95, 70 + (abs(score) * 5))
        
        # Calculate target sell price
        current_price = latest['Close']
        if recommendation in ["BUY", "STRONG BUY"]:
            # Target = current price + (ATR * 2) or fixed percentage
            target_price = current_price * (1 + config.TARGET_GAIN_PERCENT / 100)
            stop_loss = current_price * (1 - (config.TARGET_GAIN_PERCENT / 2 / 100))
        else:
            target_price = None
            stop_loss = None
        
        return {
            "recommendation": recommendation,
            "confidence": round(confidence, 1),
            "score": score,
            "reasons": reasons[:5],  # Top 5 reasons
            "target_price": round(target_price, 2) if target_price else None,
            "stop_loss": round(stop_loss, 2) if stop_loss else None,
            "risk_level": self.calculate_risk(latest)
        }
    
    def calculate_risk(self, latest) -> str:
        """Calculate risk level based on volatility"""
        atr_percent = (latest['ATR'] / latest['Close']) * 100
        if atr_percent < 2:
            return "Low"
        elif atr_percent < 4:
            return "Medium"
        else:
            return "High"
    
    def get_trend_summary(self) -> str:
        """Summarize current trend"""
        latest = self.data.iloc[-1]
        trend = "Sideways"
        
        if latest['SMA_20'] > latest['SMA_50']:
            if latest['Close'] > latest['SMA_20']:
                trend = "Strong Uptrend"
            else:
                trend = "Uptrend (consolidating)"
        elif latest['SMA_20'] < latest['SMA_50']:
            if latest['Close'] < latest['SMA_20']:
                trend = "Strong Downtrend"
            else:
                trend = "Downtrend (consolidating)"
        
        return trend

def analyze_stock(ticker: str, period: str = "1mo") -> AnalysisResult:
    """Main function to analyze a stock"""
    from src.data_fetcher import fetch_stock_data
    
    # Fetch data
    data = fetch_stock_data(ticker, period)
    
    if data.empty:
        return cast(AnalysisResult, {"error": f"No data found for {ticker}"})
    
    # Analyze
    analyzer = StockAnalyzer(data)
    
    return cast(AnalysisResult, {
        "ticker": ticker.upper(),
        "current_indicators": analyzer.get_current_indicators(),
        "recommendation": analyzer.generate_recommendation(),
        "trend": analyzer.get_trend_summary(),
        "data": analyzer.data  # For charts (includes indicators)
    })