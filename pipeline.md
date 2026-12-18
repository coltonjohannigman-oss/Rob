# Robbin Trade Pipeline

Setups in formation — B grades and not-yet-triggered A setups. Checked at the start of every
session BEFORE scanning for new names. A triggered entry is re-scored live and trades only if
it now grades A or A+. Drop entries after 10 sessions or on invalidation. Every trigger gets a
Robinhood price alert.

Format: **Ticker | direction | setup | score (V/S/C/RS/R = total) | ADR | prior move | trigger (range high/low + volume) | invalidation | candidate contract | added**

---

## Weekly prep — 2026-09-27 (Sun), for the week of Sep 28 – Oct 2

- **Regime: RISK-ON** — QQQ 744.50 > 10-EMA 732.28 > 20-EMA 725.13 (both rising); SPY 771.35 >
  rising 20-EMA 765.83, ~0.8% under its 8/13 high. Caveats: leadership is narrow (IWM 281.97 is
  below declining 10/20-EMAs), and the 10-yr Treasury touched 5.23% (highest since 2007).
- **Event calendar:** Tue 9/29 CCL (am); Wed 9/30 GDP 3rd est (8:30 ET), **MU earnings after the
  close** (drives every AI-hardware name, SMCI included); Thu 10/1 NKE (pm), ACN (am);
  **Fri 10/2 September jobs report (8:30 ET)** → Thursday is the final session before a macro
  print: no new entries unless exceptional AND at the reduced size (15%). Government funding is
  settled through Dec 11 (no shutdown risk). Trump–Xi summit (9/23–25) ended with no trade deal.
- **Official trades (Tip Ranks, STOCK Act — lag up to 45 days, not a signal on its own):** Rep.
  Pelosi bought BE and INTC shares + calls Jul 23–28 (disclosed 8/24); both are now leaders.
  No congressional SMCI trades disclosed. Rep. Cisneros small PLTR buy 7/16.
- **Focus universe (RS leaders, ADR ≥ ~4%):** DELL, AMD, CRWD, INTC, SMCI, BE, NET, PLTR, HOOD,
  ANET, NVDA (ADR 2.4% — below standard), MU (earnings 9/30), ALAB, NBIS, LITE, CLS.
  Laggards / put-watch (counter-regime, A max): APP, ORCL, OKLO, SMR, UEC, MP.
- **Budget constraint:** only SMCI (and GME) among the leaders has options Robbin can afford
  under the 30% cap; everything else is a personal-account spread candidate (advisory.md).

## Persona review — 2026-11-10 (no market session run; nothing below was re-scored live)

- The drawdown brake that every entry below cites ("A+ only, 15% = $142") was switched on by a
  stats bug and no longer exists. `python cli.py stats` now prints **DRAWDOWN LADDER: level 1**
  (2 straight losses: XPEV, PENG) → every trade capped at 20%, at most 2 open positions, **A and
  A+ both trade**. Level 1 is 35% after the owner's 11/10 raise of the ceiling to 50%, so on
  the $904.56 broker cash that is ~$317 per trade → price ceiling roughly $63 for stocks,
  $127 for ETFs.
- Regime at the 11/9 close: still RISK-OFF by the EMAs (QQQ $679.35 under a declining 10-EMA
  $684.3 and 20-EMA $699.1; SPY $752.69 under $753.3 / $759.0). Rally attempt: low $647.05 on
  11/5, so 11/6 = day 1, 11/9 = day 2 (+3.5%, but on lower volume than 11/6). A follow-through
  day is possible from day 4 (11/11) — see PERSONA: MARKET REGIME → TURNS.
- Next session: re-score NU and PBR under the post-gap-flag amendment (PBR's flag already broke
  on 11/2 and the move is 5 sessions old, so check DON'T CHASE and the PBR/NU earnings dates
  before anything), rebuild the focus list under the price ceiling with the ETF sleeve, and
  drop CCI / TENB unless they re-base.

## Pass audit

One line per candidate that scored 7+ but was blocked by a gate, and per pipeline entry that aged
out. Outcome is filled in 10 sessions later. Tally by gate every 20 lines (PERSONA: PASS AUDIT).

Format: **date | ticker | dir | score | blocking gate | price that day | outcome (date, price, verdict)**

- 10/26 | PBR | put | 8 | extension limit; low ADR read as "A+ only"; brake | $22.50 | 11/9 $18.35 (-18%), never bounced to the EMA — MISSED
- 10/26 | NU | put | 8 | -20% flush / IV day 1, then extension limit; brake | $12.59 | 11/9 $12.36, low $11.21 on 11/5 — NEUTRAL
- 10/27 | XYL | put | 8 | extension limit; low ADR; chain liquidity | $92.86 | 11/9 $99.26 (+7%; +13% from the 10/28 close) — GATE RIGHT
- 10/27 | BA | put | 9 | extension limit; DON'T CHASE; price | $168.18 | 11/9 $172.38, range $165-179 — GATE RIGHT
- 10/23 | CCI | call | 5-6 | counter-regime; brake | $85.97 | broke the $91.45 trigger 11/4, 11/9 $87.83 — GATE RIGHT
- 10/29 | TENB | call | 7-8 | gap-day rule; extension limit; regime | $51.78 | 11/9 $43.67 (-16%) — GATE RIGHT
- 12/15 | IWM | put | 7 | reward:risk 0.9x (target 11/20 low too close); extension at limit | $258.75 | (due 12/30)
- 12/15 | COIN | put | 7 | EXTENSION 2.08 ADR under the 10-EMA | $89.10 | (due 12/30)
- 10/23 | GMAB | call | 6 | counter-regime; brake; gap-day rule | $43.79 | 10/28 $57.29 (+31%), 11/9 $55.80 — MISSED (B grade; a 2-session flag in RISK-OFF)
- 11/11 | ZETA | call | 9 | DON'T CHASE (>1 ADR past $35.35); extension ~2 ADR over the 10-EMA; price over the level-2 cap | $37.90 | 12/10 $34.33 (-9%; flag failed, 12/3 high $38.65) — GATE RIGHT
- 11/11 | REZI | call | 7 | options liquidity: Dec 18 $22.5C OI 2, $20C OI 22; also 3 ADR above its low of day | $22.16 | 12/10 $21.09 (-5%) — GATE RIGHT
- 11/13 | EEM | put | 7 | DON'T CHASE (1.5 ADR through $61.67); Dec 18 $60P spread 28% | $60.38 | low $53.65 by 11/20 (-11%), 12/10 $57.77 — MISSED
- 12/11 | XLE | put | 7 | extension limit (2.4 ADR under the 10-EMA on a -3% oil gap) | $59.86 pre-mkt | outcome due 12/28
- 12/11 | GME | put | 8 | extension limit (5.6 ADR under the 10-EMA, earnings gap day 1) | $21.26 pre-mkt | outcome due 12/28
- 11/13 | SLV | put | 7 | extension limit (2.7 ADR under the 10-EMA) after the 11/10 stop-out | $44.41 | low $34.48 (-22%), 12/10 $40.13 — MISSED
- Tally after 11 lines: extension limit 7 → 3 missed (PBR, SLV, + GMAB via counter-regime), 1 neutral, 3 right; DON'T CHASE 2 →
  1 missed (EEM), 1 right (ZETA); liquidity 1 right (REZI). Below the 20-line tally point; the extension limit is the gate to watch.
- Tally so far (7): extension limit blocked 5 → 1 missed, 1 neutral, 3 right. Counter-regime blocked 3 → 1 missed, 2 right.

## Active

### Session 2026-12-16 (Wed, 7:39 AM CT, pre-open) — regime RISK-OFF (12/15 close: QQQ $626.5 under a declining 10-EMA $642.2 / 20-EMA $651.1; SPY $688.6 under $711.1 / $721.1). 12/15 was a DISTRIBUTION DAY: SPY −1.3% on 75.8M vs 51.8M, QQQ −0.8% on 42.9M vs 39.0M. IWM $256.57 held the 11/20 low $256.32 (low $256.40), a possible double bottom. Pre-market QQQ +1.4%, SMH +3.7%, XLK +2.0%; metals −2% (SLV $37.74, GLD −2.0%, GDX −2.7%). Ladder LEVEL 2 → cap 25% x $3,776 = $944, ONE position; 1R budget ~$283 (cap x 30%, RISK-BASED SIZING 2026-12-15); ceiling ~$189 stocks / ~$378 ETFs
- Ledger $3,776.18 vs broker $3,775.65 ($0.53 = fees). No positions, no orders. Stats: 14 closed (matches trades.md), PF 1.81, last-10 PF 1.44.
- Plans for the open (volume read after ~15 min; pre-market volume is meaningless):
  - **SLV put (re-entry), first choice.** 12/15 was the weak bounce: +2.2% on 17.6M (0.68x average) to $39.17, stalling under the declining 10-EMA $39.64. Gapping −2.2% pre-market.
    - TRIGGER: a break of the 5-min ORL after the open, with volume above 12/15's pace.
    - STOP: today's high of day if ≥0.5 ADR ($0.59) away; otherwise the gap-fill level $38.58 (12/15 close). Must be ≤1 ADR. Spreads exit on a 30-min close.
    - DON'T CHASE: the 12/15 low $38.30 → $37.74 is 0.48 ADR.
    - TARGET: $34.48.
    - CONTRACT: Jan 15 $39/$35P (~$1.65 est.; IV ~50%) x5 (~$825). Est. 1R ≈ $140 at the $38.58 stop, inside the $283 budget.
  - **COIN put, second choice.** The 10-EMA fell to $98.79, so at $88.84 pre-market it is now 1.79 ADR (EXTENSION passes; it was 2.08).
    - TRIGGER: a break of the 12/15 low $88.85 / 5-min ORL on volume.
    - STOP: high of day if ≥0.5 ADR; otherwise the 12/15 high $94.40 (1.0 ADR, at the limit).
    - CONTRACT: Jan 15 $90/$80P spread (IV ~80%).
    - Only one position at Level 2, so this goes only if SLV does not trigger.
  - **XLK / SMH:** pre-market gap up into the declining 10-EMA (XLK $155.1 vs $157.1; SMH $424.7 vs $427.2). A rejection there is a put setup for later in the day or tomorrow, not at the open.
  - **IWM:** the 11/20 low held. No deeper support in the 90-day chart, so R:R still has no measurable target. Watch only.
- Paper bounce: BIRK/SYM day-5 marks are due 12/17.
- **OWNER PRE-APPROVAL (7:45 AM CT, "get them a bit cheaper"):** buy 5 SLV Jan 15 $39/$35 put debit spreads (long ce65f5b4…, short 21899423…).
  - Limit at the net mid, HARD CAP $1.65 (max $825).
  - Execute only if ALL hold after 8:45 CT:
    - (1) the 5-min ORL breaks;
    - (2) volume is above 12/15's same-window pace;
    - (3) SLV has not reclaimed $38.58 first;
    - (4) DON'T CHASE ≤1 ADR from the 12/15 low $38.30.
  - If the mid is above $1.65, do not chase: report back.
- **8:40–8:59 CT:** SLV ORL broke ($37.85) but volume 0.76x and mid ~$1.70 > $1.65 cap → NOT executed. COIN broke ORL $87.78 on ~1.5x pace → owner approved; **FILLED 8:46 CT: 2x Jan 15 $90/$80P @ $4.40 ($880)**. TP1 6b22a761 close 1 @ $6.60 GTC placed 8:59. Stop: COIN 30-min close > $91.60 (alert b9f94160). Level 2 = one position: SLV pre-approval superseded (execute trigger deleted). At 8:59 COIN $87.62, net mid ~$4.53.
- **9:31 CT check:** COIN 30-min closes $87.59 (8:30 bar, high $89.29) and $87.21 (9:00 bar) — well under the $91.60 stop. Net mid $4.525 (+3%). TP1 6b22a761 working.
  - Tape: SPY $690.95 (+0.3%), QQQ $633.55 (+1.1%), SMH $426.8 (+4.2%, back at its declining 10-EMA ~$427), XLK $154.7 (under 10-EMA $157.1), IWM $256.18 (−0.2%, sitting on the 11/20 low), RSP flat, VIX 24.78. Regime still RISK-OFF; the semis bounce into the 10-EMA is narrow (IWM/RSP not joining).
  - Crypto complex confirming COIN: MSTR −6.7%, BMNR −4.3%. Silver miners breaking: AG −13.4% on 2.0x RVOL (SLV $37.80).
  - Scans (pipeline only — Level 2 = one position, filled): Gainers = semis sympathy on 0.1–0.6x RVOL (not EPs). XENE +25.5% on 2.9x RVOL ($53, biotech data gap) → GAP-DAY rule, day-2+ watch only. Leaders Pullback: 12 names, none with a trigger today (INSM/BRZE at 10-EMA on 0.85x/0.75x 5D/50D vol). Losers: AG (silver), RKLB −9% (0.6x), MSTR — no new grade while COIN is open.
- **10:31 CT check:** COIN $85.02 (−5.8%); 30-min closes $85.64 / $84.94 (new lows, 0.53M/0.48M). Net mid $5.00 (+13.6%, ~+$120). Stop unchanged at 30-min close > $91.60 (ratchet trigger is ~+50% per brain.py). TP1 $6.60 working. SPY $689.2 / QQQ $629.3 fading off the open; IWM $255.80 now under the 11/20 low $256.32.
- **12:01 CT:** COIN $85.27, basing $84.73–86.30 on fading volume; net mid $4.98 (+13%). No change.
- **SESSION END 2:40 CT:**
  - COIN $86.61 (−4.1%); 30-min closes since noon $85.06 / $86.81 / $86.46 / $86.58 / $87.09 (afternoon bounce with the market, LOD $84.70). Net mid $4.70 (+6.8%, ~+$60). Stop: 30-min close > $91.60, untouched (no net-value action in the last 10 min). TP1 6b22a761 close 1 @ $6.60 GTC working.
  - Tape turned UP into the close: SPY $697.33 (+1.3%), QQQ $640.73 (+2.3%), IWM $259.12 (+1.0%, reclaimed the 11/20 low), RSP $209.20 (+0.85%), VIX 23.42. Day after the 12/15 distribution day — read the close volume tomorrow. QQQ still under its 10-EMA ~$642 → regime RISK-OFF/CHOP until a reclaim. COIN's RS stays weak (−4.1% vs QQQ +2.3%), the thesis holds; if QQQ reclaims the 10/20-EMAs on volume, tighten COIN management.
  - SLV $38.16 (−1.1%) recovered off $37.7x; no position (Level 2 = one slot).
  - 12/17 to-do: COIN stop/TP; BIRK/SYM paper day-5 marks; XENE day-2 look; regime read on the 12/16 close volume.

### Session 2026-12-18 (Fri, 8:38 AM CT) — FOLLOW-THROUGH DAY CONFIRMED on 12/17: SPY +3.3% on 76.3M (vs 64.9M), QQQ +4.5% on 60.2M (vs 49.7M). QQQ $667.39 and SPY $719.14 closed above their 10/20-EMAs, but the 20-EMAs are not yet rising → CHOP (calls R1); leaders breaking out are permitted. IWM under its 20-EMA. VIX 19.98. Ladder Level 2 → cap $907, ONE position; ceiling ~$181 / ~$363.
- Ledger $3,627.43 = broker. Flat at the open.
- **NTSK broke $37.70 at the open** (cyber group +5–7%: CRWD, PANW, ZS, OKTA).
  - First-15-min volume 1.64M vs a ~0.65M same-window average (~2.5x) → V2 / S1 / C1 / RS2 / R1 = **7 A**.
  - Extension 1.79–1.86 ADR on the live 10-EMA (borderline). DON'T CHASE OK (0.7 ADR past the trigger).
  - Owner approved ("Yes, look it over again"); re-checked at 9:04 CT: $39.32, the 30-min volume still ~2x, holding $38.61–39.57.
  - **ORDER 6b254b95 working:** buy 3x Jan 15 '27 $35/$40C debit spread @ $2.75 limit (net mid ~$2.85 at placement), GFD.
  - Stop plan: a 30-min close < $37.70 (alert set) or the net value down 30% (~$1.93).
  - Profit plan: close 1 @ $4.10 GTC; then the rest's stop to breakeven, out @ $4.50+.
- BBIO: tagged $92.92 on thin volume, faded to $91.76. Not triggered.
- **9:31 CT:** NTSK order 6b254b95 still UNFILLED at $2.75 (net mid $2.85: long $5.60/$6.00, short $2.90/$3.00). NTSK $39.14. DON'T CHASE OK (max entry $40.12). Asked the owner about $2.85.
  - Scans show a sector ROTATION: software/cyber up broadly (FTNT +8.3%, TENB +8.4% to $57.48 near its $58.43 high, ZS +8%, CRWD +7.9%, PANW +7%, S +7.2%); memory/semis down hard (MU −10.6%, SNDK −10.5%, WDC −6.8%, STX −6%, LRCX −4.5%, AMAT, INTC), all on low RVOL so far.
  - Both directions are over the ceiling or one-slot-limited (Level 2 = one position, reserved for NTSK). TENB goes to the pipeline: trigger a break of $58.43 on volume.
  - Paper bounce: the market is not falling → no qualifying event.
- **NTSK FILLED 9:32 CT:** 3x Jan 15 '27 $35/$40C @ $2.75 net ($825; long avg $5.663, short avg $2.913). Recorded with cli buy; fees $0.15 trued up → ledger $2,802.28 cash = broker.
  - **10:33 CT:** NTSK $39.58 (high of day $40.01). Spread mark ~$2.80 (bid-side ~$2.50). 30-min closes: $38.84, $39.30, $39.54, $39.88, all above $37.70.
  - **TP1 order 6b256083 working:** close 1 @ $4.10 credit GTC (authorized order management; push sent).
  - Stop: 30-min close < $37.70 (alert d6db4d54) or net ≤ ~$1.93. After TP1 fills, the remaining 2 get a breakeven stop ($2.75) and exit at $4.50+.
  - TENB $58.12, just under its $58.43 trigger. Watch only: Level 2 allows one position, and NTSK holds the slot.
  - Alert 1278d34a (NTSK > $37.70) is obsolete; the owner can delete it.
- **11:45 CT:** NTSK $39.10, faded from the $40.01 high. Spread mark ~$2.78, about flat vs the $2.75 entry. 30-min closes $39.52 and $39.58, still above $37.70. TP1 6b256083 working, unfilled. Hold.
  - TENB broke $58.43 in the 9:30 bar (high $58.72, close $58.61, 250k shares), then faded to $57.20 on light volume. The breakout failed for now. The slot is taken anyway; keep it on watch.
- **1:47 CT (session-end wrap):**
  - NTSK $39.10 (+8.5%). 30-min closes since 11:45: $39.01, $39.40, $39.09, $38.99, all above the $37.70 stop. Spread mark ~$2.73 (−1%). TP1 6b256083 still working. Holding over the weekend: no earnings inside the hold, and the plan is unchanged.
  - Broker cash $2,802.28 = ledger; options value $816; account $3,618.28.
  - TENB $56.57: the breakout failed (below $58.43 since 11:30). Keep the trigger; it needs a reclaim on volume.
  - BBIO $91.96: not triggered ($92.75).
  - QQQ $676.40 (+1.4%), SPY $726.71 (+1.4%): day 2 after the FTD holding up. Next session, re-check whether the 20-EMAs have turned up (→ RISK-ON).
  - Chart-scan refresh deferred to Monday premarket, so it runs on complete 12/18 daily bars instead of a provisional one.
- **2:50 CT final check:** 30-min closes $39.42 (1:30 bar) and $39.33 (2:00 bar), above $37.70. NTSK $39.29. Spread mark ~$3.03 (+10%; the long leg's quote is wide, $5.40/$6.20). TP1 unfilled. No stop; holding into the weekend.
  - Monday to-do: NTSK stop audit (30-min closes vs $37.70; net ≤ ~$1.93); TP1 status; regime re-score; chart scan refresh; TENB/BBIO/XENE/WOLF triggers; paper day-10 marks for BIRK/SYM.

### Session 2026-12-17 (Thu) — regime turning up: 12/16 SPY +1.1% on 64.9M (< 75.8M, NOT distribution), QQQ +2.0% to $638.94. 12/17 gap-up: SPY ~$712 (+2.3%), QQQ ~$659 (+3.2%, back above its 10-EMA ~$642, near the 20-EMA), IWM $263 (+1.8%), VIX 21.7. Ledger $2,896.18 vs broker $2,895.55 pre-exit ($0.63 = fees).
- **COIN STOPPED OUT 10:01 CT.** 30-min closes: $91.05 (8:30 bar), $90.88 (9:00 bar, $92.50 spike rejected), **$91.92** (9:30 bar) > $91.60. TP1 cancelled (confirmed), 2x closed @ $3.66 net ($732, order 6b240746). −$148 (−16.8%). Trade #15 in trades.md.
- Ledger now $3,628.18, realized +$109.82, 15 closed 8W/7L, PF 1.24, losing streak 5 → ladder Level 2 (25% cap = ~$907, one position).
- Regime read: a 2-day reversal off the 11/20-low area with QQQ reclaiming its 10-EMA. If the 12/17 close is strong on volume above 12/16's, that is a rally attempt or follow-through: stop pressing puts and go back to long setups only on A grades.
- BIRK/SYM paper day-5 marks at the close (BIRK $25.35 / entry $25.01; SYM $31.50 / $31.96 at 8:40 CT).
  - Stop: high of day if ≥$0.59 away, else $38.58, ≤1 ADR; 30-min close rule; price alert at the stop.
  - Profit: GTC close 3 @ ~+50%; then the remainder's stop to breakeven and a GTC at 70–75% of width ($2.80–3.00). Target $34.48. Close by 2027-01-13.
  - Pre-market spread estimate ~$1.69 at SLV $37.86 (leg quotes stale from the 12/15 close).

- **/trade 11:31 CT (flat, first session using the CHART SCAN):**
  - Ledger trued up −$0.75 (COIN-close fees) → $3,627.43 = broker. Stats 15 closed (= trades.md), ladder Level 2.
  - Regime **CHOP, turning up**: QQQ $663.51 (+3.8%) above its 10-EMA $645.6 and 20-EMA $651.3, below its 50-EMA $671.7. SPY $715.75 (+2.8%) above its 10-EMA $709.7, under its 20-EMA $718.5. IWM $264.28 (+2.2%) just under its 10-EMA $264.6. RSP +1.5%, VIX 20.71. Rally attempt day 2 off the 12/15 low (a follow-through is possible from day 4). No index within 1% of its 60-day high.
  - Cap 25% x $3,627 = **$907**, ONE position; ceiling ~$181 stocks / ~$363 ETFs.
  - Chart scan: 18 rows, 12 of them counter-regime puts. With-regime calls graded below. No earnings within 31 days for any of them.
    - **BBIO, B (pipeline).** Base breakout under the 20-day high $92.37 / today's high $92.75; 52-week high $93.42. V0 (pace 1.29x < 1.5x) / S2 (+38% in 3 months, 8-day base with higher lows and drying volume) / C0 / RS2 / R1 = 5.
      - Upgrade trigger: break of **$92.75 on ≥2x pace** → V2 = 7 (A).
      - Stop: below the base, ~$89.9 (1 ADR = $2.89).
      - Alert 34cad6a4 at > $92.75.
    - **NTSK, B (pipeline).** Base under its 52-week high $37.70; now $36.33, +111% RS. Upgrade: break of $37.70 on ≥2x pace. Stop ~$35.3. ADR 6.6%; IV likely high → spread. Alert 1278d34a at > $37.70.
    - **IBN, B.** First pullback to the 10-EMA on quiet volume (0.5–0.8x); trigger-day pace 1.15x. V1 / S2 / C0 / RS2 / R1 = 6. Trigger: reclaim $37.02. Low ADR (1.9%) and thin options (~5k/day): options R:R marginal. Watch only.
    - TENB, EIX: pace near 1x and low RS today → no grade.
  - Leaders Pullback (14 names): S and CHTR are lagging today's rally (+0.6% / +0.5% vs QQQ +3.8%), V1 → no grade. REGN and ANF are over the ceiling. INSM and BRZE are pinned (deal arb).
  - Gainers: WOLF +36% on 3.5x RVOL ($29.38, $1.2B) → GAP-DAY rule, day-2+ watch. MRNA +22% on 3.8x is over the ceiling ($269). XENE day 2: inside day at $54.77; the gap holds, watch for a flag.
  - Smart Money: mostly small caps with RVOL < 1x; nothing actionable. Losers: MLKN −23% (0.76x). The market is UP, so no paper-bounce event qualifies.
  - **No trade.** Closest: BBIO, stopped by the VOLUME gate (1.29x pace, needs ≥1.5x, 2x for an A). Consecutive no-trade sessions: 1.

- **12:30 CT midday check (flat, no working orders):**
  - The rally is extending. SPY $717.60 (+3.1%) is still just under its 20-EMA $718.5. QQQ $665.29 (+4.1%). IWM $264.70 (+2.4%) is back above its 10-EMA. RSP +1.6%, VIX 20.47. Regime CHOP, leaning RISK-ON; the close decides.
  - **BBIO** $91.80: faded off the $92.75 high, and the volume pace fell to ~1.0x. Not triggered; alert stays.
  - **NTSK** $36.36: under the $37.70 trigger.
  - **XENE day 2** $55.72 (+5.4%): above the gap-day high $55.44 (HOD $56.40), and the gap holds (low $53.71 > $51.16). But volume is ~0.84M by 12:30, on pace for ~1.0x the ex-gap average → V0 (an EP needs 2x). S1: no pullback or flag yet. PASS for today; it stays on the day-2+ watch for a flag.
  - **CHTR** +1.8% to $175.55, but at 0.3x pace → V0.
  - Losers: the same names, plus SPOT −4.7% on 1.5x (over the ceiling). Nothing new.
  - No trade (closest: BBIO, VOLUME gate).

- **SESSION END 2:40 CT (flat; no trades today after the COIN stop):**
  - **PROVISIONAL FOLLOW-THROUGH DAY (PERSONA: TURNS).** QQQ $665.33 (+4.1%), SPY $717.49 (+3.1%), and the 11/20 rally low was never undercut, so this is day 4+ of the attempt.
    - Same-window volume (9:00–2:00 CT hourly bars) ran ABOVE 12/16: SPY 14.6M vs 13.4M (+9%), QQQ 11.8M vs 11.2M (+6%).
    - Confirm on the official close volume tomorrow. 12/16's last hour was heavy (SPY 4.86M), so the margin is thin.
    - If confirmed, the regime scores CHOP with calls R1 → permission to buy LEADERS that break out (BBIO, NTSK) on volume. It is not an index buy signal.
    - An undercut of the 11/20 low cancels it.
  - IWM $264.47 (+2.3%) is back at its 10-EMA. RSP +1.6%. VIX 20.25.
  - Pipeline closes into the bell: BBIO $91.29 (flat; failed at $92.86 HOD, never confirmed on volume). NTSK $36.09. XENE $55.57 (holding above the gap-day high $55.44 into its close; day-3 flag watch).
  - Paper day-5 marks, at 2:40 CT prices (~20 min before the close): BIRK $25.98 (+3.9%), SYM $32.62 (+2.0%).
  - Consecutive no-trade sessions: 1.
  - 12/18 to-do:
    - Confirm the FTD on the close volume.
    - Volume-pace watch on the BBIO $92.75 and NTSK $37.70 breakouts; alerts 34cad6a4 and 1278d34a are set.
    - XENE flag.
    - WOLF day 2.
    - Refresh scan_data and rerun chartscan.

### Session 2026-12-15 (Tue, 8:40 AM CT) — regime RISK-OFF (QQQ $636.8 (+0.8%) under a declining 10-EMA $645.7 / 20-EMA $653.7; SPY $699.7 under $716.1 / $724.5; 12/14 was a failed bounce at the 10-EMAs but on LOWER volume (QQQ 39.0M vs 55.0M, SPY 51.8M vs 61.2M), so it is not a distribution day; the 11/20 rally low still holds), ladder LEVEL 1 → cap 35% x $3,848 = $1,347, two positions max, ceiling ~$269 stocks / ~$539 ETFs
- Breadth: IWM $260.9 (12/14 close $260.92, under $262) and RSP $210.4, both under declining 10/20-EMAs. VIX 23.9.
- **Macro calendar corrected:** the December FOMC was 12/8–9 and November CPI came out 12/10 (Fed and BLS calendars). Both are already past. The "FOMC this week" notes from 12/11 and 12/14 were wrong. No binary-event restriction this week; the next FOMC is 1/26–27.
- Ledger $2,888.18 cash + $960 open = $3,848.18. Broker cash $2,887.92 ($0.26 = fees). Stats unchanged: 13 closed, matching trades.md.
- **SLV spread (6 x $39/$35P, cost $1.60):**
  - SLV $38.48 (+1.9%), high of day $38.575, under the $38.71 stop anchor.
  - Spread mark $2.41 − $0.865 = $1.545 (−3.4%, −$33).
  - TP order 6b200d94 (3 @ $2.20 GTC) is working. The stop alert (SLV > $38.71) is set.
  - Not in the profit band. Hold.
- Pipeline:
  - **IWM: re-added (closed $260.92 < $262).** Trigger: a break of the 12/14 low $260.89. It ticked to $260.81 at the open, but the first 10 minutes traded 0.36M vs 0.71M on 12/14, so V0 → not a trade. Re-check at ~10:45 CT. The stop anchor would be the high of day. Contract: Jan 15 $260P, or the $260/$250 spread at IV > 40% (unlikely).
  - XLK $154.29: the $153.46 trigger is not hit (low $153.90). Alert set.
  - GME $20.84: day 2 inside the 12/11 range, so no flag yet. SYM $32.97 (+7.3%): bouncing toward the $34.8 10-EMA. Watch for a failure there; no trigger yet.
- Scans at 8:45 CT (early, so relative volume is not yet meaningful):
  - Losers: ABSI −25.6% on 10.7x (a $1.8B biotech, news gap, $7.6 with a thin chain). This is a day-1 −25% flush, so EXTENSION blocks it. Not a paper-bounce entry: it fails rule 5 (large cap / liquid chain). Korean bank ADRs (WF, SHG, KB −7%) trade thin volume.
  - Gainers: ORCL +10% ($108.5, earnings), ARM +6.8%, CBRS +6.8%, MRVL/ALAB/CRDO/NBIS +4% (a semis bounce). Day-1 gaps are counter-regime for calls, so they're a watch only.
  - Smart Money: none. Leaders Pullback (REGN, AMGN, TLN, CBOE, BIIB, ANF, INSM, DLTR, CLX, BBIO, BRZE, REPL, NCLH, BB): calls are counter-regime (R0), so A max with V2/S2/C2/RS2. None has volume yet.
- Paper bounce: no new events. BIRK and SYM are open; their day-5 marks are due 12/17.
- **10:45 AM CT check-in: SLV STOPPED OUT.**
  - SLV traded $39.075 at 8:50 CT, above the $38.71 anchor. The breach was caught at 10:45; the alert reached only the phone.
  - Cancelled TP 6b200d94. Closed 6 @ $1.48 net (order 6b216f18): proceeds $888, **−$72 (−7.5%, 1.0R)**.
  - 4 straight losses → **DRAWDOWN LADDER LEVEL 2**: cap 25% x $3,776 = $944, ONE open position. Ceiling ~$189 stocks / ~$378 ETFs.
  - The SLV > $38.71 alert (43b7ccef) is now obsolete. The owner can delete it in the app; deletes need the owner's OK.
- **IWM | PUT | broke $260.89 → low $258.51, now $258.75 | V1 (1.06x 12/14's pace, projecting ~1.2x the average) / S2 / C1 / RS1 / R2 = 7 → A on score, but BLOCKED by R:R.**
  - Stop at the high of day $261.59 is $2.84 of risk.
  - The target, the 11/20 low $256.32, is only $2.43 away (0.9x).
  - EXTENSION is at its limit: 1.97 ADR under the 10-EMA $268.11.
  - Pass audit.
- XLK broke $153.46 (low $152.44, now $153.62), but volume is 0.9x 12/14's pace → V0. No trade.
- **COIN | PUT | breakdown to a new low (broke the 12/7 low $90.32; failed 12/9 rally to $111.72 under the declining 20-EMA) | V1 (15-min volume 1.6x 12/14's pace) / S1 / C1 (crypto selloff, CRCL −7%) / RS2 / R2 = 7 → A on score, BLOCKED by EXTENSION.**
  - Details: ADR 6.25% ($5.57). Price $89.1 is 2.08 ADR under the 10-EMA $100.66 (limit 2.0). DON'T CHASE is 0.22 ADR, which passes.
  - Contract checked: Jan 15 $90/$80P spread @ ~$4.35 (44% of width; long Δ−0.46 IV 82% OI 3,792; short OI 1,758). 2 contracts = $870 fits the Level-2 cap.
  - Pipeline TRIGGER: a weak bounce toward $95–100 (10-EMA) that fails, or a 3-day flag under $94.4 then a break on volume.
  - INVALIDATION: close above $100.66. Alert set: COIN > $96 (0887f1ec).
  - Added 2026-12-15.
- Losers re-scan 10:46: ABSI −35% (18.7x, small cap; extension), PFE −4.7% (0.92x RV, ~3.7 ADR under its 10-EMA; EXTENSION; $159B, a news gap — re-check after the close for a paper-bounce event), CRCL −7.4% (2.4 ADR under the 10-EMA; EXTENSION), COIN (above). Everything else had < 0.8x relative volume.
- No-trade streak: 0 (SLV 12/14). Ledger $3,776.18 cash, no positions.
- **Owner directive 1:40 PM CT:** stops widened (minimum 0.5 ADR, spreads exit on a 30-min close, risk-based sizing) and first take-profit raised to +50%. Written into brain.py (commit 1ebfa34).
- **SLV | PUT re-entry watch | trend pullback, mirrored | 1:44 PM CT $38.91 (+3.1%, high of day $39.17) on ~half of 12/14's volume, bouncing toward the declining 10-EMA ~$39.9 (20-EMA $40.9, 50-EMA $44.9); GLD +1.5%.**
  - TRIGGER: a light-volume tag of $39.5–40 that rejects, then a break of that day's 5-min ORL.
  - STOP: above the bounce high, 0.5–1 ADR ($0.59–1.17), with a 30-min close rule.
  - TARGET: $34.48 (11/25 low). INVALIDATION: close > $40 on rising volume.
  - CONTRACT: Jan 15 $39/$35P, ~$1.42 now; ~6 spreads under the Level-2 cap $944 (1R ≈ $180–200, budget $283).
  - Alert SLV > $39.50 (8657b46b), set at the owner's request.
  - Added 2026-12-15.
- **2:40 PM CT (session end):**
  - Tape: SPY $692.2 (−0.8%), QQQ $631.2 (−0.1%), IWM $257.3 (−1.4%, at the low of day), RSP $208.2 (−1.0%). Breadth is weak; the regime stays RISK-OFF. Check SPY volume vs 12/14 tomorrow for a distribution count.
  - SLV $38.75 (+2.6%), high of day $39.17, so the $39.50 alert never triggered. The re-entry watch carries to tomorrow.
  - IWM $257.35 is closing on its lows, $1.03 above the 11/20 low $256.32.
    - The new stop rule passes: the high of day $261.59 is 0.89 ADR away.
    - R:R still fails until the 11/20 low breaks and a deeper target is defined. Pull the Oct–Nov chart before re-scoring.
  - COIN $91.35: bounced off $88.85, still under its $94.4 high of day. No trigger (alert > $96).
  - XLK $153.31 flat, GME $20.63, SYM $32.03 (faded from $32.97; no rejection at the $34.8 10-EMA yet). No triggers.
  - Paper bounce: PFE opened $27.30 vs $27.96 (−2.4% gap), under the 3% minimum (rule 1). Not logged.
  - Ledger $3,776.18 cash, no positions, ladder LEVEL 2. No new entries today.


### Session 2026-12-14 (Mon, 9:26 AM CT) — regime RISK-OFF (QQQ $648.3 (+1.2%) testing a declining 10-EMA $648.8, under the declining 20-EMA $656.0; SPY $710.3 under $720.3 / $727.4; the 11/20 rally low still holds; 12/10 distribution), ladder LEVEL 1 → cap 35% x $3,848 = $1,347, two positions max, ceiling ~$269 stocks / ~$539 ETFs
- Breadth: IWM $264.7 and RSP $212.7 both under declining 10/20-EMAs. VIX 22.3 (26.1 on 12/11). FOMC this week (date from the 12/11 note, not re-verified).
- Ledger $3,848.18 = broker cash. No positions, no open orders, no scheduled check-ins. Stats: 13 closed (matches trades.md), PF 2.35, outlier-dependent, losing streak 3.
- Pipeline: XLK $158.5 / IWM $264.7: both bounced, triggers void (12/11). GME $20.93: no flag yet (needs 3 sessions inside the 12/11 range). SYM $31.17: no bounce toward $36.5.
- Scans were thin: Losers = NACB only (bank, wide spread, not an earnings event, so no paper-bounce entry); Gainers = QFIN ($6.4, 0.1x relative volume); Smart Money = none; Leaders Pullback = IBN (call, counter-regime R0, catalyst 0-1 → max 6, B at best).
- ETF sleeve: precious metals are the only sleeve breaking down today. SLV -2.7%, GDX -2.7%, EWZ -0.8% (a 3.2M block print distorts its volume; ex-block 0.88x of 12/11's pace → V0), FXI/KWEB -0.9% on light volume. Tech/semis bouncing into their 10-EMAs (XLK, SMH, QQQ): a put needs a rejection there first.
- **SLV | PUT | trend pullback, mirrored | V1/S1/C1/RS2/R2 = 7 → A | ADR 3.1%, ADX 29 | $61 → $34.48 (11/25, -43%); 9-session rally to $42.55 (12/9) on below-average volume, rejected under the declining 50-EMA $45.2; 12/10 -7.6% | TRIGGER: broke the 12/11 low $38.51 and the 5-min ORL $38.45, now $38.26 (0.2 ADR past = DON'T CHASE passes; 1.7 ADR under the 10-EMA $40.35 = EXTENSION passes) | volume first 55 min 2.92M vs 1.75M on 12/11 (1.67x) → projects ~1.15x the 26.3M average (V1, not V2) | STOP: high of day $38.71 (0.38 ADR) — manual on a spread | TARGET: the 11/25 low $34.48 | CONTRACT: Jan 15 $39/$35 put debit spread, net ~$1.60 (40% of width), long leg Δ-0.51 IV 50% OI 5,721, short leg OI 30,187 | IV 50% → spread preferred (PERSONA: DEBIT SPREADS) | reviewed 9:28 CT, no broker alerts | **FILLED 9:38 CT: 6 @ $1.60 ($960), owner confirmed** (order 6b200d80); stop alert SLV > $38.71; GTC TP 3 @ $2.20 (order 6b200d94) | added 2026-12-14**
- GDX: same metals move, but volume 0.82x 12/11's pace → V0; take only one metals trade.
- **11:00 AM CT check:** SLV $37.91 (-3.6%), high of day still $38.71, so the stop has not triggered. Spread mark $2.82 - $1.10 = $1.72 (+7.5%, +$72 on 6). TP order 6b200d94 (3 @ $2.20 GTC) is working.
- **Tape reversal:** QQQ ran to $650.15 (at its declining 10-EMA $648.8) and rolled over to $640.2 (-0.1%). SPY $704.0 (-0.2%), IWM $262.9 (-0.1%).
  - XLK peaked at $159.12, right at its 10-EMA $159.3, and is back to $155.94. That is a failed bounce at the declining EMA.
  - Put trigger for XLK: a break of the 12/11 low $153.46 (alert < $153.40 already set). For QQQ: a break of $631.67.
  - FOMC this week: tomorrow is likely the final session before the print, which means REDUCED SIZE (15%) only for any new entry.
- Losers re-scan: ATLC only (-7%, 0.75x relative volume, $72, thin chain). Nothing new.
- **11:31 AM CT:** SLV $37.71, spread $2.96 - $1.185 = $1.775 (+11%, +$105 on 6). Stop intact (high of day $38.71); TP order 6b200d94 working.
  - Broker cash $2,887.92 vs ledger $2,888.18: the $0.26 gap is order fees.
  - QQQ $635.3 (-0.8%) and SPY $700.0 (-0.7%) reversed hard off their 10-EMAs.
  - IWM $261.50 has broken its 12/11 low $262.33. Re-add it only on a CLOSE under $262 (per 12/11), so recheck at 2:40.
  - XLK $154.53: trigger $153.46 not hit.
  - No new entry: FOMC this week, the SLV position is open, and nothing new is triggered.
- **2:40 PM CT (session end):** SLV $37.91 (-3.6%), 1.6 ADR under its 10-EMA $40.35. High of day held at $38.71, so the stop never triggered.
  - Spread mark $2.795 - $1.10 = $1.695 (+5.9%, +$57 on 6). TP order 6b200d94 (3 @ $2.20 GTC) is working. The stop alert (SLV > $38.71) carries overnight. The stop is manual and does not protect against a gap.
  - QQQ $635.5 (-0.8%), SPY $700.1 (-0.7%): a rejection at the declining 10-EMAs. Regime still RISK-OFF.
  - IWM $262.04, right at the $262 close line: check tomorrow's open (a close under $262 → re-add the put watch, trigger a break of today's low).
  - XLK $154.15: trigger $153.46 not hit, alert set.
- No-trade streak reset: 1 trade today (SLV).

### Session 2026-12-11 (Fri, 8:02 AM CT, pre-open) — regime RISK-OFF (QQQ $633.9 pre-mkt under a declining 10-EMA $650.6 / 20-EMA $657.7; SPY $703.6 under $723.6 / $729.7; 12/10 was a heavy distribution day: QQQ -3.2% on 58.7M vs 44.8M, SPY -2.9% on 69.8M; the 11/20 rally low $606.23 still holds, so the rally attempt is alive but day 15 with no follow-through), ladder LEVEL 1 → cap 35%, two positions max
- Breadth: IWM $264.05 and RSP $212.8 both under declining 10/20-EMAs. VIX 26.1 (22.5 on 12/10). Government funding deadline is today (12/11); FOMC next week.
- **Reconcile: CLOSED.** The owner confirmed the overnight $1,663.71 as a deposit. The $44.00 excess of unknown origin was written off at the owner's direction, so the ledger now equals broker cash: $3,848.18. Cap: 35% x $3,848 = $1,347; ceiling ~$269 stocks / ~$539 ETFs.
- **IWM (day 2): TRIGGERED 12/10.** It broke $266.46 and closed $264.13 on 32.3M = 1.25x the 20-day average and above the prior day's 26.5M. Pre-market $264.05: 0.5 ADR past the trigger (DON'T CHASE passes) and 1.5 ADR under the 10-EMA $271.15 (EXTENSION passes). Re-score live after 8:45 CT. Jan 15 $265P $8.075 (Δ -0.49, IV 24.8%, OI 51.9k, spread 1.4%): one contract ($808) now fits the $1,347 cap (2 do not). Jan 15 $265/$255 put debit spread ~$3.50 net (35% of width), so 2 spreads = ~$700 fits and allows a scale-out. Target: the 11/20 low $256.32. Stop anchor: today's high of day.
- **8:48 AM CT re-check — IWM: NO TRADE, volume fails (V0).** The opening range is $263.815–264.65, and IWM broke the 5-min ORL to $262.97 (-0.4%). But the first 15 minutes traded 0.70M vs 0.90M at the same point on 12/10. That is below the prior day's pace and well under the ≥1.2x-average condition, so V0 is an automatic pass. Re-score: V0/S2/C1/RS1/R2 = 6. Re-check at ~11:00 CT. If volume picks up (the day projecting ≥1.2x the 25.8M average), the stop anchor is today's high of day $264.65. Contract at that point: Jan 15 $265P (one contract fits the $1,347 cap; IV 25%, so the single leg is preferred over the spread).
- **GME 8:48 AM CT:** opening range $21.62–22.53, now $22.11 (-12.4%), relative volume 0.87x at 15 minutes. Still 4+ ADR under the 10-EMA, so the extension gate holds. Alert set at > $23.50 (the bounce zone).
- **9:05 AM CT wide sweep (owner asked for more options): 40 sector/country/commodity ETFs ranked by 1-month move, trend and extension.** Almost every sleeve name made the same shape: a low-volume rally from 11/20 to 12/3, a rejection under the declining 50-EMA, then a breakdown on 12/10. Today's first-30-minute volume vs 12/10: XLK 1.28x, ARKK 2.0x, COPX 1.9x, URA 1.6x, IWM 0.78x, SMH 0.76x, EEM 0.94x, XLF 0.97x.
- **XLK | PUT | trend pullback, mirrored (failed rally to the declining 50-EMA, broke the 12/7 low $156.12 on 12/10) | V?/S2/C1/RS2/R2 = 7 + volume (A at V1, A+ at V2) | ADR 3.1%, ADX 28.5 | 3-month -17.8% vs SPY -8%; 1.3 ADR under the 10-EMA $160.0 | broke its 15-min ORL to $153.46, then bounced to $154.41 (+0.1%), so it is NOT triggered | TRIGGER: a break of today's low $153.46 on volume above 12/10's pace | STOP: high of day ($155.12 at 9:04), so ~1.7 points of risk | TARGET: the 11/20 low $148.09 | CONTRACT: Jan 15 $155P $6.80/7.75 (mark $7.28, Δ -0.48, IV 38%, OI 2,581, spread 13%): single leg, since IV < 40%; one contract = ~$728, which fits the $1,347 cap | estimated R:R ~3:1 (≈ -12% at the stop vs ≈ +35–40% at $148) | alert < $153.40 set | added 2026-12-11**
- IWM alert < $262.35 set (today's low $262.40).
- **11:01 AM CT midday re-check: NO TRADE. Both put triggers failed by reversal.**
  - Neither low broke. Index reversal off the open: QQQ $641.9 (+1.5%), SPY $708.8 (+0.7%).
  - XLK $156.32 (+1.4%), high of day $157.30, now above its stop anchor.
    - Volume through 11:00 CT is 2.85M vs 2.79M on 12/10 (1.02x). The volume went into the reversal up, not the breakdown.
    - Setup voided for today. Keep it on the watchlist only if it rolls back under $153.46 in a later session.
  - IWM $265.91 (+0.7%), high of day $266.40. It reclaimed 12/10's $264.13 close, so the breakdown failed.
    - Volume through 11:00 CT is 4.53M vs 5.61M on 12/10.
    - Drop it from active. Re-add only on a new close under $262.
  - GME $22.16: no trigger (alert > $23.50 still set).
  - SYM $32.49 (+1.6%): no change.
  - No-trade sessions: 5. Cash $3,848.18.
- Liquidity passes in the sweep: ARKK Jan 15 $68P (OI 305, spread 17%), URA Jan 15 $28P (OI 373, spread 37%), COPX Jan 15 $60P (OI 3,131 but spread 27%, over the 25% exception limit). Good charts, but the chains are too thin for a spread to fix. SMH/EEM/XLF: volume is under 12/10's pace. KRE: 2.4 ADR under its 10-EMA (EXTENSION). XLB/XHB/GDX/TLT/XLC: up or mixed trend.
- **SYM (day 2): not triggered.** $32.35 pre-market, no bounce toward the $36.5–37.5 EMA zone yet.
- **GME | PUT | EP-down (earnings) | V2/S1/C2/RS1/R2 = 8 on score, GATE FAILS | ADR ~3% | gapped -15.6% to $21.26 pre-market out of a 6-week $24.70–27.74 base, under its 50-EMA | GATE: ~5.6 ADR under the 10-EMA (~$25.5, EXTENSION LIMIT); day 1 | TRIGGER: a post-gap flag of at least 3 sessions inside today's range, then a break of the flag low by the ORL rules on ≥1.5x volume (EXTENSION LIMIT flag amendment), or a weak bounce toward $23.5–24.7 that fails | INVALIDATION: close above $24.70 (the old base low) | CONTRACT: check IV and Jan 15 strikes at the trigger | added 2026-12-11**
- Passed pre-open: XLE -3.1% pre-market to $59.86 (oil), 2.4 ADR under its 10-EMA, so EXTENSION blocks it (pass audit). RH -7.5% to $77 (earnings): ~4.5 ADR under its 10-EMA. PL -13.5% to $10.70: a failed 2-day pop in a downtrend, and its contracts are under $1. DELL -7% ($307, over the ceiling). Gainers (WHD +15%, CORT +11.5%, airlines +4–5%): day-1 gaps, and calls are counter-regime. Leaders Pullback (CBOE, TLN, RCL, ANF, CLX, PCOR, TGTX, BOX, BRZE, REPL, STGW, BB): calls are counter-regime (R0), so they max out at A (8) and need V2/S2/C2/RS2. None qualifies pre-market.


### Paper strategy started 2026-12-10 (owner request): bounce after an earnings gap-down in a falling market
- Rules and kill switch: `paper/BOUNCE_RULES.md`; log: `paper/bounce_trades.json`; report: `python paper/bounce.py report`.
- Logged: **BIRK** flush, CONFIRMED at the close $25.01 (-23.0%, gap -15.8%, 19.96M shares = 11.3x volume).
- Logged: **SYM** follow at the close $31.96 (gap -6.6%, -10.2%, 3.6x volume, closed in the bottom 11% of its range;
  no catalyst found — logged because the backtest did not require one).
- After-close checks (3:10 PM CT): ADBE closed $204.11, above its $197.71 open (a reversal, not logged); CIEN closed
  $233.56 (-11.6%, 2.4x volume) but its -5.8% gap stays under the 6.3% threshold (not logged); CAT -7.8% with a -4.6% gap
  on only ~1.4x volume (not logged); GRAL opened flat (not a gap). QQQ closed $632.42 (-3.3%) on 55.6M (above average).
- Checked and not logged: CIEN (gap -5.8% is under its 1-sigma threshold of 6.3%), ADBE (gap -5.0% but reversing up: a
  gap-down reversal, not this pattern, unless it closes below its $197.71 open), AVGO (gap up).
- The CIEN $250/$270 call spread was NOT placed (owner chose paper tracking instead).

### Session 2026-12-10 (Thu, 9:53 AM CT) — regime RISK-OFF (QQQ $646 under a declining 10-EMA $654.6 / 20-EMA $660.3; SPY $716 under $728 / $732; rally attempt from the 11/20 low $606.23 is on day 14 with no follow-through day — 11/27, 12/1 rose on lower volume — and 12/4 was distribution), ladder LEVEL 1 → cap 35% of $2,184 = $765, two positions max, ceiling ~$153 stocks / ~$306 ETFs; account now option Level 3 (debit spreads allowed, PERSONA: DEBIT SPREADS)

- Breadth: IWM $267.9 and RSP $215.0 both broke under their 10/20-EMAs today; VIX 22.5. Volume is light everywhere: the first 80
  minutes project to ~0.3–0.6x average in QQQ, IWM, EEM, EWZ, XLF, KRE, SLV and GDX, so every index/sector breakdown scores V0 today.
- **No trade. Closest: IWM put — V0/S2/C1/RS1/R2 = 6 + volume (A at V1+).** Gate: volume. No-trade sessions: 4.
- **Account:** $1,300 owner deposit recorded (broker $884.47 → $2,184.47 with no orders since 11/13). The old $44.00 ledger gap is
  still there (ledger $2,228.47 vs broker $2,184.47) and still needs the owner.
- **IWM | PUT | trend pullback, mirrored | V0/S2/C1/RS1/R2 = 6 + volume | ADR 1.7% | 291 → 256 (11/20), then a 9-session rally on
  below-average volume (17–21M vs 25M) up to the declining 50-EMA ($276.5; 12/4 high $278.25), rejected; today it broke the 12/9 low
  $268.42 to $266.46 | TRIGGER: a break of today's low ($266.46) with the day's volume ≥1.2x average and above the prior day's pace
  | INVALIDATION: close above $278.25 | CONTRACT: ~0.55Δ put 4–5 weeks out (price the chain at trigger; Jan 15 lookups returned
  nothing today), single leg if IV < 40%, else a put debit spread down to ~$256 | alert < $266.40 set | added 2026-12-10**
- **SYM | PUT | failed rally | V2/S1/C0/RS1/R2 = 6 (B) | ADR ~6% | 45 → 30.3 (11/20), V-rally to $43.08 (12/2), now six sessions
  down to $33.10 (-7% today on ~1.5x volume); no catalyst found | TRIGGER: a weak bounce toward the declining 10/20-EMAs (~$36.5–37.5)
  that fails, then a break of the bounce low on ≥1.5x volume | INVALIDATION: close above $39.50 | verify earnings at trigger |
  alert > $36.50 set | added 2026-12-10**
- **Aged out (11/13 entries, 19 trading days with no session run):** EWZ ($30.39; the < $31.40 trigger fired with no session to
  see it — EWZ reached $28.45), XLE ($62.11), ZETA ($34.33, below the $35.35 invalidation), NFLX ($60.25), ONON ($29.99), EEM
  ($57.77), VFC ($17.88, below invalidation), GME ($25.07), NU ($12.53).
- Passed today: BIRK -21% (earnings flush: the -20% put ban), CIEN -9% ($240, over the ceiling), KNSA -11% (low volume, over the
  ceiling). Leaders Pullback (AMGN, MAR, CBOE, RCL, MRNA, ACN, PCOR…): calls are counter-regime in RISK-OFF and none is triggering.
  Gainers (FEIM +26%, MATW +22%, AGXI +15%, GLUE +15%): day-1 gaps in small caps.

### Re-check 2026-11-13 (Fri, 2:28 PM CT) — same regime (CHOP under test; QQQ $679, -1.3%, off the $671.7 low, still under its 10-EMA; likely distribution day 1 since the 11/11 follow-through — confirm at the close), cap $221, ceiling ~$44 / ~$88

- **Nothing triggered.** EWZ $32.22 (trigger < $31.40), XLE $64.75 (trigger < $63.42; invalidation $65.30 is close), ZETA $36.67
  (low $36.36, flag intact), ONON $33.54, EEM $60.76 (bouncing toward the $61 alert), VFC $20.68 (high $20.81, under the
  $20.87 trigger, on 0.6x volume), NFLX $62.33 (a new low for the move at $62.13, but volume is again about yesterday's
  0.7x-of-average pace, so V0).
- **GME | call | range breakout after a trend pullback | V2/S1/C1/RS1/R1 = 6 (B) | ADR 4.1%, ADX 23 | $18 → $28.30 (+57%) into
  10/15, pullback to the 50-EMA ($23.07 on 10/30), then four weeks of higher lows under $26.0–26.5 with a 3-day coil
  (11/10–11/12, 4.0–4.6M vs a 7M average); today it cleared the prior high $25.68 to $26.47 on ~1.2x volume and faded to
  $25.89 | TRIGGER (upgrade to A): break of $26.47 on ≥2x volume (structure becomes a range breakout, S2) | INVALIDATION:
  close below $24.85 | CONTRACT: Dec 4 $26C $1.00/1.09, Δ 0.51, IV 43%, OI 5,407 (2 = ~$210, allows a scale-out); earnings
  12/8 pm (unverified) fall after that expiry | alert > $26.47 set | added 2026-11-13**
- **NU | call | EP day 1 (Q3 earnings 11/12 pm; catalyst not yet verified) | V2/S1/C1/RS0/R1 = 5 (B) | ADR 4.1% | +10.8% to $13.10
  on 2.1x volume out of a 3-week $11.2–12.4 base; still under its falling 50-EMA ($13.4); IV 42%, so the gap-day ban does
  not apply, but the low of day ($12.10) is 1.9 ADR below — too wide a stop for today | TRIGGER: day-2+ pullback that
  holds $12.40–12.74 and reclaims the prior day's high, or a 3–10 day flag that breaks $13.25, on volume | INVALIDATION:
  close below $12.10 | alert > $13.25 set | added 2026-11-13. The old NU put idea is dead.**
- Passed (afternoon scans): LFTO +31%, MOD +29%, HAWK +23%, NMAX +29%, SBC +30% (day-1 gaps, IV 71–93%), VKTX +5.6% on 3.3x
  (IV 79%, mid-range of a downtrend), CPRI +5% on 0.7x volume (thin chain), VIR -19% / CADL -26% / ZVRA -17% (biotech
  flushes), CVLT -8.6% ($152, over the ceiling).

### Session 2026-11-13 (Fri, 9:27 AM CT) — regime CHOP under test (the 11/11 follow-through confirmed at the close: QQQ +2.3% on 44.9M vs 38.8M; today QQQ $675 (-1.9%) is back under its 10-EMA $684.8 and 20-EMA $695.4, SPY $750 under $754.6 / $758.2; rally low $647.05 intact), ladder LEVEL 2 → cap 25% = $221, ONE position, ceiling ~$44 stocks / ~$88 ETFs

- Breadth: IWM $275.1 under its 10/20-EMAs ($279.4 / $279.1); RSP $219.7 on its 10-EMA, above its 20-EMA ($218.4), so the selling is
  concentrated in semis/AI (SMH -4.7%, AMD -9.5%, NVDA -3.9%). VIX 20.7 (17.7 on 11/11). **NVDA reports Tue 11/17 after the
  close**: Tuesday is the final session before a binary event for the whole tape (reduced size only).
- **No trade. Closest: EWZ put (A+ on score once it triggers; $32.13 is 2.3% above the $31.40 trigger).** No-trade sessions: 3.
- **EWZ | PUT | post-gap flag (Brazil runoff 10/25) | V?/S2/C2/RS2/R1 = 7 + volume (A+ at V2) | ADR 2.4%, ADX 41 | 1 month -25%;
  12-session flag $31.50–32.92 since 10/30 on fading volume (27–29M vs a 63M 20-day average) | TRIGGER: break of $31.40 (the
  90-day low) by the ORL rules with volume above the prior day's pace and ≥1.2x average | INVALIDATION: close above $32.92 (flag
  high) | CONTRACT: Dec 18 $33P $1.93/2.04, Δ -0.55, IV 39%, OI 24,993 (1 = ~$199) or $32P $1.32/1.36, Δ -0.45, OI 48,185 |
  alert < $31.40 set | day 4 of 10**
- **XLE | PUT | breakdown, failed-bounce watch | V?/S1/C1/RS1/R1 = 4 + volume (B) | ADR 2.4%, ADX 26 | fell $70.15 → $60.43 in 7
  sessions (11/4 on 2x volume), then a 5-session bounce on fading volume (24–26M vs 37M) into the 20-EMA: today's high
  $64.96 vs the 20-EMA $64.99, now $64.56 | TRIGGER: break of the prior day's low ($63.42 for today) on ≥1.5x volume |
  INVALIDATION: close above $65.30 | CONTRACT: Dec 18 $64P $1.62/1.66, Δ -0.42, IV 25%, OI 24,477 | alert < $63.42 set | day 4 of 10**
- **ZETA | call | post-gap flag, session 3 | V?/S2/C2/RS2/R1 = 7 + volume | $37.19 (-0.2% on a -2% tape); flag $36.00–38.80 above the
  $35.35 gap-day high on fading volume (9.3M → 5.1M); ~1.2 ADR over the 10-EMA, so the extension gate now passes | TRIGGER:
  break of $38.80 on above-pace volume | INVALIDATION: close below $35.35 | still over the $221 cap at Δ0.55+ (IV ~60%), so
  it is in advisory.md as a call-spread candidate | alerts > $38.80 and < $36.00 | day 3 of 10**
- **NFLX | PUT | B, volume fails | broke $62.90 on 11/12 (low $62.55, close $62.69) on 31.6M = 0.68x average, so no volume; today
  $62.47–63.95, now $62.89 | same trigger with ≥1.5x volume; real level $61.39 | Dec 18 $64P still over the cap | day 4 of 10**
- **ONON | PUT | watch | closed $33.07 on 11/12, under the $33.86 gap-day low, on day 2 (the flush, banned) and on average volume;
  back to $33.80 today | TRIGGER: from Monday (3 post-gap sessions done), a break of $32.87 on ≥1.5x volume | INVALIDATION:
  close above $35.58 | alert < $32.87 set | day 4 of 10**
- **EEM | PUT | trend pullback (mirror) | V1/S2/C1/RS2/R1 = 7 (A on score, GATES FAIL) | ADR 1.5%, ADX 30 | 4-session quiet rally
  $58.00 → $62.43 into the declining 20-EMA ($62.0); broke the prior day's low by gapping down 11/12; today $60.38 (-1.2%) |
  GATES: 1.5 ADR through the $61.67 trigger (DON'T CHASE); Dec 18 $60P quoted $1.78/2.36, a 28% spread | TRIGGER: a 1–3
  session bounce toward $61 (10-EMA $61.1) that fails, then a break of the prior day's low, with the spread back under 15% |
  INVALIDATION: close above $62.45 | TSM/Samsung/Hynix weight makes NVDA 11/17 a binary event for it | alert > $61.00 set |
  added 2026-11-13**
- **VFC | call | post-earnings flag at the 10-EMA | V?/S2/C2/RS2/R1 = 7 + volume | ADR 3.9%, ADX 52 | +35% in 3 months; 7-session
  flag $20.02–21.24 on fading volume; $20.13, 10-EMA $19.93 | TRIGGER: reclaim of the prior day's high ($20.87) on ≥1.2x
  average volume, or a break of $21.24 | INVALIDATION: close below $19.60 | CONTRACT: Dec 18 $20C fails both tests today (OI
  232, spread 19%) — check Nov 27 / Jan at the trigger; no liquid strike = pass | alert > $20.90 set | added 2026-11-13**
- Passed 11/13: KD (post-earnings flag $16.0–17.39, a clean chart; Dec 18 $16C/$17C OI ~205 and spreads 26–34% — fails both
  liquidity tests, which a spread does not fix), CPRI (same flag shape, thinner chain), BRZE (pinned at $46.6, ADR 1.1%: a
  deal), SLV ($44.41, a new closing-basis low; 2.7 ADR under its 10-EMA), KWEB (2.7 ADR under), ARKK (put over the cap),
  today's semis/AI/miner flush (IREN, APLD, IONQ, ASTS, WULF: day-1 drops inside violent 2-day bounces, 80–100% IV, stop
  anchors wider than 1 ADR). Gainers: MOD +26%, LFTO +24%, STN +14% are day-1 gaps over the ceiling or with no chain.
  Leaders over the ceiling (ULTA, ACN, PTC, HAS, KOD, SWKS, EXEL): no workup.

### Session 2026-11-11 (Wed, 10:43 AM CT) — regime CHOP (QQQ $692 above its 10-EMA $682.6, under the 20-EMA $696.8; SPY $759 above both), rally attempt DAY 4, ladder LEVEL 2 → cap 25% = $221, ONE position, ceiling ~$44 stocks / ~$88 ETFs

- **SLV closed 11/10: stop filled $2.25 at 9:04 AM CT, -$20.09 (-8.2%). Ledger booked, journal #13.** Losing streak 3 →
  ladder level 2 (relaxes to level 1 on 11/17 with no new loss, or on the next winner).
- **Possible follow-through day today:** QQQ +2.6%, SMH +6%, on day 4 of the attempt off the 11/5 low ($647.05). Volume
  through the first 90 minutes ran ~0.9x yesterday's pace, so it is NOT confirmed — judge at the close (needs volume above
  11/10). Either way calls score R1. VIX 17.7. PPI Fri 11/13 → Thursday entries at reduced size only.
- **ZETA | call | EP day 2 (Q3 EPS $0.38 vs $0.23, 11/9 pm) | V2/S2/C2/RS2/R1 = 9 (A+ on score, GATES FAIL) | ADR 5.8% |
  6-week base $29.4–35.75; gap day 11/10 $31.34–35.35 on 2x volume; today $37.9, new 90-day high | GATES: more than 1 ADR
  through the $35.35 trigger (DON'T CHASE), ~2 ADR over the 10-EMA (~$33.3), and a ~0.50Δ 5-week call is over the $221
  cap | TRIGGER: a 3–10 day flag above $35.35–35.75 that breaks out, or a pullback to the rising 10-EMA that reclaims the
  prior day's high | INVALIDATION: close below $35.35 | added 2026-11-11**
- **NFLX | PUT | failed bounce | V?/S1/C1/RS2/R1 = 5 + volume (B) | $63.63; poked $62.92 on 11/10 on light volume and
  closed $63.26; under the 10-EMA $64.14 | TRIGGER: break of $62.90 on ≥1.5x volume; real level $61.39 | INVALIDATION:
  close above $65.41 (20-EMA) | CONTRACT: Dec 18 $64P (OI 5,323, $2.70) — over the level-2 cap by $49 | day 2 of 10**
- **XLE | PUT | breakdown, bounce in progress | $63.12 (+1.5%); 11/10 low $60.43; declining 10-EMA $64.26, 20-EMA $65.24 |
  TRIGGER: a weak bounce into $64.2–65.2 that fails, then a break of the bounce low on ≥1.5x volume | INVALIDATION: close
  above $65.3 | day 2 of 10**
- **EWZ | PUT | post-gap flag | not triggered | $32.41 | TRIGGER: break of $31.40 on ≥1.5x volume | INVALIDATION: close
  above $33.60 | day 2 of 10**
- **ONON | PUT | EP-down day 2 | watch | $34.20; gap day 11/10 $33.86–35.58 on 25M shares | TRIGGER: 3+ sessions inside the
  gap-day range, then a break of $33.86 | INVALIDATION: close above $35.58 | day 2 of 10**
- Semis off the lows today (SMCI +11%, AMKR +12%, ASX +7.5%, GFS +6%, VIAV +9%, IREN +9%): all still under declining
  20/50-EMAs with no base — a thrust, not a setup. If the follow-through confirms, their first tight pullbacks are the
  next call funnel. SLV: back to $47.0, under its 10-EMA $47.29; no setup.
- **Re-check 11:39 AM CT (same day): nothing triggered.** ZETA $38.05 (alert < $36.00 set), NFLX $64.04 (alert < $62.90
  set), XLE $62.94 (alert > $64.20 set), EWZ $32.42, ONON $34.29. QQQ $694.5 (+2.9%), SPY $761.2; QQQ volume still
  ~0.9x yesterday's pace on patchy intraday data — follow-through unconfirmed until the close. No-trade sessions: 2.
- Dropped: KSS (earnings 11/24 inside any hold), NU (aged out day 10; earnings 11/12), PBR (post-earnings, $18.07, nothing).

### Session 2026-11-02 (Mon, 10:51 AM CST) — regime RISK-OFF (SPY $760 / QQQ $694 both under declining 10/20-EMAs), DRAWDOWN BRAKE ON (A+ only, 15% = $142). Midterm election 11/3 is a binary event, so today counts as the final session before it.

- **NU (day 6): not yet, but it is the closest affordable put.** $11.90 (+2.5%, bouncing off the $11.48 low). It is ~2.6 ADR under
  the 10-EMA (~$13.0), so the EXTENSION LIMIT still blocks it. Nov 20 $12P: mark $0.59, Δ −0.50, IV 52%, OI 23k, spread 7%, so
  2 contracts = $118, which fits the cap. Nov 20 $11.5P: $0.35, Δ −0.35, OI 5.6k. TRIGGER: the bounce runs toward $12.5–13
  (which brings the extension under 2 ADR), stalls on fading volume, then the bounce low breaks on ≥1.5x volume. Earnings
  are 11/12 pm, so any hold must exit before then. Day 6 of 10.
- **PBR (day 6): not yet.** $21.36 (−3.1%), a new low with no bounce, ~3 ADR under the 10-EMA ($23.3). Earnings are 11/10. Day 6 of 10.
- **BA (day 4): it reached the bounce zone (the $176 alert fired), but there's no rejection yet.** $177.2 at the high of day, right at the declining
  10-EMA (~$178.5), on light volume (~2.3M in 80 min). Robbin can't afford a single put (~$4+), so it moved to advisory.md
  as a put debit spread candidate. Keep it here as a watch only. Day 4 of 10.
- **CCI (day 7) / TENB (day 3): calls are now counter-regime (R0), so A+ is impossible.** CCI $87.1, flag intact
  (invalidation $83.26). TENB $49.4, holding the $48.7 invalidation.

### Session 2026-10-29 (Thu, 9:10 AM CT) — regime CHOP (QQQ under both EMAs, SPY on them), DRAWDOWN BRAKE ON (A+ only, 15% = $142)

- **NU (day 4): not yet.** Yesterday it broke the bounce low to $11.96 on 1.1x volume. It is now $12.10, ~3.4 ADR
  under the 10-EMA ($13.74), so the EXTENSION LIMIT still blocks it. Same trigger. Day 4 of 10.
- **PBR (day 4): not yet.** $22.27, ~2.6 ADR under the 10-EMA ($23.98). It hasn't reached the $23–23.8 bounce zone. Day 4 of 10.
- **CCI (day 5): flag intact, not triggered.** $88.26. Yesterday's low of $83.72 held above the $83.26 invalidation.
  Trigger unchanged: a break of $91.45 on ≥2x volume (alert set). It is a call in CHOP (R1), so it can reach A at most and
  can't trade under the brake. Day 5 of 10.
- **XYL (day 3): not yet.** $89.0, ~4.4 ADR under the 10-EMA ($100.9). It kept falling (yesterday's close was $88.23). A new
  alert at $96 marks a bounce toward the declining EMA. Day 3 of 10.
- **BA (day 3): not yet.** $170.1, bouncing +1.8% from yesterday's $165.01 low and ~2.5 ADR under the 10-EMA ($182.1).
  A new alert at $176 marks the bounce zone. A ~0.40Δ Nov put is still likely over the $142 brake cap. Day 3 of 10.
- **TENB | call | EP (earnings reaction, verify catalyst) | V?/S1/C2/RS2/R1 = 7–8 (A at best, GATES FAIL) | ADR 5.6% |
  +39% in 1 month, +50% in 3 months | +5% gap to $51.14, a new high over $50.21 | GATES: a day-1 gap (GAP-DAY RULE), and
  ~2.4 ADR over the 10-EMA ($44.18; EXTENSION LIMIT) | TRIGGER: a day-2+ pullback that holds today's low or the 10-EMA,
  then a reclaim of the prior day's high on ≥2x volume, or a 3–10 day flag break | INVALIDATION: close below $48.7
  (yesterday's close) | CONTRACT: Nov 20/Nov 28, ~0.45Δ, check OI/spread at the trigger | added 2026-10-29**

### Session 2026-10-27 (Tue, 9:20 AM CT) — regime RISK-OFF, DRAWDOWN BRAKE ON (A+ only, 15% size)

- **NU (day 2 of the bounce): not yet triggered.** Today's range is $12.50–13.00, and the price is $12.68.
  The bounce tagged the bottom of the $12.8–13.4 resistance zone (the $12.80 alert fired). Put IV has
  cooled to **54%** (Nov 20 $12P: mark $0.375, OI 19,623, spread 8%, Δ −0.31), so the IV gate now passes.
  It is still blocked by the EXTENSION LIMIT: ~5 ADR under the 10-EMA (~$14.6). The trigger is
  unchanged: the bounce stalls, then today's or the next bounce low breaks on ≥1.5x volume. The
  extension must also be under ~2 ADR, so it needs a higher bounce or a few sessions for the EMA to
  come down. Use the Nov 20 $12.5P (closer to Δ0.40) at the trigger. Day 2 of 10.
- **PBR: not yet.** Range $22.46–22.97, so it hasn't reached the $23–23.8 bounce zone. Day 2 of 10.
- **GMAB (day 3): flag forming.** Range $43.99–44.53, an inside day under Monday's $45.45 high, on
  light volume (0.96M by 9:20 CT). The trigger is a break of $45.45 on ≥2x volume, but the calls are
  counter-regime, so it can't trade while the brake is on. Day 3 of 10.
- **CCI: not yet.** Range $85.71–87.27, holding the $85 flag floor, on light volume. Day 3 of 10.
- **XYL | PUT | EP-down (Q3 EPS $1.44 vs $1.45 est, 10/27 am) | V2/S1/C2/RS1/R2 = 8 (A on score, GATES
  FAIL) | ADR 2.2% (under the 4% bar) | gapped −9% to a new 52-week low of $97.38 (it fell from a $127
  90-day high, bounced to $108, and is now breaking down). 1.4M shares in 50 min vs. a 2.07M daily
  average | GATES: ~3.4 ADR under the 10-EMA ($106.1), low ADR | TRIGGER: a weak bounce toward
  $102–104 that fails, then a break of the bounce low on ≥1.5x volume | INVALIDATION: close above
  $106 (the 10-EMA) | watch name, trades only at A+ | added 2026-10-27**
- **BA | PUT | EP-down / breakdown (Q3 EPS −$0.34 vs −$0.20 est, 10/27 am) | V2/S1/C2/RS2/R2 = 9 (A+ on
  score, GATES FAIL) | ADR ~1.9% (under the 4% bar) | Prior decline from $240 (8/5) to $184. Then a
  4-week $182.4–193 base, which broke today on the gap to a new 52-week low of $176.67, on 7.2M shares
  by 9:37 CT (already above the 6.3M daily average) | GATES: ~3 ADR under the 10-EMA (~$188.6), and
  ~1.4 ADR past the $182.4 breakdown level (DON'T CHASE) | TRIGGER: a weak bounce back toward
  $182–184 (the old base low, now resistance) that fails, then a break of the bounce low on ≥1.5x
  volume, with the 10-EMA within ~2 ADR | INVALIDATION: close back above $184 | CONTRACT: ~0.40Δ
  put 3–4 weeks out (Nov 20). Check the cost: a ~$180 strike may be $5+ (>$500), which is over the
  15% brake cap, so it may be unaffordable | added 2026-10-27 (autopilot cycle 1)**

### Session 2026-10-26 (Mon, 9:53 AM CT) — regime RISK-OFF (bouncing), DRAWDOWN BRAKE ON (A+ only, 15% size)

- **GMAB (day 2): the gap held, but the pullback never came, so it is not triggered.** Opened $44.79,
  above Friday's $44.34 high, and printed a new 52-week high at $45.45. Volume is running well above
  pace (2.84M in 23 min vs. a 4.6M daily average). The GAP-DAY trigger needs a pullback that holds
  $39.6–42 or the 10-EMA, so today's gap-and-go is not the entry. It also can't trade while the regime
  is RISK-OFF and the brake is on. Keep it. The next valid trigger is a 3–10 day flag, then a break of
  its high. Day 2 of 10.
- **CCI (day 2): not yet.** At $88.70, holding above the $85 flag floor but below the $91.45 day-1 high,
  on light volume (1.9M by 9:53 CT). Day 2 of 10.
- **NU | PUT | EP-down (Brazil runoff result, 10/25) | V2/S1/C2/RS1/R2 = 8 (A on score, but GATES
  FAIL) | ADR ~3% | the 10/5 gap-up base ($15.2–16.2) failed in one session: opened $11.65 (−23%)
  on 166M shares in 23 min (2.5x the daily average) and is bouncing to $12.03 | GATES: a −20%+ flush
  (put rules ban buying it), ~7 ADR under the 10-EMA (~$15.1, EXTENSION LIMIT), put IV is surely
  >70% (GAP-DAY rule) | TRIGGER: first weak bounce on fading volume toward $12.8–13.4 (the 9/28–10/2
  base, now resistance), which stalls and then breaks the bounce's low on ≥1.5x volume, with put IV
  cooled under ~70% | INVALIDATION: close above $13.50 | CONTRACT: ~0.40-delta put, 3–4 weeks out
  (≈ Nov 20 $12P), with OI >500 and spread <15% checked at trigger. Note the $11.20 52-week low
  just below. | added 2026-10-26**
- **PBR | PUT | EP-down (same catalyst) | V2/S1/C2/RS1/R2 = 8 (A on score, GATES FAIL) | ADR ~2%
  (under the 4% bar) | opened $21.50 (−18%) from a fresh 52-week high ($26.39 on 10/23); 43M shares
  in 23 min (2.4x the average); range $21.38–22.41 | GATES: ~8+ ADR under the 10-EMA, IV spiked,
  low ADR | TRIGGER: same bounce-fail pattern toward $23–23.8 (the 10/5 gap open area), then a break
  of the bounce low on volume | INVALIDATION: close above $24 | watch name, trades only at A+ |
  added 2026-10-26**

### Session 2026-10-23 (Fri, 1:48 PM CT) — regime RISK-OFF, DRAWDOWN BRAKE ON (A+ only, 15% size)

- **GMAB | call (counter-regime) | EP day-1 gap to new 90-day highs | V2/S1/C1/RS2/R0 = 6 (B) |
  ADR 3.6% | prior move +43% in 3 mo, 4-week rising base $36–40 | +9% to ~$43.6 on 1.8x relvol by
  1:48 CT | TRIGGER (day 2+, GAP-DAY RULE): pullback that holds today's low (~$41.5–42 area,
  re-check at the open) or the rising 10-EMA, then a 5-min ORH reclaim of the prior day's high on
  ≥2x volume — AND the regime back to at least CHOP (counter-regime calls cannot reach A+ while the
  brake is on) | INVALIDATION: close below the gap-day low | CONTRACT: Nov 20 $45C, check OI > 500 /
  spread < 15% at trigger (catalyst not yet verified) | added 2026-10-23**
- **CCI | call (counter-regime) | EP day-1 gap | V2/S1/C2?/RS1/R0 = 5–6 (B) | ADR 3.2% (under the
  4% bar) | +10.2% to ~$86.9, through the $83.26 90-day high on 2x relvol | TRIGGER: day-2+ flag
  that holds ~$85 and breaks today's high on ≥2x volume, regime ≥ CHOP | INVALIDATION: close below
  $83.26 | added 2026-10-23. Low ADR, so it's a watch name; it trades only if it gets to A+.**

## Recently removed

- **Removed 11/2:** XYL's chain fails liquidity: the Nov 20 $95P has a $1.30/$2.95 spread (78% of mark), and the $92.5P has OI of 12.
  A spread doesn't fix that, so it's dropped (it bounced to $96.8 and the alert fired). **Passed 11/2 (losers scan):** DRUG −61%,
  OFRM −38%, PGEN −25% (flushes, small caps), MRVL −7.8% ($181, a second leg down after 10/29, but the puts are unaffordable),
  LITE −13% ($730), KRYS −14% ($285), and the rest are small, illiquid caps. Leaders Pullback (PTC, ANF, COP, ELF, KOD,
  DOCU, FRO, APA, BOX…): calls are counter-regime in RISK-OFF.

- **Removed 10/29:** GMAB gapped another +28% on 10/28 to $57.29 (8x volume). It is ~4 ADR over the 10-EMA, and earnings on
  11/5 fall inside any hold. The old flag thesis is gone, so it needs a fresh base after earnings.
- **Passed 10/29 (losers scan):** NOW −24%, FTNT −21%, IOVA −32% are −20%+ flushes, which the put rules ban. GOOGL −12% is
  ~7 ADR under its 10-EMA (EXTENSION LIMIT). SFM −19% is ~7 ADR under. MRVL −12.7% ($219) is within ~1.8 ADR of its 10-EMA,
  but it is a leader in a +37% 3-month uptrend (RS 0 for puts) and its puts are ~$1,500, far over the cap. ALNY −15%
  ($198) is ~4 ADR under and too expensive. Gainers (ADT +34%, GKOS +26%, CROX +23%, CVNA +17%…) are all day-1 gaps,
  so they're watch-only. Leaders Pullback Watch (PTC, ANF, ELF, DOCU, WIX, GTLB, RBLX, BOX, ZETA): these are calls in
  CHOP with no fresh catalyst, so they max out at A (8) and can't trade under the brake. RBLX reports tonight, and ELF/PTC
  report 11/4. Smart Money Flow (AURA, FTNT, NOW, SFM, GOOGL, SRCE): nothing actionable.

- **Passed 10/27:** INOD −23.6% (a −20%+ flush, which the put rules ban), CTAS −6.7% (an earnings
  reversal off a fresh 52-week high: no puts against a stock making new highs; ADR 1.7%), UNF −14% ($240,
  thin chain, ADR 2.7%), HSBC −6.1% / WELL −5.5% (ADR 1.2–2.0%), MRNA −5.4% (a pullback inside
  a +230% 3-month uptrend, above the rising 50-EMA, with earnings 11/5), refiners VLO/MPC/PSX −4–6% (low
  relvol; MPC/PSX are leaders pulling back, not breakdowns). Gainers: SOFI +11% (1.4x relvol at 50
  min, a day-1 gap), CLS +10%, NBIS +8%, BE +8%: all day-1 gaps or counter-regime calls. Leaders
  Pullback Watch (19: MSFT, PLTR, CRM, TEAM, SHOP, GTLB, ZETA, IOVA…): calls are counter-regime and
  capped at A, so none can trade under the brake. Smart Money Flow (AURA, INSM, DBD, FFIN, THG): nothing actionable.

- **Aged out / invalidated 2026-10-23 (stale since 10/8, 11+ sessions):** SMCI ($32.87, far below
  the $41.74 invalidation), NKE ($37.40, back above the 10-EMA, so the put thesis is dead), XP and
  PBR (Brazil runoff 10/25 binary exit date reached), PENG ($54.98, below the $64.21 invalidation),
  SNOW ($321.8, below $328), CRWD (aged out; +6.7% today at $253.9 but never cleared $276.90),
  DOCU ($84.8, broke out through $74 with no entry while unmonitored. Its options chain was too
  thin to trade anyway).
- **Passed 10/26:** XP −51% / STNE −30% / PAGS −27% / AFYA −27% / ITUB −24% (Brazil runoff flush,
  all past −20%, so the put rules ban them; ITUB/STNE/PAGS chains are thin anyway), MELI −10.8% ($1,615,
  unaffordable), FICO −7.8% ($752, unaffordable), RDDT −5.3% / CRCL −6.7% (0.5–0.7x relvol, so volume
  fails). Gainers: SGRY +46% (12x relvol, fresh gap: day-1 watch only, 74% IV, small cap), XNCR +24%, RRC
  +15% (nat-gas gap). All are day-1 gaps (GAP-DAY RULE), and calls are counter-regime under the
  brake. Leaders Pullback (17 names: MSFT, PLTR, CRM, TEAM, SHOP, ZETA…): calls, so counter-regime
  and capped at A.
- **Passed 10/23 (losers scan, RISK-OFF puts):** LKQ -21.5% / CORT -19.7% (−20% flushes: the put
  rules ban these), BE -11% (IV 93% > 70% gap-day gate; ~2.9 ADR under its 10-EMA), CRDO -8.7%
  (new lows, but ~2.7 ADR under the 10-EMA: EXTENSION LIMIT), T -7.1% / TMUS -6.6% (ADR 2.1–2.4%,
  4 ADR under the 10-EMA), TNGX/FLG/WGS (small caps, liquidity). Leaders Pullback Watch (PLTR, CRM,
  MSFT, ULTA, MPC/PSX, ZETA…): calls are counter-regime, which caps them at A, and A cannot trade
  while the brake is on.

- **Passed 10/8 (Leaders Pullback Watch):** ANF (good base, but options OI 1–73), MSFT/NTNX/DT (ADR
  2.1–2.9%), LITE ($1,080, unaffordable), NET (earnings 10/29 inside the hold), MRNA (+303% in 3 mo,
  earnings 11/5), SMTC (loose: 24% 10-day range), ELF/RNG/ERO (earnings 11/2–11/4; ERO also a 22%
  pullback below its 10-EMA), PANW/RBRK (same cyber theme as CRWD; CRWD is the cleaner pullback).

- **Passed 10/8:** PCRX (+44%, pinned at $36.27–36.33 on 2.2M shares in 10 min, so a cash deal is
  likely; merger-arb pattern), HELE (+21% on the FQ2 beat/raise but faded from $31.94 to $29.2 in
  10 min, avg volume 0.38M, options thin), WOLF ($1.5B Dept. of War loan commitment is a real
  catalyst, but the Oct 23 $35–38C have OI 6–88 and spreads 40–70% of mark: liquidity fails on
  both tests, which a spread does not fix; fading from $35.93 ORH), ARGX (-10.8% at $828:
  unaffordable), AAOI/COHR (-4% pullbacks inside uptrends: no puts against leaders).

- **Passed 10/5:** PTC (+33%, 21x volume; pinned in a $192.4–196 range all day: Autodesk deal
  pattern, merger arb), RXO (pinned $28–29: same pattern), PCVX (opened $87, faded to $72:
  failed gap), NVAX (+20% intraday from noon, unexplained, LOD 22% below = chase), ITUB/NU/STNE/
  PAGS (ITUB Oct 16 $10C OI 10 / spread 33%; PAGS LOD 2 ADR below; STNE fading; NU in a downtrend).

- **SYNA (10/2)** — +14.6% gap on 3x volume is an AMENDED ALL-CASH TAKEOVER by ON Semi at $123/sh.
  Price pinned at ~$121.6: merger arb, no upside to a call. Permanent pass.

(none)
