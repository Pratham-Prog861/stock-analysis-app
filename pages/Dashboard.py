"""
Main Dashboard Page - Shows buy/sell recommendation
"""

import streamlit as st
import pandas as pd
from src.analyzer import analyze_stock
from src.visualizations import create_candlestick_chart, create_volume_chart, create_rsi_chart

def show_dashboard():
    st.title("📊 Stock Analysis Dashboard")
    st.markdown("Get real-time buy/sell recommendations for global stocks")
    
    # Market suffixes mapping
    market_suffixes = {
        "US (NYSE/NASDAQ)": "",
        "India (NSE)": ".NS",
        "India (BSE)": ".BO",
        "Japan (TSE)": ".T",
        "Hong Kong (HKEX)": ".HK",
        "UK (LSE)": ".L",
        "Canada (TSX)": ".TO",
        "Germany (Xetra)": ".DE",
    }
    
    # Input section
    col1, col2, col3, col4 = st.columns([2, 1, 1, 1])
    
    with col1:
        ticker = st.text_input(
            "Enter Stock Ticker",
            value="AAPL",
            help="Examples: AAPL, MSFT, RELIANCE (with market selected below), 9984.T"
        ).upper()
    
    with col2:
        market = st.selectbox(
            "Market",
            options=list(market_suffixes.keys()),
            index=0,
            help="Select the market for proper ticker format"
        )
    
    with col3:
        period = st.selectbox(
            "Period",
            ["1mo", "3mo", "6mo", "1y", "2y"],
            index=0
        )
    
    with col4:
        if st.button("🔍 Analyze", type="primary", use_container_width=True):
            st.session_state['analyze'] = True
    
    # Append market suffix
    full_ticker = ticker + market_suffixes[market]
    
    # Analyze button logic
    if st.session_state.get('analyze', False) or ticker:
        with st.spinner(f"Fetching data for {full_ticker}..."):
            result = analyze_stock(full_ticker, period)
        
        if "error" in result:
            st.error(result["error"])
            return
        
        # Display recommendation card
        rec = result['recommendation']
        indicators = result['current_indicators']
        
        # Color-coded recommendation
        rec_color = {
            "STRONG BUY": "green",
            "BUY": "lightgreen",
            "HOLD": "orange",
            "SELL": "#ff6b6b",
            "STRONG SELL": "red"
        }.get(rec['recommendation'], "gray")
        
        # Main recommendation card
        st.markdown(f"""
        <div style="background-color: {rec_color}20; padding: 20px; border-radius: 10px; border-left: 5px solid {rec_color}; margin: 20px 0">
            <h2 style="margin:0; color: {rec_color}">{rec['recommendation']}</h2>
            <p style="margin:5px 0">Confidence: {rec['confidence']}% | Risk Level: {rec['risk_level']}</p>
            <p style="margin:5px 0">Current Price: <strong>${indicators['current_price']}</strong></p>
        </div>
        """, unsafe_allow_html=True)
        
        # Two-column layout for key info
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📈 Technical Indicators")
            indicator_df = pd.DataFrame({
                "Indicator": ["20-day SMA", "50-day SMA", "RSI", "MACD"],
                "Value": [indicators['sma_20'], indicators['sma_50'], 
                         indicators['rsi'], indicators['macd']]
            })
            st.dataframe(indicator_df, use_container_width=True, hide_index=True)
        
        with col2:
            st.subheader("🎯 Recommendation Details")
            st.write(f"**Score:** {rec['score']} / 10")
            st.write(f"**Trend:** {result['trend']}")
            
            if rec['target_price']:
                st.success(f"**Target Price:** ${rec['target_price']}")
                st.info(f"**Stop Loss:** ${rec['stop_loss']}")
            
            if rec['reasons']:
                st.write("**Key Reasons:**")
                for reason in rec['reasons']:
                    st.write(f"• {reason}")
        
        # Charts
        st.subheader("📉 Price Analysis")
        candlestick = create_candlestick_chart(result['data'], full_ticker)
        st.plotly_chart(candlestick, use_container_width=True)
        
        col1, col2 = st.columns(2)
        with col1:
            volume_chart = create_volume_chart(result['data'])
            st.plotly_chart(volume_chart, use_container_width=True)
        with col2:
            rsi_chart = create_rsi_chart(result['data'])
            st.plotly_chart(rsi_chart, use_container_width=True)

# Run the page
show_dashboard()