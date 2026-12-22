# ICT/SMC Master Indicator — Complete Project Handoff (v0.8.8)

Use this document alongside **`ICT_SMC_Master_v0.8.8.pine`** to continue development in ChatGPT without losing any architecture rules, trading logic, or visual conventions.

---

## 1. Core Engineering & Pine Script v6 Rules

* **Language**: TradingView Pine Script **v6** (`//@version=6`), `overlay=true`, `max_boxes_count=500`, `max_lines_count=500`, `max_labels_count=500`, `max_bars_back=5000`.
* **Zero Repainting**:
  * Always use `lookahead=barmerge.lookahead_off` on all `request.security()` calls.
  * Gate all state transitions, sweep detections, SMT triggers, and confirmations with `barstate.isconfirmed`.
* **Strict Bullish / Bearish Symmetry**: Every rule implemented for Bearish setups must be implemented symmetrically for Bullish setups.
* **Surgical Updates Only**: Preserve all existing inputs, styling, and unrelated modules when making changes. Never rewrite the entire indicator from scratch unnecessarily.
* **No Raw Code Dumps in Chat**: Deliver full updates cleanly as a complete `.pine` file.

---

## 2. Unified 6-Pair Timeframe Alignment

The indicator automatically maps each chart timeframe (LTF) to its paired Higher Timeframe (HTF):

| Chart TF (LTF) | Paired HTF |
| :--- | :--- |
| `1M` | `15M` |
| `5M` | `1H` |
| `15M` | `4H` |
| `1H` | `1D` |
| `4H` | `1W` |
| `1D` | `1M` |

---

## 3. Implemented Modules & Confirmed Trading Rules (Through v0.8.8)

### A. Sessions, Killzones & Opens

* **Killzones (`@joshuuu` engine)**: Forex (`asia`, `lokz`, `nykz`) and Indices (`asia`, `lokz`, `ny-am`, `ny-pm`), Midnight Open line, and Asia/CBDR/Flout/ONS ranges (hidden above 60m).
* **True Day Open (TDO)**: Solid line only (no redundant `TDO` text label).
* **HTF Open**: Captured live on `isNewHtfBar` directly from `array.last(htfCandles).o` and `array.last(htfCandles).startBar` (never lagged via `request.security(..., open, lookahead_off)`), plotted as a horizontal dotted line aligned to the current forming HTF candle.
* **Key Liquidity Levels**: `PDH/PDL`, `PWH/PWL`, optional `PSH/PSL`, and active `ERL` target line.

### B. Right-Margin HTF Candles

* Compact projected HTF candles plotted to the right of live price using exact live `HtfCandle` OHLC coordinates.
* Defaults: `Candle Width = 2` (centered wick at `lx + 1`), `Candle Spacing = 1` (tight cluster, pitch `3`), `Right-Margin Offset = 12`, `Max Candles = 4`.
* **Inter-Candle Sweep Lines**: Thin horizontal line (`i_showHtfSweep`, `i_htfSweepCol`) connecting a swept HTF candle's high/low wick across to the adjacent sweeping HTF candle.
* Optional FVG shading directly across the right-margin HTF candles.

### C. HTF Fair Value Gaps (FVG) & Lifecycle

* Tracks up to `3` active FVGs per direction (`i_maxFvgPerDir = 3`) with optional 50% midpoint and `FVG` label.
* **No IFVG visuals**.
* **Mitigation & ERL**: When price taps an active FVG, it transitions to `STATE_MITIGATED` (grey), locks its dealing-range `erlTarget`, and completes (`STATE_COMPLETED`) once `erlTarget` is hit.
* **Recent Confirmed FVG Archive**: Keeps the last `3` confirmed FVG confirmation bundles (`X`, `X (PCH/PCL)`, `CISD`, `PC CISD`, `BRK`) on chart (`i_maxConfHist = 3`).
* **Stale HTF FVG Invalidation**:
  1. Standard invalidation rule (`HTF Candle Close` default, plus `LTF Candle Close`, `Wick Through`, `Full Traversal`).
  2. **Same-Direction BOS / ERL Completion**: When a newer FVG in the same direction completes its ERL reaction, any older untouched FVGs from the prior leg (`oldZ.startBar < completedCutBar`) are invalidated and removed.
  3. **Opposing HTF MSS**: An untouched `STATE_ACTIVE` FVG is invalidated if a closed HTF candle breaks beyond a confirmed post-FVG 3-candle HTF structural swing in the opposite direction.

### D. SMT Divergence (Swing SMT vs. HTF Mitigation SMT)

* **Automatic Correlated Pair Mapping**: e.g., `EURUSD ↔ GBPUSD`, `XAUUSD ↔ XAGUSD`, `USDCHF/USDJPY/USDCAD → TVC:DXY`, `NAS100 → SP:SPX`, `BTC ↔ ETH`, `DXY ↔ EURUSD (inverse)`.
* **Swing SMT (`DIV`)**:
  * Defined as any SMT divergence formed between candles/swings inside the **3-candle FVG imbalance leg (`C2`, `C3`, `C4`)** and the FVG-tapping swing (`tapPeakBar`).
  * Priority order (with priority upgrading via `swgPriority`):
    1. `fvgC2` (displacement candle / chart `C3`)
    2. `fvgC1` (1st FVG candle / chart `C2`)
    3. `fvgC3` (3rd FVG candle / chart `C4`)
    4. Confirmed LTF structural swings (`ltfBslList` / `ltfSslList`) inside `imbStartBar..imbEndBar`.
  * Evaluates HTF-to-HTF, exact LTF bar-to-bar (with ±1 bar local tap-peak window via `mergeSmtExtreme`), and Tap-HTF vs. imbalance-bar checks.
  * Endpoints lock strictly to the true structural peak (`tapPeakBar` / `tapPeakPrice`) — never over-extending to lower subsequent candles.
* **HTF Mitigation SMT (`Mit SMT`)**:
  * Strictly HTF candles only (never LTF `[0]` vs `[1]`).
  * Only between post-imbalance-leg HTF candles (`prevC.id > z.fvgC3HtfId`, e.g., `C5 → C6/C7/C8`) where **both** candles have tapped into the FVG.
  * **Fallback only**: Displayed ONLY when no Swing SMT is active on that FVG (and cleared immediately if Swing SMT triggers later).
* **LTF-Only Visibility**: Both Swing SMT and Mitigation SMT lines/labels display only on LTF charts (`Show SMT Only on LTF <= __ Min`, default `"15"` → visible on `1M/5M/15M`, hidden on `1H/4H/1D`).
* **Dynamic SMT Invalidation**: On every subsequent bar, if **both** the primary instrument and correlation pair break the reference extreme (`primBroke and pairBroke`), immediately delete the SMT line/label AND all dependent confirmations (`X`, `X (PCH/PCL)`, `CISD`, `PC CISD`, `BRK`), and record the invalidated reference bar so it cannot reappear.

### E. FVG + SMT Gated Confirmations (`X`, `X (PCH/PCL)`, `CISD`, `PC CISD`, `BRK`)

* **Centralized Gate**: All five confirmation types display ONLY when **both** conditions hold: `FVG Approach AND (Valid Swing SMT OR Valid HTF Mitigation SMT)`.
* **Structural LTF Swing (`X`)**: Inside-bar-filtered structural swing detection (a swing high is confirmed only after a subsequent bar breaks below the swing bar's low; never marks inside bars). Dotted line with centered `X` label above.
* **HTF Previous Candle Sweep (`X (PCH)` / `X (PCL)`)**: Coexists with `X`. If `X` and `X (PCH/PCL)` share the exact same swing bar, they merge into a single `"X / X (PCH)"` or `"X / X (PCL)"` label.
* **CISD & PC CISD**: Dotted horizontal line starting strictly at the **exact Open price** of the candle that swept `X` (or `X (PCH/PCL)`), right-aligned label (`CISD` / `CISD (pch)` / `CISD (pcl)`).
* **Breaker Block (`BRK`)**: Pink shaded box spanning from `X / X(PCH)` High to `Low of Swing` (Bearish) or `High of Swing` to `X / X(PCL)` Low (Bullish), confirmed once price closes through the opposite swing extreme.

---

## 4. Current Open Verification Item

* Verify `v0.8.8` on **`OANDA:USDCHF` (`5M - 1H`, SMT pair `TVC:DXY`)**:
  * Confirm compact HTF candle cluster (`width=2`, `gap=1`), inter-candle HTF sweep lines, and `HTF Open` alignment.
  * Confirm whether the bearish Swing SMT from `~02:35 PM` (`C3` displacement high `~0.8714`) to `~05:40 PM` (FVG tap high `~0.8699`) plots; if not, inspect `TVC:DXY` highs on those exact `5M` bars to check correlation/feed alignment.

---

## 5. Pending Roadmap (Next Phases)

* **Phase 10 (`v0.9`)**: Confirmation Orchestrator (`FVG Tap → Sweep / SMT → CISD / PC CISD / BRK → Target`) + optional **SL/TP Risk Box** (grey SL / light-blue TP, supporting ERL TP or fixed R:R such as `2R`).
* **Phase 11 (Bias Engine)**: **Permanently skipped** per user preference.
* **Phase 12 (`v0.9.5`)**: Non-repainting confirmed-bar `alert()` and `alertcondition()` triggers.
* **Phase 13 (`v1.0`)**: Final optimization, object/array audit across all 6 aligned TF pairs, and TradingView Bar Replay zero-repainting verification.