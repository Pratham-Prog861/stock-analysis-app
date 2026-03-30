# Stock Analysis Dashboard

A real-time stock analysis application that provides buy/sell recommendations using technical indicators. Built with Python and Streamlit.

![Stock Analysis Dashboard](https://img.shields.io/badge/Python-3.11+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.55+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## Features

- **Real-time Stock Data**: Fetches data from Yahoo Finance
- **Technical Indicators**: SMA, EMA, RSI, MACD, Bollinger Bands, ATR
- **Buy/Sell Recommendations**: AI-powered recommendations based on multiple indicators
- **Interactive Charts**: Candlestick, Volume, RSI, and MACD charts
- **Global Market Support**: US, India (NSE/BSE), Japan, Hong Kong, UK, Canada, Germany

## Supported Markets

| Market | Ticker Suffix | Example |
|--------|---------------|---------|
| US (NYSE/NASDAQ) | - | AAPL, MSFT |
| India (NSE) | .NS | RELIANCE.NS, TCS.NS |
| India (BSE) | .BO | RELIANCE.BO |
| Japan (TSE) | .T | 9984.T |
| Hong Kong | .HK | 0700.HK |
| UK (LSE) | .L | BP.L |
| Canada (TSX) | .TO | TD.TO |
| Germany | .DE | BMW.DE |

## Installation

1. Clone the repository:

```bash
git clone https://github.com/pratham-prog861/stock-analysis-app.git
cd stock-analysis-app
```

2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate the virtual environment:

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux/Mac:**

```bash
source .venv/bin/activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the Streamlit application:

```bash
streamlit run app.py
```

The dashboard will open in your browser at `http://localhost:8501`.

## Project Structure

```bash
stock-analysis-app/
├── app.py                 # Main Streamlit application
├── config.py              # Configuration settings
├── requirements.txt      # Python dependencies
├── README.md             # This file
├── LICENSE               # MIT License
├── src/
│   ├── __init__.py
│   ├── analyzer.py       # Stock analysis logic
│   ├── data_fetcher.py   # Data fetching from yfinance
│   └── visualizations.py # Chart generation
├── pages/
│   ├── Dashboard.py      # Main dashboard page
│   └── Technical_Indicators.py # Detailed indicators page
└── .streamlit/
    └── config.toml       # Streamlit configuration
```

## Technical Indicators Used

- **SMA (Simple Moving Average)**: 20-day and 50-day
- **EMA (Exponential Moving Average)**: 12-day and 26-day
- **RSI (Relative Strength Index)**: 14-day period
- **MACD**: 12/26/9 configuration
- **Bollinger Bands**: 20-day, 2 standard deviations
- **ATR (Average True Range)**: Volatility measure

## Recommendation Logic

The algorithm scores stocks based on:

- Moving Average crossovers (+2 / -1)
- RSI oversold/overbought conditions (+3 / -2)
- MACD signal line position (+1.5 / -1)
- Bollinger Bands proximity (+2 / -1)
- Volume trends (+1)

Score thresholds:

- ≥3: STRONG BUY
- ≥1: BUY
- ≥-1: HOLD
- ≥-3: SELL
- <-3: STRONG SELL

## Technologies

- **Python 3.11+**: Programming language
- **Streamlit**: Web framework
- **yfinance**: Stock data API
- **pandas**: Data manipulation
- **numpy**: Numerical computing
- **ta**: Technical analysis library
- **plotly**: Interactive charts

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Disclaimer

This software is for educational purposes only. Stock recommendations are generated using technical analysis and should not be considered as financial advice. Always do your own research before making investment decisions.

## Author

Pratham
