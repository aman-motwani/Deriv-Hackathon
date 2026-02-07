# Technical Analysis Strategy Guide

## Moving Average Crossover Strategy

### Setup

- **Fast MA**: 9-period EMA (Exponential Moving Average)
- **Slow MA**: 21-period EMA
- **Confirmation**: RSI above 50 for uptrends

### Entry Rules

**Long Entry**:
1. Fast MA crosses above Slow MA
2. RSI > 50
3. Price has retested the Slow MA
4. Volume confirms the move

**Short Entry**:
1. Fast MA crosses below Slow MA
2. RSI < 50
3. Price has retested the Slow MA
4. Volume confirms the move

### Risk Management

- Stop Loss: 1 ATR below entry for long trades
- Stop Loss: 1 ATR above entry for short trades
- Take Profit: 2 ATR above/below entry
- Position Size: 1-2% risk per trade

### Trade Examples

**Winning Trade Example**:
- Entry: 1.0950
- Stop Loss: 1.0930 (20 pips)
- Take Profit: 1.0990 (40 pips)
- Risk-Reward: 1:2 ✓

**Losing Trade Example**:
- Entry: 1.0950
- Stop Loss: 1.0930 (20 pips)
- Exit: 1.0935 (15 pips loss)
- Learn and move on

## Support and Resistance Strategy

### Key Concepts

**Support**: Price level where buying interest emerges
- Buyers step in
- Price tends to bounce upward
- Multiple touches increase strength

**Resistance**: Price level where selling pressure emerges
- Sellers step in
- Price tends to bounce downward
- Multiple touches increase strength

### Trading the Levels

**Long from Support**:
1. Price approaches support level
2. Confirm with technical indicator (RSI > 30)
3. Enter on bounce confirmation
4. Stop just below support
5. Target first resistance above

**Short from Resistance**:
1. Price approaches resistance level
2. Confirm with technical indicator (RSI < 70)
3. Enter on rejection confirmation
4. Stop just above resistance
5. Target first support below

## Volatility Breakout Strategy

### Setup

- **Indicator**: Average True Range (ATR)
- **Consolidation Period**: 20 bars with low volatility (ATR at lows)
- **Breakout**: Price breaks out with high volume

### Entry Rules

**Long Breakout**:
1. Identify consolidation (ATR decreased)
2. Price breaks above consolidation high
3. Volume > average
4. RSI > 50

**Short Breakout**:
1. Identify consolidation (ATR decreased)
2. Price breaks below consolidation low
3. Volume > average
4. RSI < 50

### Risk Management

- Stop Loss: 0.5 ATR beyond breakout level
- Take Profit: 2-3 ATR from entry
- Adjust stops after 1 ATR profit

## Common Mistakes to Avoid

### Trading Against the Trend
❌ Shorting in a strong uptrend
❌ Buying in a strong downtrend
✓ Trade with the trend

### Entering Too Early
❌ Entering before confirmation
❌ Ignoring support/resistance
✓ Wait for confirmation signals

### Ignoring Risk Management
❌ Trading without stop losses
❌ Over-leveraging
✓ Risk 1-2% per trade

### Not Following Your Plan
❌ Moving stops to "save" a losing trade
❌ Taking profits early on winners
✓ Execute your plan consistently

## Performance Metrics to Track

### Win Rate
- Target: 50%+ win rate
- Reality: 40-60% is normal for profitable traders
- Formula: (Winning Trades / Total Trades) × 100

### Profit Factor
- Formula: (Gross Profit / Gross Loss)
- Target: 1.5+ is good, 2.0+ is excellent
- Example: $1000 profit, $500 loss = 2.0 profit factor

### Risk-Reward Ratio
- Formula: Average Win / Average Loss
- Target: 1:2 or better
- Example: Avg win $200, Avg loss $100 = 1:2 ratio

## Backtesting Your Strategy

### What to Test

1. Different timeframes (15m, 1h, 4h, daily)
2. Different instruments (major pairs, minors, exotics)
3. Various market conditions (trending, ranging, volatile)

### Key Metrics to Measure

- Total trades
- Win rate
- Profit factor
- Max drawdown
- Average trade duration
- Best/worst trade

### Optimization Tips

- Test at least 100 trades
- Don't over-optimize (curve fitting)
- Test out-of-sample data
- Maintain position sizing rules

## Market Conditions and Adaptation

### Trending Markets
- Use trend-following strategies
- Trade breakouts
- High probability entries near support/resistance
- Larger potential moves

### Range-Bound Markets
- Use mean reversion
- Trade support and resistance
- Buy low, sell high
- Smaller moves, tighter stops

### Volatile Markets
- Increase stop loss distance
- Reduce position size
- Be cautious with entries
- Use wider stop levels
