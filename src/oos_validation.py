import pandas as pd
import numpy as np
import os

def run_oos_validation(file_path):
    df = pd.read_csv(file_path, index_col='Datetime', parse_dates=True)
    
    # Split for Out-of-Sample (Remaining data after first 30 days)
    start_train = df.index.min()
    end_train = start_train + pd.Timedelta(days=30)
    df_oos = df.loc[end_train:].copy()
    
    if df_oos.empty:
        return "No out-of-sample data available."

    # Strategy Logic: Refined Balanced Reversal
    df_oos['ema_dist_20'] = (df_oos['Close'] - df_oos['EMA_20']) / df_oos['EMA_20']
    df_oos['vol_median'] = df_oos['Volume'].rolling(window=50).median()
    df_oos['atr_sma'] = df_oos['ATRr_14'].rolling(window=50).mean()
    
    # Generate Signals
    df_oos['signal'] = np.where(
        (df_oos['Close'] > df_oos['EMA_200']) & 
        (df_oos['ema_dist_20'] < -0.003) & 
        (df_oos['RSI_14'] < 38) & 
        (df_oos['Volume'] > df_oos['vol_median'] * 1.5) & 
        (df_oos['ATRr_14'] < df_oos['atr_sma'] * 1.2),
        1, 0
    )
    
    # Execution: 0.15% SL / 0.15% TP
    sl_pct = 0.0015
    tp_pct = 0.0015
    
    trades = []
    in_position = False
    entry_price = 0
    stop_loss = 0
    take_profit = 0
    
    # For Drawdown Calculation
    equity_curve = [1.0]
    current_equity = 1.0
    
    for i in range(len(df_oos)):
        if not in_position:
            if df_oos['signal'].iloc[i] == 1:
                in_position = True
                entry_price = df_oos['Close'].iloc[i]
                stop_loss = entry_price * (1 - sl_pct)
                take_profit = entry_price * (1 + tp_pct)
        else:
            # Check TP/SL
            if df_oos['Low'].iloc[i] <= stop_loss:
                trades.append(-sl_pct)
                current_equity *= (1 - sl_pct)
                in_position = False
            elif df_oos['High'].iloc[i] >= take_profit:
                trades.append(tp_pct)
                current_equity *= (1 + tp_pct)
                in_position = False
        
        equity_curve.append(current_equity)
                
    trades = np.array(trades)
    equity_curve = np.array(equity_curve)
    
    if len(trades) > 0:
        win_rate = (trades > 0).mean()
        avg_gain = trades.mean()
        total_ret = (equity_curve[-1] - 1)
        
        # Max Drawdown
        peak = np.maximum.accumulate(equity_curve)
        drawdown = (equity_curve - peak) / peak
        max_dd = drawdown.min()
        
        return {
            'No. of Trades': len(trades),
            'Win Rate (%)': round(win_rate * 100, 2),
            'Avg Gain (%)': round(avg_gain * 100, 4),
            'Total Return (%)': round(total_ret * 100, 2),
            'Max Drawdown (%)': round(max_dd * 100, 2)
        }
    else:
        return "No trades triggered in the out-of-sample period."

if __name__ == "__main__":
    processed_file = "data/processed_btc_60d.csv"
    if os.path.exists(processed_file):
        print("Running Out-of-Sample Validation for 'Refined Balanced Reversal'...")
        results = run_oos_validation(processed_file)
        if isinstance(results, dict):
            print("\n=== Out-of-Sample Report (Final 30 Days) ===")
            for k, v in results.items():
                print(f"{k}: {v}")
        else:
            print(results)
    else:
        print("Processed data not found.")

