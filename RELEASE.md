# ICT/SMC Master v1.0.0

This release uses the v0.8.27b sweep rules. The v0.8.28 variant stays available separately.

- Breaker calculations now include the entire eligible pivot-to-sweep interval, up to 4,000 bars back. Older swings may produce different breaker boundaries.
- When X and PCH/PCL share a pivot, either marker can be displayed alone. Both enabled produce a single combined marker.
- PC CISD can still arm at a shared pivot when regular CISD is disabled or its directional open is unavailable.

Replace the entire Pine Editor contents with ICT_SMC_Master.pine. Save and add it to a standard candle chart. Check the HUD for v1.0.0. Recreate existing TradingView alerts so they use this version. Alerts and wick previews default off.

Local regression checks cover source conditions and synthetic data. TradingView compilation, chart replay, profiling, live alerts and client sign-off remain unverified. Use ACCEPTANCE.md before deployment. Retain the previous version for comparison.
