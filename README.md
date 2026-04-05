# 📈 Stock Market Performance Dashboard

A multi-stock technical analysis dashboard built in Python that pulls live market data and generates a professional 8-panel visualization comparing price history, moving averages, risk metrics, and cumulative returns across multiple stocks.

## What It Does
- Downloads real-time stock data via the yfinance API
- Calculates 50-day and 200-day simple moving averages
- Computes annualized Sharpe Ratio for each stock using a 4.3% risk-free rate
- Plots rolling 30-day annualized volatility
- Generates cumulative return comparison across all stocks
- Saves output as a high-resolution PNG

## Dashboard Panels
1. Individual price charts with 50/200-day MA overlays (x4 stocks)
2. Cumulative returns comparison (normalized to common start date)
3. Total return bar chart with percentage labels
4. Rolling 30-day annualized volatility
5. Sharpe Ratio comparison with 1.0 benchmark line

## Finance Concepts Demonstrated
- **Moving Averages** — trend identification and Golden/Death Cross signals
- **Sharpe Ratio** — risk-adjusted return measurement (Nobel Prize-winning metric)
- **Rolling Volatility** — annualized using the 252 trading day convention
- **Cumulative Returns** — normalized performance comparison across different price levels

## Libraries Used
- `yfinance` — live market data
- `pandas` — time-series data manipulation
- `numpy` — rolling calculations and annualization
- `matplotlib` — multi-panel dashboard visualization

## How to Run
```bash
pip install yfinance pandas numpy matplotlib
python dashboard.py
```

## Sample Output
<img width="1971" height="2443" alt="stock_dashboard" src="https://github.com/user-attachments/assets/8b636445-f72f-4545-8480-aafd5a5201b6" />


## Skills Demonstrated
Python · Financial Data Analysis · Time-Series Analysis · Data Visualization · Technical Analysis
