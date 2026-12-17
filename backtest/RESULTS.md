# Backtest results — 2026-12-17 (first run)

**Data:** daily bars, 2021-01-04 → 2026-12-16, 46 liquid names (16 ETFs + 30 stocks), ~64,000 bars, from Robinhood `get_equity_historicals`. Survivorship bias: today's names only.

**Engine:** `python backtest/backtest.py [--stop ADR] [--target R] [--lookback N] [--vol X] [--days N]`.
- Breakdown put / breakout call setups.
- EXTENSION ≤2 ADR gate applied.
- Stop on a daily close beyond entry ± stop·ADR. Target touched intraday. Time stop.
- Results are in R of the underlying, before option costs (spread, theta, IV).

## Headline: the bare breakout/breakdown has ~no edge on daily data
| Variant (no volume filter) | Puts | Calls |
|---|---|---|
| 0.5-ADR stop, 2R target | n=2597, **−0.01R** | n=3313, **+0.05R** |
| 1.0-ADR stop, 1.5R target | n=2046, −0.03R | n=2551, +0.07R |
| 20-day breakout | −0.01R | +0.05R |

Adding "day volume ≥1.2x average" lifts results to +0.3–0.4R. That filter uses the full day's volume (lookahead), so the lift is **not trustworthy**. Live, only the intraday pace is known.

**Conclusion:** any real edge must come from what daily bars can't see:
- volume pace early in the session,
- catalyst,
- relative strength,
- setup quality.

A plain "new low under the EMAs" put is a coin flip before costs. After option costs it loses.

## Chart checks (owner directive 2026-12-17) — verdicts
| Check | Evidence (no-lookahead runs) | Verdict |
|---|---|---|
| RSI: no put < 35 | RSI<35 puts: −0.10 to −0.34R vs ~0.0R otherwise; holds in every variant. RSI 30-35 −0.10/−0.16R, <30 −0.28/−0.12R; even 35-40 is weak | **KEEP** (strongest finding) |
| RSI: no call > 75 | n≈55-60, mixed (+0.05 / −0.08R) | keep as a soft flag; not proven |
| Run length (5th+ day) | no consistent effect; with the volume filter, 5th+ day entries did *better* | **DROP as a gate** (informational only) |
| Stop must clear the broken level by 0.3 ADR | no edge; "fail" bucket often slightly better | **DROP as a gate** (placement guidance only) |
| Market context: no put near index support | mixed / reversed without the volume filter | **DROP for puts** |
| Market context: no call into index resistance | −0.08/−0.04R near resistance vs +0.10R otherwise, consistent | **KEEP for calls** |
| (existing) QQQ regime | calls in RISK-OFF (QQQ under 10+20 EMA): −0.10/−0.06R vs +0.06/+0.08R in RISK-ON | supports the existing regime rule |

**Stops:** with a stop on the daily close at 0.5 ADR, the average loss was ~1.9R. The close overshoots the planned stop by ~1.4R on average. The live 30-min close overshoots less (COIN #15: 1.3R), but sizing should assume about **1.3–1.5R realized per stopped trade** for spreads.

## Next steps (not done yet)
1. **Intraday volume pace:** use 5-min bars to model the opening-range trigger and the first-hour volume pace without lookahead. 5-min data is capped at ~12 weeks per call, so pull in pieces.
2. **Relative strength filter:** stock vs QQQ over 20/60 days. RS is the scorecard factor most likely to carry the edge.
3. **Leaders-pullback calls** (the primary call funnel) and the gap/EP rules.
4. **Option costs:** a spread-cost and theta haircut per trade.
