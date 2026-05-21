import pandas as pd
import numpy as np
import pandas_ta as ta
import os

def run_iterative_backtest(strategy_name, entry_logic, sl_pct=0.005, tp_pct=0.005):
    """
    Simulates trades with strict TP/SL to find real R:R and Win Rate.
    Uses first 30 days of data only.
    """
    df = pd.read_csv("data/processed_btc_60d.csv", index_col='Datetime', parse_dates=True)
    
    # Split for Training (First 30 days)
    start_date = df.index.min()
    end_date = start_date + pd.Timedelta(days=30)
    df = df.loc[start_date:end_date].copy()
    
    # Add advanced indicators if missing
    df.ta.adx(append=True)
    df.ta.stoch(append=True)
    
    # Apply entry logic
    df['signal'] = entry_logic(df)
    
    trades = []
    in_position = False
    entry_price = 0
    stop_loss = 0
    take_profit = 0
    
    for i in range(len(df)):
        if not in_position:
            if df['signal'].iloc[i] == 1:
                in_position = True
                entry_price = df['Close'].iloc[i]
                stop_loss = entry_price * (1 - sl_pct)
                take_profit = entry_price * (1 + tp_pct)
        else:
            if df['Low'].iloc[i] <= stop_loss:
                trades.append(-sl_pct)
                in_position = False
            elif df['High'].iloc[i] >= take_profit:
                trades.append(tp_pct)
                in_position = False
                
    trades = np.array(trades)
    if len(trades) > 0:
        win_rate = (trades > 0).mean()
        total_ret = np.sum(trades)
        return {
            'strategy': strategy_name,
            'win_rate': round(win_rate * 100, 2),
            'trade_count': len(trades),
            'avg_return': round(trades.mean() * 100, 4),
            'total_return': round(total_ret * 100, 2),
            'rr_ratio': round(tp_pct / sl_pct, 2)
        }
    return None

def log_retrospective(result, logic_desc):
    with open("strategy_retrospective.md", "a") as f:
        f.write(f"## Iteration: {result['strategy']}\n")
        f.write(f"**Logic:** {logic_desc}\n")
        f.write(f"- Win Rate: {result['win_rate']}%\n")
        f.write(f"- R:R Ratio: {result['rr_ratio']}\n")
        f.write(f"- Trade Count: {result['trade_count']}\n")
        f.write(f"- Total Return: {result['total_return']}%\n")
        # Added trade count check to Outcome
        criteria_met = result['win_rate'] >= 75 and result['rr_ratio'] >= 1 and result['trade_count'] >= 5
        f.write(f"**Outcome:** {'Criteria Met' if criteria_met else 'Criteria NOT Met (Min 5 trades required)'}\n\n")

# Iteration 26: Refined Balanced Reversal
# Logic: V24 but with a slightly tighter RSI and Volatility filter
def logic_v26(df):
    df['ema_dist_20'] = (df['Close'] - df['EMA_20']) / df['EMA_20']
    df['vol_median'] = df['Volume'].rolling(window=50).median()
    df['atr_sma'] = df['ATRr_14'].rolling(window=50).mean()
    return np.where(
        (df['Close'] > df['EMA_200']) & 
        (df['ema_dist_20'] < -0.003) & 
        (df['RSI_14'] < 38) & # Slightly tighter than V24 (40)
        (df['Volume'] > df['vol_median'] * 1.5) & 
        (df['ATRr_14'] < df['atr_sma'] * 1.2), # Avoid extreme volatility spikes
        1, 0
    )

if __name__ == "__main__":
    if not os.path.exists("strategy_retrospective.md"):
        with open("strategy_retrospective.md", "w") as f:
            f.write("# Strategy Retrospective Log\n\n")
            
    # Test V26
    res26 = run_iterative_backtest("V26_RefinedReversal", logic_v26, sl_pct=0.0015, tp_pct=0.0015) # 1:1 RR
    if res26:
        log_retrospective(res26, "Price > EMA 200, Price > 0.3% below EMA 20, RSI < 38, Vol > 1.5x Median, ATR < 1.2x SMA. Fixed 0.15% SL / 0.15% TP.")
        print(f"Iteration 26 Complete: Win Rate {res26['win_rate']}%, Trade Count: {res26['trade_count']}")
    else:
        print("Iteration 26: No trades found.")

