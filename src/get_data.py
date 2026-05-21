import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

def download_btc_data(period, interval="5m"):
    ticker = "BTC-USD" # Yahoo Finance uses BTC-USD for USDT pair generally
    print(f"Downloading {ticker} data for period: {period}, interval: {interval}...")
    data = yf.download(ticker, period=period, interval=interval)
    return data

if __name__ == "__main__":
    # Yahoo Finance 5m interval is limited to the last 60 days.
    # To get 3 months of 5m data, we might need to fetch in chunks if possible, 
    # but yfinance/Yahoo API usually restricts 5m to 60 days.
    # Let's try to get what's available.
    
    try:
        data_1m = download_btc_data("1mo", "5m")
        if not data_1m.empty:
            data_1m.to_csv("btc_usdt_5m_1mo.csv")
            print("1 month data saved to btc_usdt_5m_1mo.csv")
        else:
            print("Failed to download 1 month data.")

        # Yahoo Finance 5m interval is limited to the last 60 days.
        data_max = download_btc_data("60d", "5m")
        if not data_max.empty:
            data_max.to_csv("btc_usdt_5m_60d.csv")
            print("60 days data saved to btc_usdt_5m_60d.csv")
        else:
            print("Failed to download 60 days data.")
            
    except Exception as e:
        print(f"An error occurred: {e}")
