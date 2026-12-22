# ICT/SMC Master

TradingView overlay written in Pine Script v6. Tracks sessions, higher-timeframe candles, fair value gaps, SMT divergence and sweep confirmations.

## Using the indicator

Copy [ICT_SMC_Master.pine](ICT_SMC_Master.pine) into TradingView’s Pine Editor, save it and select **Add to chart**.

## v0.8.11 — Daily chart and ERL

Select **Paired LTF** under SMT visibility to include all six supported chart intervals, including daily charts paired with monthly candles. A saved 15-minute cap still hides daily signals.

Each mitigated FVG has its own ERL. Track the extreme from the displacement candle through the tap, preserving the first wick on ties. In daily BTCUSD replay check that the November low survives a higher December low and that the January tap locks the target. Compare ETHUSD highs before expecting DIV. Verify removal on a confirmed sweep or zone invalidation.

## v0.8.10 — SMT rules

One Swing SMT line per gap, with C3 preferred over C2 and then C4. Mitigation SMT is a fallback. Starting at C5, the earlier HTF candle may approach or touch the gap. The later HTF candle must touch it. Both require a valid divergence between the instruments for a signal.

The earlier candle qualifies if any chart bar reaches the gap with its own FVG Approach Buffer (default 0.5 × ATR). Zero restores touch-only behavior. The line uses actual price extremes. This supersedes the original handoff's two-touch rule.

## v0.8.9 verification

This revision tracks invalidated Swing and Mitigation SMT references separately per gap. Static checks passed. TradingView compilation and Bar Replay are pending.

- On OANDA:USDCHF at 5 minutes, check the 1-hour candle cluster, sweep lines and HTF Open.
- Enable **Inspect SMT pair in Data Window**. For automatic TVC:DXY pairing, check the highs at the displacement and tap bars. A time match of 0 indicates missing or carried-forward pair data.
- In replay, check that a first qualifying divergence can appear and that invalidated references stay hidden after a second invalidation.

See the [v0.8.8 handoff](ict-smc-project-handoff-v0-8-8.md) for the original requirements and roadmap.
