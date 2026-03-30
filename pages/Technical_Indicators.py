"""
Technical Indicators Page - Detailed view of all indicators
"""

import streamlit as st
import pandas as pd
from src.analyzer import analyze_stock
from src.visualizations import create_macd_chart, create_dashboard

def show_technical_indicators():
    st.title("📈 Technical Indicators Deep Dive")
    st.markdown("Comprehensive view of all technical indicators")
    
    market_suffixes = {
        "US (NYSE/NASDAQ)": "",
        "India (NSE)": ".NS",
        "India (BSE)": ".BO",
        "Japan (TSE)": ".T",
        "Hong Kong (HKEX)": ".HK",
        "UK (LSE)": ".L",
    }
    
    col1, col2 = st.columns([2, 1])
    with col1:
        ticker = st.text_input("Stock Ticker", value="AAPL").upper()
    with col2:
        market = st.selectbox("Market", options=list(market_suffixes.keys()), index=0)
    
    period = st.selectbox("Period", ["1mo", "3mo", "6mo", "1y"], index=1)
    
    full_ticker = ticker + market_suffixes[market]
    
    if ticker:
        with st.spinner("Loading..."):
            result = analyze_stock(full_ticker, period)
        
        if "error" in result:
            st.error(result["error"])
            return
        
        # Tab layout
        tab1, tab2, tab3, tab4 = st.tabs([
            "📊 Dashboard", "📉 MACD", "📈 Indicators Data", "📋 Raw Data"
        ])
        
        with tab1:
            dashboard = create_dashboard(result['data'], full_ticker)
            st.plotly_chart(dashboard, use_container_width=True)
        
        with tab2:
            macd_chart = create_macd_chart(result['data'])
            st.plotly_chart(macd_chart, use_container_width=True)
        
        with tab3:
            # Show indicator values
            indicators = result['current_indicators']
            st.subheader("Current Indicator Values")
            
            # Create metrics display
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Current Price", f"${indicators['current_price']}")
                st.metric("RSI", f"{indicators['rsi']}")
            with col2:
                st.metric("20-day SMA", f"${indicators['sma_20']}")
                st.metric("50-day SMA", f"${indicators['sma_50']}")
            with col3:
                st.metric("MACD", f"{indicators['macd']}")
                st.metric("Volume", f"{indicators['volume']:,}")
            with col4:
                st.metric("Day High", f"${indicators['high']}")
                st.metric("Day Low", f"${indicators['low']}")
            
            # Show full indicator history
            st.subheader("Indicator History")
            indicator_cols = ['Date', 'Close', 'SMA_20', 'SMA_50', 'RSI', 'MACD', 'Volume']
            available_cols = [col for col in indicator_cols if col in result['data'].columns]
            st.dataframe(result['data'][available_cols].tail(30), use_container_width=True)
        
        with tab4:
            st.subheader("Raw Stock Data")
            st.dataframe(result['data'].tail(50), use_container_width=True)

show_technical_indicators()