# Strategy Retrospective Log

## Iteration: V1_ADX_MeanRev
**Logic:** Stoch < 20, ADX < 25 (Low trend), Price < Lower BB. Fixed 0.3% SL / 0.4% TP.
- Win Rate: 43.82%
- R:R Ratio: 1.33
- Trade Count: 89
- Total Return: 0.6%
**Outcome:** Criteria NOT Met

## Iteration: V2_TrendMomentum
**Logic:** Price > EMA 200, EMA 20 > 50, ADX > 30. Fixed 0.2% SL / 0.25% TP.
- Win Rate: 48.09%
- R:R Ratio: 1.25
- Trade Count: 235
- Total Return: 3.85%
**Outcome:** Criteria NOT Met

## Iteration: V3_VolSqueeze
**Logic:** BB Width < 0.5%, RSI > 60, Price > EMA 200. Fixed 0.15% SL / 0.2% TP.
- Win Rate: 50.56%
- R:R Ratio: 1.33
- Trade Count: 89
- Total Return: 2.4%
**Outcome:** Criteria NOT Met

## Iteration: V4_Sniper
**Logic:** Trend (EMA 200), Momentum (EMA 20 > 50), Pullback (RSI 40-50), Volatility (ATR > SMA). Fixed 0.1% SL / 0.1% TP.
- Win Rate: 41.86%
- R:R Ratio: 1.0
- Trade Count: 129
- Total Return: -2.1%
**Outcome:** Criteria NOT Met

## Iteration: V5_Exhaustion
**Logic:** RSI < 25, Price < Lower BB, Volume > 1.5x SMA. Fixed 0.1% SL / 0.15% TP.
- Win Rate: 40.74%
- R:R Ratio: 1.5
- Trade Count: 27
- Total Return: 0.05%
**Outcome:** Criteria NOT Met

## Iteration: V6_TrendCont
**Logic:** EMA 200 Trend, EMA 20/50 Momentum, RSI > 55, High ATR. Fixed 0.2% SL / 0.2% TP.
- Win Rate: 53.3%
- R:R Ratio: 1.0
- Trade Count: 364
- Total Return: 4.8%
**Outcome:** Criteria NOT Met

## Iteration: V7_UltraSelective
**Logic:** ADX > 40, RSI > 70, Volume > 3x Median, Price > EMA 200. Fixed 0.15% SL / 0.15% TP.
- Win Rate: 43.14%
- R:R Ratio: 1.0
- Trade Count: 51
- Total Return: -1.05%
**Outcome:** Criteria NOT Met

## Iteration: V8_RegimeReversion
**Logic:** Price > 0.5% below EMA 200, RSI < 30, Volume > 1.2x SMA. Fixed 0.1% SL / 0.2% TP (2:1 RR).
- Win Rate: 50.0%
- R:R Ratio: 2.0
- Trade Count: 66
- Total Return: 3.3%
**Outcome:** Criteria NOT Met

## Iteration: V9_VolumeSniper
**Logic:** Volume > 5x Median, Price > Prev High, Price > EMA 200. Fixed 0.1% SL / 0.1% TP.
- Win Rate: 41.71%
- R:R Ratio: 1.0
- Trade Count: 350
- Total Return: -5.8%
**Outcome:** Criteria NOT Met

## Iteration: V10_TripleLayer
**Logic:** Price > EMA 200, Price < EMA 50 (Pullback), Price > EMA 20 (Reversal), RSI > 45. Fixed 0.2% SL / 0.2% TP.
- Win Rate: 54.0%
- R:R Ratio: 1.0
- Trade Count: 50
- Total Return: 0.8%
**Outcome:** Criteria NOT Met

## Iteration: V11_FlashCrash
**Logic:** Price > 1% below EMA 200, RSI < 20, Volume > 10x Median. Fixed 0.2% SL / 0.2% TP.
- Win Rate: 66.67%
- R:R Ratio: 1.0
- Trade Count: 12
- Total Return: 0.8%
**Outcome:** Criteria NOT Met

## Iteration: V13_AlphaRebound
**Logic:** Price > 1% below EMA 200, RSI < 20, Volume > 8x Median. Fixed 0.2% SL / 0.2% TP.
- Win Rate: 66.67%
- R:R Ratio: 1.0
- Trade Count: 12
- Total Return: 0.8%
**Outcome:** Criteria NOT Met

## Iteration: V14_UltraExhaustion
**Logic:** Price > 1.5% below EMA 200, RSI < 12, Volume > 12x Median. Fixed 0.2% SL / 0.3% TP.
- Win Rate: 100.0%
- R:R Ratio: 1.5
- Trade Count: 1
- Total Return: 0.3%
**Outcome:** Criteria Met

## Iteration: V15_RelaxedExhaustion
**Logic:** Price > 0.8% below EMA 200, RSI < 25, Volume > 4x Median. Fixed 0.15% SL / 0.15% TP.
- Win Rate: 46.15%
- R:R Ratio: 1.0
- Trade Count: 26
- Total Return: -0.3%
**Outcome:** Criteria NOT Met (Min 5 trades required)

## Iteration: V16_TrendScalper
**Logic:** EMA 200 Trend, EMA 20/50 Momentum, RSI 45-55 Pullback, Volatility > Median. Fixed 0.15% SL / 0.15% TP.
- Win Rate: 46.84%
- R:R Ratio: 1.0
- Trade Count: 190
- Total Return: -1.8%
**Outcome:** Criteria NOT Met (Min 5 trades required)

## Iteration: V17_VolSqueeze
**Logic:** BB Width < 0.6%, RSI > 65, Price > EMA 200. Fixed 0.2% SL / 0.2% TP.
- Win Rate: 49.15%
- R:R Ratio: 1.0
- Trade Count: 59
- Total Return: -0.2%
**Outcome:** Criteria NOT Met (Min 5 trades required)

## Iteration: V18_TrendReversion
**Logic:** Price > EMA 200, RSI < 25, Price < Lower BB. Fixed 0.1% SL / 0.1% TP.
- Win Rate: 100.0%
- R:R Ratio: 1.0
- Trade Count: 1
- Total Return: 0.1%
**Outcome:** Criteria NOT Met (Min 5 trades required)

## Iteration: V19_FreqReversion
**Logic:** Price > EMA 200, RSI < 40, Price < Lower BB * 1.002. Fixed 0.15% SL / 0.15% TP.
- Win Rate: 51.11%
- R:R Ratio: 1.0
- Trade Count: 90
- Total Return: 0.3%
**Outcome:** Criteria NOT Met (Min 5 trades required)

## Iteration: V20_MomentumSniper
**Logic:** EMA 20 > 50 > 200, RSI > 60, Volume > 1.5x SMA. Fixed 0.2% SL / 0.2% TP.
- Win Rate: 49.7%
- R:R Ratio: 1.0
- Trade Count: 165
- Total Return: -0.2%
**Outcome:** Criteria NOT Met (Min 5 trades required)

## Iteration: V21_ADXSniper
**Logic:** ADX > 45, EMA 20 > 50, RSI > 65, Price > EMA 200. Fixed 0.15% SL / 0.15% TP.
- Win Rate: 49.15%
- R:R Ratio: 1.0
- Trade Count: 59
- Total Return: -0.15%
**Outcome:** Criteria NOT Met (Min 5 trades required)

## Iteration: V22_VolumeBreakout
**Logic:** Price > EMA 200, Volume > 4x Median, RSI > 60, EMA 20 > 50. Fixed 0.2% SL / 0.2% TP.
- Win Rate: 51.37%
- R:R Ratio: 1.0
- Trade Count: 255
- Total Return: 1.4%
**Outcome:** Criteria NOT Met (Min 5 trades required)

## Iteration: V24_BalancedReversal
**Logic:** Price > EMA 200, Price > 0.3% below EMA 20, RSI < 40, Volume > 1.5x Median. Fixed 0.15% SL / 0.15% TP.
- Win Rate: 72.73%
- R:R Ratio: 1.0
- Trade Count: 22
- Total Return: 1.5%
**Outcome:** Criteria NOT Met (Min 5 trades required)

## Iteration: V25_HighConvictionReversal
**Logic:** Price > EMA 200, Price > 0.3% below EMA 20, RSI < 35, Vol > 1.5x Median, Bullish Candle. Fixed 0.15% SL / 0.15% TP.
- Win Rate: 50.0%
- R:R Ratio: 1.0
- Trade Count: 2
- Total Return: 0.0%
**Outcome:** Criteria NOT Met (Min 5 trades required)

## Iteration: V26_RefinedReversal
**Logic:** Price > EMA 200, Price > 0.3% below EMA 20, RSI < 38, Vol > 1.5x Median, ATR < 1.2x SMA. Fixed 0.15% SL / 0.15% TP.
- Win Rate: 85.71%
- R:R Ratio: 1.0
- Trade Count: 7
- Total Return: 0.75%
**Outcome:** Criteria Met

