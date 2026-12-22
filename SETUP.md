# SETUP

Give this to your Grok Bot:

1. Read every fill of `0x77eeda199553e33b246e4b4666849b9ad0972902` on Hyperliquid (`userFillsByTime`) and the open book (`clearinghouseState`).
2. Read each file in `agents/`. One seat = one market the wallet sliced.
3. Run the rule from README at the minimum size the exchange allows.
4. Keep two books: longs and shorts. Never net them.
5. Log every slice: time, market, side, size, price, PnL after fees.
6. Hard limits: max 2% of the account per position; if a position is 8% against entry, stop adding and tell me. Never close a slice below entry, but never pretend a red open position is green.
7. Report every morning: slices, green/red after fees, open positions and their unrealized PnL.
