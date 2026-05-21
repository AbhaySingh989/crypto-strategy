import pandas as pd
import numpy as np
import pandas_ta as ta
import os

def run_eda_and_features(file_path, output_name):
    print(f"Processing {file_path}...")
    # Yahoo Finance CSV has multi-row headers. Let's skip the extra info rows.
    # Looking at the 'Get-Content' output:
    # Row 0: Price,Close,High,Low,Open,Volume
    # Row 1: Ticker,BTC-USD...
    # Row 2: Datetime,,,,,
    # Row 3+: Data
    
    df = pd.read_csv(file_path, skiprows=2)
    df.columns = ['Datetime', 'Close', 'High', 'Low', 'Open', 'Volume']
    
    # Ensure correct index
    df['Datetime'] = pd.to_datetime(df['Datetime'])
    df.set_index('Datetime', inplace=True)
    
    # --- Phase 1: EDA ---
    # Log Returns
    df['log_ret'] = np.log(df['Close'] / df['Close'].shift(1))
    
    # Volatility (Standard Deviation of returns over 20 periods)
    df['volatility'] = df['log_ret'].rolling(window=20).std()
    
    # Average True Range (ATR)
    df.ta.atr(length=14, append=True)
    
    # Volume SMA
    df['volume_sma'] = df['Volume'].rolling(window=20).mean()
    
    # --- Phase 2: Feature Engineering ---
    # Trend
    df.ta.ema(length=20, append=True)
    df.ta.ema(length=50, append=True)
    df.ta.ema(length=200, append=True)
    
    # Momentum
    df.ta.rsi(length=14, append=True)
    df.ta.macd(append=True)
    
    # Volatility Bands
    df.ta.bbands(length=20, std=2, append=True)
    
    # Clean up
    df.dropna(inplace=True)
    
    # Save processed data
    output_path = f"data/processed_{output_name}.csv"
    df.to_csv(output_path)
    print(f"Processed data saved to {output_path}")
    
    # Basic Stats for Strategy Discussion
    print("\n--- Summary Statistics ---")
    print(f"Total Rows: {len(df)}")
    print(f"Avg Volatility: {df['volatility'].mean():.6f}")
    print(f"Avg RSI: {df['RSI_14'].mean():.2f}")
    print(f"Max Close: {df['Close'].max()}")
    print(f"Min Close: {df['Close'].min()}")
    
if __name__ == "__main__":
    if os.path.exists("data/btc_usdt_5m_60d.csv"):
        run_eda_and_features("data/btc_usdt_5m_60d.csv", "btc_60d")
    else:
        print("Data file not found.")
