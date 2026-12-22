# Slicer Desk

A Grok Bot system rebuilt from the public trades of one Hyperliquid wallet:
`0x77eeda199553e33b246e4b4666849b9ad0972902`

## What the wallet did (real fills, ET)
- 15,349 closes from Dec 8, 2:16 PM to Dec 17, 10:50 AM (8 days 20 hours)
- Every close had closed PnL above zero (smallest: +$0.004), sum +$1,169,307 before fees; fees $1,730
- Longs and shorts at the same time: NEAR long, ETH / WLD / SOL / ZEC shorts
- ZEC: 1,322 closes in 30 minutes (Dec 11, 9:59-10:29 AM ET), one every 1.36 seconds

| Market | Side closed | Closes | Closed PnL |
|---|---|---|---|
| ETH | short | 5,160 | +$604,297 |
| NEAR | long | 5,866 | +$330,398 |
| WLD | short | 2,039 | +$115,790 |
| SOL | short | 804 (46 min) | +$61,211 |
| ZEC | short | 1,322 (30 min) | +$57,212 |
| BTC | long | 157 | +$398 |
| XRP | long | 1 | +$0.43 |

## The rule Grok Bot rebuilt
```
slice = position / 400
sell a slice only if (price - entry) > 3 x fee     (shorts: entry - price)
next slice 1.4 s later, only if still in profit
price turns against you -> stop slicing and wait; never sell a slice below entry
long book and short book run separately
```

## Honest notes
- Closed PnL is before fees. The tiniest closes may be flat or slightly negative after fees.
- The wallet is not flat. Snapshot Dec 22, ~8 AM ET: 7 open positions, $4.43M notional, +$1.22M unrealized. Two are red: NEAR -$33,084, PUMP -$30,908. "All closes green" says nothing about these.
- This is the rule our bot rebuilt from the closes. We don't know the wallet's real code.
- "My first day: $100 -> $3,112.12" is a simulation (`scripts/slicer_sim.py`, seed 5521, 88 trades, 75 green, 13 red). Not real money, not a backtest.
- Not financial advice. Slicing does not remove risk: a position you refuse to close red can keep falling.

Start with [SETUP.md](SETUP.md).
