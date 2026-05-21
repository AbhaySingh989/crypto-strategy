import pandas as pd
import numpy as np
import os

def backtest_strategies(file_path):
    df = pd.read_csv(file_path, index_col='Datetime', parse_dates=True)
    
    # --- Strategy 1: Trend-Following (EMA Cross) ---
    df['s1_signal'] = np.where((df['EMA_20'] > df['EMA_50']) & (df['Close'] > df['EMA_200']), 1, 0)
    df['s1_returns'] = df['s1_signal'].shift(1) * df['log_ret']
    
    # --- Strategy 2: Mean Reversion (BB + RSI) ---
    df['s2_signal'] = np.where((df['Close'] < df['BBL_20_2.0']) & (df['RSI_14'] < 30), 1, 0)
    # Simple logic: Hold until middle band is reached (Exit logic is simplified for vectorized)
    df['s2_returns'] = df['s2_signal'].shift(1) * df['log_ret']
    
    # --- Strategy 3: Volatility Breakout (MACD + Volume) ---
    df['s3_signal'] = np.where((df['MACDh_12_26_9'] > 0) & (df['Close'] > df['EMA_50']) & (df['Volume'] > df['volume_sma']), 1, 0)
    df['s3_returns'] = df['s3_signal'].shift(1) * df['log_ret']
    
    # Performance Calculation
    results = {}
    for i in [1, 2, 3]:
        sig_col = f's{i}_signal'
        # Identify trade entries (signal goes from 0 to 1)
        df['trade_id'] = (df[sig_col] != df[sig_col].shift()).cumsum()
        trade_groups = df[df[sig_col] == 1].groupby('trade_id')
        
        trade_returns = []
        for _, group in trade_groups:
            # Cumulative log return for the duration of the trade
            trade_ret = np.exp(group['log_ret'].sum()) - 1
            trade_returns.append(trade_ret)
        
        trade_returns = np.array(trade_returns)
        num_trades = len(trade_returns)
        
        if num_trades > 0:
            wins = trade_returns[trade_returns > 0]
            losses = trade_returns[trade_returns <= 0]
            
            avg_win = wins.mean() if len(wins) > 0 else 0
            avg_loss = abs(losses.mean()) if len(losses) > 0 else 0
            rr_ratio = avg_win / avg_loss if avg_loss > 0 else float('inf')
            win_rate = len(wins) / num_trades
            total_ret = (np.exp(df[f's{i}_returns'].sum()) - 1)
            
            # Max Drawdown
            cum_ret = np.exp(df[f's{i}_returns'].cumsum()) - 1
            drawdown = (cum_ret - cum_ret.cummax()).min()
            
            results[f'Strategy {i}'] = {
                'Total Return (%)': round(total_ret * 100, 2),
                'Win Rate (%)': round(win_rate * 100, 2),
                'Max Drawdown (%)': round(drawdown * 100, 2),
                'Trade Count': num_trades,
                'Avg Win (%)': round(avg_win * 100, 2),
                'Avg Loss (%)': round(avg_loss * 100, 2),
                'R:R Ratio': round(rr_ratio, 2)
            }
        else:
            results[f'Strategy {i}'] = {'Trade Count': 0}
            
    return results

if __name__ == "__main__":
    processed_file = "data/processed_btc_60d.csv"
    if os.path.exists(processed_file):
        report = backtest_strategies(processed_file)
        print("\n=== Strategy Backtest Report (60 Days, 5m Interval) ===")
        print(pd.DataFrame(report).T)
        
        # Save to file
        pd.DataFrame(report).T.to_csv("results/backtest_report.csv")
    else:
        print("Processed data not found.")
