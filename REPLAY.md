# v0.8.27 replay and repainting audit

Use the same symbols, timeframes, sessions, settings and history for each comparison. These checks still need TradingView.

1. On USDJPY 1H, step through an eligible X or PCL sweep. A wick through the open followed by a close back inside should leave no CISD by default. A qualifying close should draw the line at the original open. Check the mirrored PCH case.
2. Enable **Preview CISD on wick crosses** and show labels. Repeat the wick test. The preview label should change to a confirmed label on a qualifying close. Verify on a live alert that previews alone never notify.
3. On USDCHF 1H, confirm nested candles cannot confirm a breaker. Compare Swing and Mitigation SMT endpoints with v0.8.26 at identical replay stops, including a DXY session gap.
4. On BTCUSD 5m, advance through ERL completion and the protected low break. Archived drawings should disappear on the break. Check the inverse high break too.
5. Compare closed bars after a reload at the same cutoff. Check the previous BIAS candle against its native timeframe. Use Pine Profiler on both versions over the same history to compare runtime.

## What can change

The active HTF and BIAS candles, session levels and optional wick previews update live. The previous BIAS request uses prior OHLC and only the known current open. Pair data uses lookahead off and timestamp matching. Feed revisions remain possible. SMT can be recognized after the original pivot and drawn back to that pivot. The drawing origin is not the notification time. A later invalidation deliberately removes earlier markings. No claim of zero repainting or measured speedup is made.

## v0.8.28 one-minute sweeps

Use a 15m pairing and the chart timezone UTC+05:30. Compare the December 22 reference screenshots.

- USDCHF around 17:00. Check the local X near 0.86525 and the separate PCH near 0.86528. Verify the breaker starts at the local pivot, with the lower edge near 0.86506. Compare each CISD to its own sweep open after the confirming close.
- BTCUSD around 18:00. Check X near 45,460, with no older X near 45,500 replacing it. Check the lower breaker edge around 45,410 and unchanged SMT endpoints.
- Mirror on a low sweep. An independent pullback ends the push. Inside bars do not. PCH/PCL events expire at the next HTF boundary. Existing setup invalidation still uses the final peak.
