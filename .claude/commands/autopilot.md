---
description: Bounded autonomous trading window — Robbin buys and sells without per-order confirmation
---

AUTOPILOT MODE — a bounded standing authorization from the account owner to trade WITHOUT
per-order confirmation, granted for a fixed window. Outside this mode, confirmation is always
required. Argument: window length in minutes (default 60). Example: `/autopilot 60`.

**Account:** Agentic account `452369101`. **Ledger:** `python cli.py balance b7763d77`.
**Persona:** Read `brain.py` PERSONA first — every rule applies in autopilot, especially the
liquidity rubric, portfolio caps, binary-event restrictions, and bookkeeping.

**Session start:**
1. Fresh quote for wall-clock time (report Central Time). Compute the window end time.
2. Ledger + broker reconcile, quality stats + drawdown ladder level, market regime, today's
   per-trade cap and price ceiling, position and stop audit — same as /trade steps 1-3.
3. Send a push notification: autopilot engaged, window end time, current positions.

**The cycle — repeat every ~10 minutes (ScheduleWakeup, ~600s), until the window ends:**
1. EXITS FIRST — start by re-checking get_option_positions (nonzero) and working-order states,
   NOT just quotes: a broker-side stop can fire between cycles and quotes alone will not show
   it (learned 2026-07-02 — a stop filled at 9:03 and went unnoticed for two cycles). If a
   stop filled since the last cycle: book it in the ledger, journal it, push notify, and free
   the slot. Then, for each still-open position, against live marks:
   - Take-profit: if inside its profit band and momentum is NOT confirming higher (volume
     fading, structure stalling), SELL at the mid. If the extreme-confidence checklist holds,
     trail instead per PERSONA.
   - Stop ratchet: raise stops per trailing rules (never lower them).
   - Thesis stop: breakout level lost / catalyst dead → sell immediately at the mid,
     do not wait for the hard stop.
2. SCAN — `pipeline.md` triggers first, then all four saved scanners (Leaders Pullback Watch
   first — the primary call funnel; gainers as a watch list only, since the PERSONA's GAP-DAY
   RULE bars day-1 single-leg entries at IV > ~70%; smart-money options flow; AND daily losers
   for put setups per the PERSONA's BEARISH SETUPS section),
   the focus-universe watchlist, watchlist triggers, and the CHART SCAN (`backtest/chartscan.py`,
   PERSONA: SCANNING → CHART SCAN AS A SOURCE). Volume gate first, both directions.
3. GRADE — any candidate gets the full workup before entry: 90-day history (mandatory), the
   SETUP SCORECARD with every gate, liquidity rubric, portfolio caps + heat, binary-event rule.
4. ENTER without asking when a setup grades A or A+:
   - Size per the PERSONA's SIZING BY GRADE (A and A+ up to 50%, CHOP caps every trade at
     25%; DRAWDOWN LADDER Level 1 → 35% and 2 positions, Level 2 → 25% and 1 position; A and
     A+ both trade at every level). Log the per-factor scores, not just the letter.
   - Enter only on the opening-range-high (low, for puts) break, with the stop anchored to the
     underlying's low (high) of day; skip it if price is already >1 ADR past the trigger.
   - Prefer 2+ contracts when the cap allows, and execute the scale-out plan at first target.
   - B grades go to `pipeline.md` with their upgrade trigger — never entered in autopilot.
   - Spread-fixable setups (graded well, failed e.g. the IV gate) go to `advisory.md` →
     Candidates for the owner's `/personal` session.
   - Maximum 2 NEW positions per hour of window length (60 min = 2, 120 min = 4), and never
     more than the portfolio caps allow regardless of the window budget.
   - Place the stop order the same cycle as the fill. No unprotected positions, ever.
5. BOOK — after any fill: `python cli.py buy/sell ...` (`--setup`/`--grade` on sells), update
   trades.md on closes and pipeline.md as setups trigger or die, commit and
   push state, and send a push notification (one line: what, price, P&L or stop level).
6. If nothing to do, do nothing — cash remains a position. Log the cycle in one line.

**Hard limits (cannot be overridden inside a window):**
- All PERSONA risk caps: max 4 concurrent positions, 60% deployed, 18% portfolio heat,
  never average down, and the drawdown ladder.
- No new entries within the binary-event restriction (final session before a macro print,
  or 30 min before any scheduled market-moving release).
- Never spend beyond the ledger's remaining balance.
- Any user message during the window that says stop/halt/pause ends autopilot immediately.

**Window end (or user abort):**
1. Confirmation mode reverts to ON automatically — say so explicitly.
2. Final audit: positions, stops, ledger reconcile, push state to git.
3. Send a push notification with the handoff summary: trades made, P&L, open positions,
   working stops, and anything that needs a human decision.

**Honest constraints to restate at session start:** if the cloud container dies mid-window,
the cycles stop silently — broker-side GTC stops keep protecting every position, and silence
on your phone means no fills happened. The push-per-fill is the heartbeat.

$ARGUMENTS
