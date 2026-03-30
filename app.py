"""
Main entry point for the Streamlit app
"""

import streamlit as st
import sys
import os

# Add src to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Page config MUST be the first Streamlit command
st.set_page_config(
    page_title="Stock Analysis Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: nowrap;
        gap: 8px;
    }
    .reportview-container .main .block-container {
        padding-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("📈 Stock Analyzer")
    st.markdown("---")
    st.markdown("### About")
    st.info("""
    This tool analyzes stocks using:
    - Moving Averages (20 & 50 day)
    - RSI (Relative Strength Index)
    - MACD
    - Bollinger Bands
    - Volume Analysis
    
    **Disclaimer:** This is for educational purposes only. 
    Always do your own research before investing.
    """)
    
    st.markdown("---")
    st.markdown("### Supported Markets")
    st.markdown("""
    - 🇺🇸 US (NYSE, NASDAQ)
    - 🇮🇳 India (NSE, BSE) - add .NS suffix
    - 🇯🇵 Japan (TSE) - add .T suffix
    - 🇬🇧 UK (LSE) - add .L suffix
    - 🇨🇳 China (HKEX) - add .HK suffix
    """)
    
    st.markdown("---")
    st.markdown(f"**Version:** 1.0.0")

# Navigation - using pages folder automatically
st.logo = None  # Disable default logo

st.markdown("# 🚀 Welcome to Stock Analysis Dashboard")
st.markdown("Get real-time stock analysis and buy/sell recommendations based on technical indicators.")

st.info("👈 **Get Started:** Use the sidebar navigation or click on the pages above to begin.")

# Quick start example
with st.expander("📖 Quick Start Guide"):
    st.markdown("""
    1. Go to the **Dashboard** page
    2. Enter a stock ticker (e.g., AAPL, MSFT, GOOGL)
    3. Select analysis period
    4. Click **Analyze**
    5. View the recommendation and charts
    
    **Global Ticker Examples:**
    - Apple: `AAPL` (US)
    - Reliance Industries: `RELIANCE.NS` (India)
    - Toyota: `7203.T` (Japan)
    - HSBC: `HSBA.L` (UK)
    - Tencent: `0700.HK` (Hong Kong)
    """)

# Footer
st.markdown("---")
st.caption("⚠️ This is a personal project for educational purposes. Not financial advice.")