# ICT/SMC Master

A Pine Script v6 overlay for TradingView. It tracks higher-timeframe fair value gaps, compares two instruments for SMT divergence, and marks liquidity sweeps and confirmations on the chart. It does not place orders or calculate entries, exits, stops or profit targets.

[**v1.0.0 release**](https://github.com/abinai9130/ict-smc-master/releases/tag/v1.0.0) · [Pine source](ICT_SMC_Master.pine) · [Release notes](RELEASE.md) · [Replay guide](REPLAY.md)

## Add it to TradingView

1. Open the [v1.0.0 script](https://github.com/abinai9130/ict-smc-master/blob/v1.0.0/ICT_SMC_Master.pine) and copy the raw file.
2. Open a standard candlestick chart in TradingView. In Pine Editor, create a blank indicator and replace the entire template with the copied script. Leaving the template in place creates a duplicate indicator declaration.
3. Save and select **Add to chart**. Check the version and comparison symbol in the upper-right corner.
4. In **Settings → Inputs**, leave **SMT visibility** on **Paired LTF** for the chart intervals below. Automatic pair detection is on by default. If the displayed comparison symbol is wrong, turn it off and choose the symbol and correlation manually.

## Timeframe pairs

The chart interval determines the higher timeframe (HTF). The two BIAS candles show the previous and current periods for additional context.

| Chart | HTF | BIAS |
|---|---|---|
| 1 minute | 15 minutes | 1 hour |
| 5 minutes | 1 hour | 4 hours |
| 15 minutes | 4 hours | Daily |
| 1 hour | Daily | Weekly |
| 4 hours | Weekly | Monthly |
| Daily | Monthly | Off |

If the right-side candles overlap the chart, increase the chart’s right margin. Use **Gap after HTF candles** and **BIAS right offset** to position the groups independently. A partial BIAS label means the available chart history starts mid-period.

## Read the chart

| Marking | Meaning |
|---|---|
| FVG | A fair value gap. The first confirmed overlap locks the pre-tap range extreme as external range liquidity (ERL). |
| DIV / Mit SMT | Swing divergence or mitigation divergence against the comparison symbol. Swing divergence takes priority for the same gap. |
| X | The most recent eligible liquidity pivot swept during the move into the setup extreme. Inside bars cannot supply an independent sweep. |
| X (PCH) / X (PCL) | Sweep of the previous HTF candle’s high or low. A shared pivot can display a combined marker. |
| CISD | Change in state of delivery. A close through the selected candle open confirms it. Optional wick previews do not trigger confirmation alerts. |
| BRK | A confirmed breaker. The box ends one chart bar beyond confirmation. |
| PDH/PDL, PWH/PWL, PSH/PSL | Previous day, week and session highs and lows. Swept lines stop extending and are replaced at rollover. |

**Why a marking can disappear.** If price breaks the protected low of a bullish setup or the protected high of a bearish setup, the script removes its confirmations even after ERL was taken. An equal touch leaves the setup intact. A divergence line can also point back to an earlier pivot than the bar where the signal became known.

## Troubleshoot missing confirmations

Enable **Settings → Inputs → Diagnostics → Show setup dashboard**. Start with **Auto** and **Zone rank 1**. Tapped gaps appear first, ordered by most recent tap. Change direction or rank to inspect another gap.

- **Missing or mismatched pair data** means the current comparison candle cannot contribute new prices. Check trading sessions and symbol availability.
- **No eligible SMT at peak** means the setup lacks visible, valid divergence at its extreme. Check the SMT visibility filter and the selected gap.
- **Inside bar** means confirmation checks pause until price leaves the mother candle’s range.

## Enable live alerts

Under **Confirmation alerts**, enable any combination of Swing SMT, Mitigation SMT, liquidity sweeps, CISD, PCH/PCL CISD and breaker confirmations. All six default to off.

Create a TradingView alert for the indicator and choose **Any alert() function call**. New events share one message per live candle close. Identical events at the same price and direction are combined. Recreate alerts after changing the script or inputs because TradingView saves a snapshot.

## Verification

Run `python3 check_release.py` from the repository root for source and synthetic range checks. These checks do not compile Pine Script. TradingView compilation, chart replay, live notifications, profiling and client acceptance remain unverified. Use the [acceptance checklist](ACCEPTANCE.md) to record results.
