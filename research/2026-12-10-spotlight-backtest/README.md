# Spotlight backtest — 2026-12-10

Owner asked: look over tech and business names in the news, backtest charts that look like
today's, simulate outcomes, find a trade. Data: 8 years of daily bars (2019-01 to 2026-12-09)
for 49 large tech/consumer names and sector ETFs, pulled from the broker. Scripts in this
folder; they expect `db.pkl` (the bar cache, not committed) built from those pulls.

## 1. Chart-shape analogs (`analog.py`, `walk.py`) — no edge
- Method: the 50 nearest historical 30-day windows (volatility-normalized path, distance from
  the 50-EMA, 3-month trend, 52-week drawdown, today's move), falling-tape days only.
- Today's readings: z ≈ +2 on SNPS, NFLX, NOW, ORCL, MSFT (bullish); −2 on SMCI. With 49
  tests, a few |z|≈2 readings are expected by chance.
- Walk-forward check (1,500 random falling-tape dates 2022–2026, library restricted to data
  known at the time): IC +0.036 (5d), +0.025 (10d), −0.063 (20d). Bullish z>2 calls were up
  48% of the time at 10d. Only z<−2 had a weak effect (59% down at 10d, n=76).
- Verdict: chart-shape analogs do not predict. Not used for any trade.

## 2. News/earnings gap events (`events.py`) — a weak mean-reversion tendency
Events: open gap ≥ max(3%, 1σ) on ≥2x the 50-day volume; 1,400+ events.
Falling tape (QQQ under a declining 20-EMA), 10-day forward return, mean (share up):
- Gap down + follow-through (CIEN today): +2.0% (60%), 20d +5.2%. The persona's put entry
  (break of the gap-day low) was followed by +2.9% (66% up) — puts lost.
- Flush ≥15% (BIRK today): +8.6% (74%) — supports the −20% put ban.
- Gap up + fade (AVGO today): +3.0% (67%) — fading it with puts lost.
- Gap up + hold, stock under its 50-EMA: −3.5% (27% up), n=37 — the only bearish pattern.
Robustness: month-clustered t-stats 0.7–1.8 (none significant); the effect is concentrated in
2020; 2022 and 2025 were flat or negative. The universe is today's large caps (survivorship
bias toward rebounds).

## 3. Option simulation (`sim.py`)
Historical event outcomes rescaled to the candidate's volatility, priced with Black-Scholes at
the live IV, exit IV lowered for post-earnings crush, fills at mid ± a share of the spread.
- CIEN Jan 15 240/270 call spread (~$13.3 debit with slippage), exit day 20: median +64%,
  win 55%, 38% chance of losing more than half; control (random falling-tape days): median
  −24%. But CIEN's chain fails liquidity (OI 47–178, ~20% wide quotes, IV ~82%), which the
  persona cannot flex and a spread does not fix.
- LULU was simulated first by mistake as a gap-down-follow case; its actual pattern is a
  12/9 gap-down reversal followed by a failed day 2, so that run is discarded.

## Conclusion
No trade passes the persona today. The only data-supported direction for this week's
earnings losers is a counter-trend bounce, which the momentum persona does not trade and
whose evidence is not statistically significant. Logged as a hypothesis to track forward.
