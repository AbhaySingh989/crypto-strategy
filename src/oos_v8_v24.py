import pandas as pd
import numpy as np
import os

def simulate_trades(df, signal_col, sl_pct, tp_pct):
    trades = []
    in_position = False
    entry_price = 0
    stop_loss = 0
    take_profit = 0
    
    equity_curve = [1.0]
    current_equity = 1.0
    
    for i in range(len(df)):
        if not in_position:
            if df[signal_col].iloc[i] == 1:
                in_position = True
                entry_price = df['Close'].iloc[i]
                stop_loss = entry_price * (1 - sl_pct)
                take_profit = entry_price * (1 + tp_pct)
        else:
            if df['Low'].iloc[i] <= stop_loss:
                trades.append(-sl_pct)
                current_equity *= (1 - sl_pct)
                in_position = False
            elif df['High'].iloc[i] >= take_profit:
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
        return {'No. of Trades': 0, 'Win Rate (%)': 0, 'Avg Gain (%)': 0, 'Total Return (%)': 0, 'Max Drawdown (%)': 0}

def run_oos():
    df = pd.read_csv("data/processed_btc_60d.csv", index_col='Datetime', parse_dates=True)
    start_train = df.index.min()
    end_train = start_train + pd.Timedelta(days=30)
    df_oos = df.loc[end_train:].copy()
    
    # V8 Logic
    df_oos['ema_dist_200'] = (df_oos['Close'] - df_oos['EMA_200']) / df_oos['EMA_200']
    df_oos['vol_sma_20'] = df_oos['Volume'].rolling(20).mean()
    df_oos['signal_v8'] = np.where(
        (df_oos['ema_dist_200'] < -0.005) & 
        (df_oos['RSI_14'] < 30) & 
        (df_oos['Volume'] > df_oos['vol_sma_20'] * 1.2),
        1, 0
    )
    
    # V24 Logic
    df_oos['ema_dist_20'] = (df_oos['Close'] - df_oos['EMA_20']) / df_oos['EMA_20']
    df_oos['vol_median_50'] = df_oos['Volume'].rolling(window=50).median()
    df_oos['signal_v24'] = np.where(
        (df_oos['Close'] > df_oos['EMA_200']) & 
        (df_oos['ema_dist_20'] < -0.003) & 
        (df_oos['RSI_14'] < 40) & 
        (df_oos['Volume'] > df_oos['vol_median_50'] * 1.5), 
        1, 0
    )
    
    res_v8 = simulate_trades(df_oos, 'signal_v8', 0.001, 0.002)
    res_v24 = simulate_trades(df_oos, 'signal_v24', 0.0015, 0.0015)
    
    print("=== V8_RegimeReversion OOS ===")
    for k, v in res_v8.items(): print(f"{k}: {v}")
    
    print("\n=== V24_BalancedReversal OOS ===")
    for k, v in res_v24.items(): print(f"{k}: {v}")

if __name__ == "__main__":
    run_oos()
