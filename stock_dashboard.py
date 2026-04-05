import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from datetime import datetime

#config----------------------------------------
TICKERS = ["AAPL", "MSFT", "GOOGL", "NVDA"]
START_DATE = '2022-01-01'
END_DATE = datetime.today().strftime('%Y-%m-%d')
#------------------------------------------------

#----- Download Price Data ------------------------------------
print("dowmloading stock data...")
raw_data = yf.download(TICKERS, start=START_DATE, end=END_DATE)
prices = raw_data['Close']
print(f"Downloaded {len(prices)} days of data for {len(TICKERS)} stocks.")
print(prices.tail())
#------------------Download Price Data--------------------------------

#------------- Calculate Technical Indicators ------------------
ma_50 = prices.rolling(window=50).mean()
ma_200 = prices.rolling(window=200).mean()
# Cumulative return from start date (how much each stock has gained/lost)
cumulative_returns = (prices / prices.iloc[0] - 1) * 100

# Total return over the full period (single number per stock)
total_returns = cumulative_returns.iloc[-1].sort_values(ascending=False)
# --- New: Risk Metrics ---
daily_returns = prices.pct_change().dropna()
rolling_vol = daily_returns.rolling(window=30).std() * np.sqrt(252) * 100

risk_free_rate = 0.043  # Approximate current 3-month T-bill rate

annualized_return = daily_returns.mean() * 252
annualized_vol = daily_returns.std() * np.sqrt(252)
sharpe_ratios = (annualized_return - risk_free_rate) / annualized_vol
sharpe_ratios = sharpe_ratios.sort_values(ascending=False)


# --- --------------------Build Dashboard ------------------------------------
fig = plt.figure(figsize=(16, 18))
fig.suptitle('Stock Market Performance Dashboard', fontsize=18, fontweight='bold', y=0.98)
gs = gridspec.GridSpec(4, 2, figure=fig, hspace=0.55, wspace=0.3)

colors = ['#2196F3', '#4CAF50', '#FF9800', '#E91E63']

# ---------------------------------Panel 1-4: Individual Stock Charts----------------------------------
for i, (ticker, color) in enumerate(zip(TICKERS, colors)):
    row = i // 2
    col = i % 2
    ax = fig.add_subplot(gs[row, col])

    ax.plot(prices.index, prices[ticker], color=color, linewidth=1.5, label='Price', alpha=0.9)
    ax.plot(ma_50.index, ma_50[ticker], color='orange', linewidth=1, linestyle='--', label='50-day MA')
    ax.plot(ma_200.index, ma_200[ticker], color='red', linewidth=1, linestyle='--', label='200-day MA')

    ax.set_title(f'{ticker}', fontsize=13, fontweight='bold')
    ax.set_ylabel('Price (USD)', fontsize=9)
    ax.legend(fontsize=7, loc='upper left')
    ax.grid(True, alpha=0.3)
    ax.tick_params(axis='x', rotation=30, labelsize=8)
    # ---------------------------------Panel 1-4: Individual Stock Charts----------------------------------

# ---------------------Panel 5: Cumulative Returns Comparison---------------------------------
ax5 = fig.add_subplot(gs[2, 0])
for ticker, color in zip(TICKERS, colors):
    ax5.plot(cumulative_returns.index, cumulative_returns[ticker],
             color=color, linewidth=1.8, label=ticker)
ax5.axhline(y=0, color='black', linewidth=0.8, linestyle='-')
ax5.set_title('Cumulative Returns (%)', fontsize=13, fontweight='bold')
ax5.set_ylabel('Return (%)', fontsize=9)
ax5.legend(fontsize=8)
ax5.grid(True, alpha=0.3)
ax5.tick_params(axis='x', rotation=30, labelsize=8)

# --- Panel 6: Total Return Bar Chart ---
ax6 = fig.add_subplot(gs[2, 1])
bar_colors = [colors[TICKERS.index(t)] for t in total_returns.index]
bars = ax6.bar(total_returns.index, total_returns.values, color=bar_colors, edgecolor='white', linewidth=0.5)
ax6.axhline(y=0, color='black', linewidth=0.8)
ax6.set_title('Total Return Since Jan 2022 (%)', fontsize=13, fontweight='bold')
ax6.set_ylabel('Return (%)', fontsize=9)
ax6.grid(True, alpha=0.3, axis='y')

for bar, val in zip(bars, total_returns.values):
    ax6.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
             f'{val:.1f}%', ha='center', va='bottom', fontsize=9, fontweight='bold')
# ----------------------- Panel 7: Rolling 30-Day Volatility --------------------------------
ax7 = fig.add_subplot(gs[3, 0])
for ticker, color in zip(TICKERS, colors):
    ax7.plot(rolling_vol.index, rolling_vol[ticker],
             color=color, linewidth=1.5, label=ticker)
ax7.set_title('Rolling 30-Day Annualized Volatility (%)', fontsize=13, fontweight='bold')
ax7.set_ylabel('Volatility (%)', fontsize=9)
ax7.legend(fontsize=8)
ax7.grid(True, alpha=0.3)
ax7.tick_params(axis='x', rotation=30, labelsize=8)
#----------------------------Panel 7: Rolling 30-Day Volatility----------------------

# ------------------------ Panel 8: Sharpe Ratio Comparison----------------------------
ax8 = fig.add_subplot(gs[3, 1])
bar_colors_sharpe = [colors[TICKERS.index(t)] for t in sharpe_ratios.index]
bars8 = ax8.bar(sharpe_ratios.index, sharpe_ratios.values,
                color=bar_colors_sharpe, edgecolor='white', linewidth=0.5)
ax8.axhline(y=0, color='black', linewidth=0.8)
ax8.axhline(y=1, color='gray', linewidth=0.8, linestyle='--', alpha=0.6)
ax8.set_title('Sharpe Ratio (Risk-Adjusted Return)', fontsize=13, fontweight='bold')
ax8.set_ylabel('Sharpe Ratio', fontsize=9)
ax8.grid(True, alpha=0.3, axis='y')

for bar, val in zip(bars8, sharpe_ratios.values):
    ax8.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.02,
             f'{val:.2f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
    #--------------------------Panel 8: Sharpe Ratio Comparison--------------------------

plt.savefig('stock_dashboard.png', dpi=150, bbox_inches='tight')
print("Dashboard saved as stock_dashboard.png")
plt.show()


    
