# ICT/SMC Master

TradingView overlay written in Pine Script v6. Tracks sessions, higher-timeframe candles, fair value gaps, SMT divergence and sweep confirmations.

## Using the indicator

Copy [ICT_SMC_Master.pine](ICT_SMC_Master.pine) into TradingView’s Pine Editor, save it and select **Add to chart**.

## v0.8.9 verification

This revision tracks invalidated Swing and Mitigation SMT references separately per gap. Static checks passed. TradingView compilation and Bar Replay are pending.

- On OANDA:USDCHF at 5 minutes, check the 1-hour candle cluster, sweep lines and HTF Open.
- Enable **Inspect SMT pair in Data Window**. For automatic TVC:DXY pairing, check the highs at the displacement and tap bars. A time match of 0 indicates missing or carried-forward pair data.
- In replay, check that a first qualifying divergence can appear and that invalidated references stay hidden after a second invalidation.

See the [v0.8.8 handoff](ict-smc-project-handoff-v0-8-8.md) for the original requirements and roadmap.
