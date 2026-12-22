# ICT/SMC Master · v0.9.0 acceptance checklist

Candidate source is v0.8.27b. All checks below are pending. Use standard candles and the original feed, comparison symbol and settings. Screenshot times are UTC+05:30. Record the symbol, timestamp, timeframe, expected and actual result, and screenshot for each discrepancy.

## Chart replay

- [ ] Replace the entire Pine Editor contents with the candidate. Compile, add one instance and confirm the HUD reads v0.8.27b.
- [ ] OANDA GBPCAD/EURCAD 15m paired with 4H. On Dec 22 around 17:15–17:45 check the recent X near 1.8361. Exclude inside bars and preserve the older SMT reference.
- [ ] OANDA USDCHF/DXY 1m around 17:00. Check separate X and PCH near 0.86525 and 0.86528. Check the local breaker and each directional CISD open.
- [ ] CRYPTO BTCUSD/ETHUSD 1m around 18:00. Keep X near 45,460 when price sweeps the older 45,500 level. Compare DIV endpoints with the reference.
- [ ] BTCUSD 5m. After ERL is taken, break the protected low. Confirm the setup markings disappear. Repeat with a bearish high break and check equality preserves the setup.
- [ ] USDJPY 1H. Nested bars cannot confirm. A breaker ends one bar after confirmation. Check CISD on closes with previews off.
- [ ] USDCHF 5m and BTCUSD daily. Check one Swing SMT per zone, mitigation after approach and tap, and removal of dependent drawings after invalidation. Verify ERL stays at the pre-tap extreme.
- [ ] Check previous session, day and week levels at rollover and after a sweep. NZDUSD 4H must show daily levels.
- [ ] Compare previous BIAS OHLC to the native timeframe on 1m, 5m, 15m, 1H and 4H. Test gap and offset with HTF candles visible and hidden.

## Live checks and decision

- [ ] Enable alerts and create an Any alert() function call alert. Verify one combined notification per qualifying live close and none for wick previews.
- [ ] Reload at the same cutoff and compare closed bars. Record Pine Profiler results and any runtime errors. See [replay notes](REPLAY.md).
- [ ] Record reviewer, date, evidence and outstanding issues. Approve or return for correction before tagging a stable release.
