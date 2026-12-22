# ICT/SMC Master

Current baseline is **v0.8.27b**. See the [v0.9.0 acceptance checklist](ACCEPTANCE.md). The separate v0.8.28 variant is preserved by tag.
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

## v0.8.20 setup dashboard

Enable **Settings → Inputs → Diagnostics → Show setup dashboard**. The bottom-right panel is off by default. Auto includes both directions. Rank 1 shows the most recently tapped remaining zone, followed by older taps, then untapped zones by newest start. Ranks can change as zones update.

The setup row reports the current confirmation gate. The SMT row shows stored validity before that gate. Pair status describes the current bar only. Last event covers both directions and reports the most recently processed SMT invalidation, FVG invalidation or ERL hit. Numbers after @ are chart bar indices. No line means the sweep bar is known but no separate line is available.

For replay, compare USDJPY 1H with the panel off and on. Check the PC CISD open against the marked sweep, then step through an inside bar and a breakout. Change direction and try an unavailable rank to check that previous values clear. Confirm drawings match with the panel disabled.

## v0.8.21 SMT feed validation

Only paired candles with matching opening times and both high and low available contribute new pair prices. The primary chart still tracks sweeps during gaps. Existing divergence retains its normal invalidation rules. The adjacent-bar tolerance still uses genuine neighboring observations.

Replay a session gap on USDCHF/DXY with Diagnostics enabled. During a time mismatch or missing candle, the pair plots should be empty and no new SMT should form. After synchronization, check that a complementary break of the reference clears the old divergence and dependent confirmations. Repeat for BTCUSD/ETHUSD on daily bars.

## v0.8.22 liquidity and inside bars

The X pivot length now counts closed independent candles. Until that many are available, no pivot is seeded. Equal boundaries remain inside the mother range. A delayed SMT reads the sweep at its own peak within the current HTF candle. A directional cluster breakout can retain the mother's X and delivery open. The breakout sets the breaker scan endpoint even when divergence appears later.

Replay USDCHF 1H to check that an internal sweep cannot replace the protected low. For USDJPY 1H, verify nested candles produce no X, CISD or breaker confirmation and that a qualifying breakout retains the mother sweep. Repeat with highs for a bearish setup.

## v0.8.23 protected wick cleanup

Taking ERL preserves recent confirmations subject to the history limit. A later wick below the bullish protected low or above the bearish protected high removes that setup's SMT, sweep labels and lines, CISDs and breaker. Equality preserves the setup. A break on the ERL candle also prevents archiving the broken setup.

Replay BTCUSD 5m with 1H pairing. After ERL is taken, advance to the first wick under the marked setup low. Verify both the sweep and confirmation drawings disappear while unrelated session levels remain.

## v0.8.24 FVG and ERL lifecycle

A tap requires the candle range to overlap the gap, including an exact boundary touch. The first confirmed tap freezes the earlier range extreme and its origin. A wide tap cannot move or collect that target on the same candle because OHLC data cannot establish the order. A later confirmed candle must strictly exceed the target. Invalidation takes priority over completion. Full Traversal evaluates the previous HTF close before recording a new tap. Diagnostics show the tracking or locked price and origin bar.

## v0.8.25 BIAS alignment

Chart → HTF → BIAS follows 1m → 15m → 1H, 5m → 1H → 4H, 15m → 4H → 1D, 1H → 1D → 1W and 4H → 1W → 1Mo. Daily charts retain monthly HTF without BIAS.

The previous BIAS candle uses confirmed feed prices. The live candle updates from chart bars and shows “partial” if chart history starts mid-period. Hide HTF candles to show BIAS alone at the base margin plus the BIAS offset. Replay across a rollover to check the closed candle against the native chart.

## v0.8.26 confirmation alerts

In Settings → Inputs → Confirmation alerts, enable the events you want. Create a TradingView alert on the indicator using **Any alert() function call**. Recreate it after changing inputs or versions because TradingView saves a snapshot.

All six switches default off. New events share one live candle-close notification. Matching direction, event text and price appear once per bar across zones. SMT follows the visible divergence gate. Sweep alerts follow qualifying sweeps even when marker display is hidden. CISD and breaker alerts require their corresponding confirmation logic to be enabled. Wick-only CISD previews do not alert. Historical bars do not send notifications.

## v0.8.27 confirmation display and performance

CISD and PC CISD now default to confirmed closes. Wick previews are optional. Mitigation drawings reuse handles and swing scans stop before ineligible history. See the [replay checklist](REPLAY.md).
