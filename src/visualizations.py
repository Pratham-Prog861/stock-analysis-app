"""
Visualization module - creates interactive charts with Plotly
"""

import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd

def create_candlestick_chart(data, ticker):
    """Create interactive candlestick chart"""
    fig = go.Figure(data=[go.Candlestick(
        x=data['Date'],
        open=data['Open'],
        high=data['High'],
        low=data['Low'],
        close=data['Close'],
        name=ticker,
        increasing_line_color='#00ff00',
        decreasing_line_color='#ff0000'
    )])
    
    # Add moving averages
    if 'SMA_20' in data.columns:
        fig.add_trace(go.Scatter(
            x=data['Date'], y=data['SMA_20'],
            mode='lines', name='20-day SMA',
            line=dict(color='orange', width=1)
        ))
    
    if 'SMA_50' in data.columns:
        fig.add_trace(go.Scatter(
            x=data['Date'], y=data['SMA_50'],
            mode='lines', name='50-day SMA',
            line=dict(color='blue', width=1)
        ))
    
    fig.update_layout(
        title=f"{ticker} - Candlestick Chart",
        yaxis_title="Price ($)",
        xaxis_title="Date",
        template="plotly_dark",
        height=500,
        hovermode='x unified'
    )
    
    return fig

def create_volume_chart(data):
    """Create volume bar chart"""
    colors = ['#ff0000' if close < open else '#00ff00' 
              for close, open in zip(data['Close'], data['Open'])]
    
    fig = go.Figure(data=[go.Bar(
        x=data['Date'],
        y=data['Volume'],
        marker_color=colors,
        name='Volume'
    )])
    
    # Add volume moving average
    if 'Volume_SMA' in data.columns:
        fig.add_trace(go.Scatter(
            x=data['Date'], y=data['Volume_SMA'],
            mode='lines', name='20-day Volume Avg',
            line=dict(color='yellow', width=1)
        ))
    
    fig.update_layout(
        title="Trading Volume",
        yaxis_title="Volume",
        xaxis_title="Date",
        template="plotly_dark",
        height=300
    )
    
    return fig

def create_rsi_chart(data):
    """Create RSI indicator chart"""
    fig = make_subplots(rows=2, cols=1, shared_xaxes=True,
                        vertical_spacing=0.05,
                        row_heights=[0.3, 0.7])
    
    # Price chart
    fig.add_trace(go.Scatter(
        x=data['Date'], y=data['Close'],
        mode='lines', name='Close Price',
        line=dict(color='white')
    ), row=1, col=1)
    
    # RSI chart
    fig.add_trace(go.Scatter(
        x=data['Date'], y=data['RSI'],
        mode='lines', name='RSI',
        line=dict(color='purple', width=2)
    ), row=2, col=1)
    
    # Add overbought/oversold lines
    fig.add_hline(y=70, line_dash="dash", line_color="red", row=2, col=1)  # type: ignore[arg-type]
    fig.add_hline(y=30, line_dash="dash", line_color="green", row=2, col=1)  # type: ignore[arg-type]
    
    fig.update_layout(
        title="RSI Indicator (Relative Strength Index)",
        template="plotly_dark",
        height=500,
        showlegend=False
    )
    
    fig.update_yaxes(title_text="Price ($)", row=1, col=1)
    fig.update_yaxes(title_text="RSI", row=2, col=1)
    
    return fig

def create_macd_chart(data):
    """Create MACD indicator chart"""
    fig = make_subplots(rows=2, cols=1, shared_xaxes=True,
                        vertical_spacing=0.05,
                        row_heights=[0.3, 0.7])
    
    # Price chart with EMAs
    fig.add_trace(go.Scatter(
        x=data['Date'], y=data['Close'],
        mode='lines', name='Close Price',
        line=dict(color='white')
    ), row=1, col=1)
    
    if 'EMA_12' in data.columns:
        fig.add_trace(go.Scatter(
            x=data['Date'], y=data['EMA_12'],
            mode='lines', name='EMA 12',
            line=dict(color='blue', width=1)
        ), row=1, col=1)
    
    if 'EMA_26' in data.columns:
        fig.add_trace(go.Scatter(
            x=data['Date'], y=data['EMA_26'],
            mode='lines', name='EMA 26',
            line=dict(color='orange', width=1)
        ), row=1, col=1)
    
    # MACD chart
    fig.add_trace(go.Bar(
        x=data['Date'], y=data['MACD_diff'],
        name='MACD Histogram',
        marker_color=['#00ff00' if val >= 0 else '#ff0000' for val in data['MACD_diff']]
    ), row=2, col=1)
    
    fig.add_trace(go.Scatter(
        x=data['Date'], y=data['MACD'],
        mode='lines', name='MACD',
        line=dict(color='cyan', width=2)
    ), row=2, col=1)
    
    fig.add_trace(go.Scatter(
        x=data['Date'], y=data['MACD_signal'],
        mode='lines', name='Signal',
        line=dict(color='yellow', width=2)
    ), row=2, col=1)
    
    fig.update_layout(
        title="MACD Indicator",
        template="plotly_dark",
        height=500
    )
    
    fig.update_yaxes(title_text="Price ($)", row=1, col=1)
    fig.update_yaxes(title_text="MACD", row=2, col=1)
    
    return fig

def create_dashboard(data, ticker):
    """Create complete dashboard with multiple charts"""
    fig = make_subplots(
        rows=4, cols=2,
        shared_xaxes=True,
        vertical_spacing=0.08,
        horizontal_spacing=0.1,
        row_heights=[0.35, 0.25, 0.2, 0.2],
        subplot_titles=("Candlestick", "Volume", "RSI", "MACD", 
                       "Bollinger Bands", "Price Distribution")
    )
    
    # Candlestick chart
    fig.add_trace(go.Candlestick(
        x=data['Date'], open=data['Open'], high=data['High'],
        low=data['Low'], close=data['Close'], name='Price'
    ), row=1, col=1)
    
    # Volume
    colors = ['red' if close < open else 'green' 
              for close, open in zip(data['Close'], data['Open'])]
    fig.add_trace(go.Bar(x=data['Date'], y=data['Volume'],
                         marker_color=colors, name='Volume'), row=1, col=2)
    
    # RSI
    fig.add_trace(go.Scatter(x=data['Date'], y=data['RSI'],
                            mode='lines', name='RSI', line=dict(color='purple')),
                 row=2, col=1)
    fig.add_hline(y=70, line_dash="dash", line_color="red", row=2, col=1)  # type: ignore[arg-type]
    fig.add_hline(y=30, line_dash="dash", line_color="green", row=2, col=1)  # type: ignore[arg-type]
    
    # MACD
    fig.add_trace(go.Bar(x=data['Date'], y=data['MACD_diff'],
                        name='Histogram', marker_color=['green' if v>=0 else 'red' for v in data['MACD_diff']]),
                 row=2, col=2)
    fig.add_trace(go.Scatter(x=data['Date'], y=data['MACD'],
                            mode='lines', name='MACD', line=dict(color='cyan')),
                 row=2, col=2)
    fig.add_trace(go.Scatter(x=data['Date'], y=data['MACD_signal'],
                            mode='lines', name='Signal', line=dict(color='yellow')),
                 row=2, col=2)
    
    # Bollinger Bands
    fig.add_trace(go.Scatter(x=data['Date'], y=data['Close'],
                            mode='lines', name='Close', line=dict(color='white')),
                 row=3, col=1)
    fig.add_trace(go.Scatter(x=data['Date'], y=data['BB_upper'],
                            mode='lines', name='Upper BB', line=dict(color='gray', dash='dash')),
                 row=3, col=1)
    fig.add_trace(go.Scatter(x=data['Date'], y=data['BB_lower'],
                            mode='lines', name='Lower BB', line=dict(color='gray', dash='dash')),
                 row=3, col=1)
    
    # Price distribution histogram
    fig.add_trace(go.Histogram(x=data['Close'], nbinsx=30,
                              name='Price Distribution', marker_color='blue'),
                 row=3, col=2)
    
    fig.update_layout(
        title=f"{ticker} - Complete Analysis Dashboard",
        template="plotly_dark",
        height=1000,
        showlegend=False
    )
    
    return fig