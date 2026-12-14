# Personal Account Advisory Log

Ideas for the owner's personal Level 3 account. Robbin never executes these — the owner
places every order manually. Maintained by `/personal`; candidates are handed over by
`/trade` and `/autopilot`.

---

## Candidates

Setups Robbin's own sessions scored well but could not trade for a spread-fixable reason
(e.g. IV spiked past the buying gate). `/personal` re-checks these live and drops them after
5 sessions or on invalidation.

Format: **date | ticker | direction | score (V/S/C/RS/R = total) | why Robbin couldn't trade it | suggested structure**

- 2026-11-13 | ZETA | call | V?/S2/C2/RS2/R1 = 7 + volume (not yet triggered) | post-earnings flag $36.00–38.80 above the $35.35 gap-day high, $37.19; a Δ0.55+ single call at ~60% IV costs more than Robbin's $221 level-2 cap | Dec call debit spread (e.g. $37/$42) on a break of $38.80 on above-pace volume. Invalidation: close below $35.35.
- 2026-11-02 | BA | put | V1/S1/C2/RS2/R2 = 8 (not yet triggered) | bounced to $177 (10/29 low $165) into its declining 10-EMA (~$178.5), just under the $182.4 old-base resistance, on light volume. A ~0.40Δ Nov 20 put costs ~$4+ (>$400), well over Robbin's $142 brake cap | Nov 20 put debit spread (e.g. $175/$165) on a rejection at $178–182, then a 5-min ORL break on ≥1.5x volume. Invalidation: close above $184. Election 11/3 is a binary event.

All from the 2026-09-27 prep. Scores assume the trigger fires with ≥2x volume; none is live yet.
Robbin can't trade any of them because a single 2–4 week call costs more than 30% of his account.

- 2026-09-27 | PLTR | call | S2/C1/RS2/R2 (+V) | ~$190 stock | 3-day flag $188.24–194.68 at the
  all-time high, volume drying up (0.50x) | call debit spread; trigger ORH > $194.68
- 2026-09-27 | ANET | call | S2/C1/RS2/R2 (+V) | ~$207 stock | 3-week base, pivot $212.00,
  ~4% under the high, volume drying up | call debit spread; trigger ORH > $212.00
- 2026-09-27 | INTC | call | S2/C1/RS2/R2 (+V) | ~$123 stock | +34% in 3 weeks, then a 4-day flag
  $119.44–127.44; Pelosi share + call buys disclosed 8/24 | call debit spread; trigger > $127.44
- 2026-09-27 | BE | call | S1/C1/RS2/R2 (+V) | ~$289 stock | closed near the $292.72 pivot; wide
  swings (ADR 6.5%); Pelosi buys disclosed 8/24 | call debit spread; trigger > $292.72
- 2026-09-27 | DELL | call | S1/C1/RS2/R2 (+V) | ~$563 stock | volatile 530–595 range, pivot
  $595.51 | call debit spread; trigger > $595.51
- 10/2 re-check (9:20 CT): none triggered — PLTR $192.19 (< $194.68; owner holds a Nov 6 $210C
  instead), ANET $205.43 (< $212), INTC $124.57 (< $127.44), BE $289.19 (< $292.72), DELL $563 (< $595.51).
  Session 5 of 5 — all expire after today's close unless triggered.
- 10/5: all five 9/27 candidates expired (session 5 of 5 was 10/2, none triggered) — dropped.
  /trade 10/5 handed over nothing: XP/ITUB failed on open interest, which a spread does not fix.
- Watch, not a candidate: MU reports Wed after close (EPS est. $31.50). A post-earnings credit
  spread becomes possible Thursday if the reaction holds a level on volume.

## Ideas

Every idea `/personal` presents, with its outcome once the owner reports it — this is how the
advisory side's quality gets measured.

Format: **date | structure (strikes / expiries / qty) | debit or credit | max loss / max gain | grade | outcome**

- 2026-10-02 | SOFI covered call: sell 1 Nov 20 $19C against 100 sh (cost $18.10) | credit ~$0.39 ($39) |
  no added loss risk; caps shares at $19 (+$90 + $39 if called) | A (income) | pending owner
- 2026-10-02 | PLTR management: convert held Nov 6 $210C (paid $6.90) to a 210/230 call spread by
  selling 1 Nov 6 $230C at ~$3.20 | credit ~$3.20 | at-risk $690 -> ~$370; max value $20 (~$1,630 gain
  from $3.70 net) | management (earnings 11/2 pm inside expiry) | pending owner
- 2026-10-05 | status: SOFI covered call NOT placed; PLTR conversion NOT placed (no orders on ••••1866 since 10/1).
- 2026-10-05 | ACN management: 10 sh bought 10/1 @ $216.70 on the earnings gap; gap FAILED (gap-day low
  $211.04 broke 10/2; $194.78 now, 60% of the $183.37->$216 gap retraced) | sell 10 sh at ~$194.80 =
  -$219 realized (-4.9% of acct), or hard stop at $183 (gap fill, -$337 total) | management: SELL |
  pending owner
- 2026-10-05 | SOFI covered call (re-quoted): sell 1 Nov 20 $19C vs 100 sh (cost $18.10, now $16.08) |
  credit ~$0.34 ($34; bid .34/ask .35, OI 9,989, delta 0.22, 46 DTE) | no added loss risk; caps at $19
  (+$90 + $34 if called); SOFI earnings 10/27 inside expiry | A (income) | pending owner
- 2026-10-05 | PLTR management (re-quoted): sell 1 Nov 6 $230C @ ~$2.25 against held $210C (mark $5.63,
  -18.5%) | credit $2.25 -> net basis $4.65, max value $20 (max gain $1,535), BE $214.65; theta drops
  from -$17.84/day to -$6.11/day | exit if PLTR closes < $184.81 (flag low) or the $210C < ~$4.85 (-30%);
  earnings ~11/2 pm inside expiry | management: CONVERT if holding into earnings | pending owner
- 2026-10-05 | no new A+ idea: the 2% max-loss rule ($89 on a $4,458 account) rules out every scanned
  spread (e.g. NKE post-earnings bear call 35/37.5 would need a $1.61 credit to fit) | pass
- 2026-10-08 | PENG re-check (owner asked, 8:43 CT; PENG $74.22, day 3 of the FQ4 EP, range $70.40–74.20,
  10/7 high $76.10) | Oct 16 75/85 call spread ~$2.63 ($263, max gain $737, BE $77.63); Oct 16 80/85 ~$1.03
  ($103, max gain $397, BE $81.03); Nov 20 80/90 ~$2.80 ($280; OI under 300, legs 11-35% wide) | 2% max-loss
  rule = $88 on $4,395; every viable structure exceeds it. The 10/7 idea from the divergent branch (2x 75/85 =
  $650, 14.7% of account) broke this rule | B: thesis intact, entry mid-range (not the $66-70 pullback, not a
  volume break of $76.10) | PASS for now; re-check on either trigger
- 2026-10-08 | OUTCOMES (from ••••1866 order history): ACN 10 sh SOLD 10/5 @ $194.69 = -$220.15 realized (idea
  followed). PLTR conversion PLACED 10/5 (sold Nov 6 $230C @ $2.24), then the 210/230 spread was CLOSED 10/7 for a
  $3.45 credit: $690 - $224 - $345 = -$121 net on the PLTR trade. SOFI Nov 20 $19C limit $0.35 placed 10/5, unfilled,
  cancelled at the close.
- 2026-10-08 | SOFI covered call (re-quoted, 8:49 CT, SOFI $15.40, 100 sh @ $18.10): sell 1 Nov 20 $19C @ ~$0.24
  ($24; bid .24/ask .25, OI 11,550, delta 0.17) or $18C @ ~$0.37 ($37; OI 16,397, delta 0.24, $0.10 under cost
  basis) | no added loss risk; earnings 10/27 inside expiry | B (income) | pending owner
- 2026-10-08 | SMCI Oct 30 46/49 call debit spread, CONDITIONAL on the 5-min ORH break of $45.77 with ≥2x volume
  (quoted 8:49 CT with SMCI at $43.4: $0.815 net = $81.50, max gain $218.50, BE $46.82; cap the debit at $0.88 =
  2% rule) | earnings 11/3 (unverified) falls after expiry | B (V0/S1/C1/RS2/R2 = 6; 8 = A on the trigger;
  IV 68% does not meet the debit-spread A+ "IV > 80%" bar) | watch
- 2026-10-08 | Credit-spread scan EMPTY by construction: credit ≥ 1/3 width means max loss = 2/3 width, so the 2%
  cap ($88) needs width ≤ $1.32, and the Nov 20 monthlies are $2.50/$5 wide. Checked: NKE 37.5/40 bear call
  ($0.37 credit, max loss $214, 15% of width), LW 45/42.5 bull put ($0.55, $195, legs 74% wide, OI 33), STZ
  115/110 bull put ($1.50, $350 = 8%, 30% of width) | pass
- 2026-10-08 | RULE CHANGE (owner): max loss per idea raised from 2% to 6% (~$264 on $4,395). The total cap across
  open advisory positions stays at 6%, so one full-size idea uses the whole risk budget.
- 2026-10-26 | OUTCOMES (from ••••1866 order history, not advisory ideas unless noted): T Nov 20 $22P x4 bought 10/9 @
  $0.79 ($316), sold 10/13 (1 @ $0.54, 3 @ $0.43 = $183) = -$133. SOFI Nov 20 $18C sold 10/9 @ $0.41, bought back 10/15
  @ $0.18 = +$23 (the logged covered-call idea, struck $1 lower). SOFI position is now 200 sh @ $16.16. MU 905/895 bull
  put attempts all cancelled. NVDA Nov 13 215/205 bull put spreads: 1 opened 10/15 @ $3.40 credit, 1 added 10/23 @
  $4.30 credit.
- 2026-10-26 | SNAPSHOT (10:00 CT): account $3,903, cash $1,622, BP $2,786. SOFI 200 sh = ~$2,920, 75% of the account,
  -$312 unrealized; SOFI earnings are Tue 10/27 AM.
- 2026-10-26 | NVDA management: 2x Nov 13 215/205 bull put spread (credit $7.70 total). Spread mark is $3.08 (215P 5.80/5.90,
  205P 2.74/2.80), so $616 to close = +$154 (20% of max profit). Max loss $1,230 = 31.5% of the account, 5x the 6% cap;
  18 DTE (past the 21-DTE review). Short strike is $2 under spot (delta -0.43). NVDA is in a downtrend from the $243 10/6 high,
  with the regime RISK-OFF and support at $210.18 (10/23 low). Earnings 11/17 pm, after expiry | CLOSE BOTH as one 2-lot
  spread order at ~$3.05 net debit (work $3.00 to $3.10) on today's +3% bounce. Minimum: close 1 (max loss -> $615). Hard
  exit if NVDA trades < $210 | management: CLOSE | pending owner
- 2026-10-26 | SOFI management: 2x Oct 30 $17C short (covered by 200 sh), sold @ $0.20 ($40). Mark $0.075 (bid .07/ask .08,
  OI 18,558), so 62% of max profit is captured; earnings tomorrow AM | buy back at ~$0.07-0.08 ($14-16) per the 50% rule,
  which frees the shares to sell a fresh Nov call after earnings when the level is known. Holding is also low-risk: an
  assignment at $17 is above the $16.16 cost | management: CLOSE (mild) | pending owner
- 2026-10-26 | No new ideas: the NVDA spread's $1,230 max loss already uses ~5x the 6% total advisory cap ($234). Nothing new
  fits until it is closed. Brazil EP-down puts (NU/PBR) are on Robbin's pipeline; spreads don't fix their extension gate | pass
- 2026-10-28 | OUTCOMES (from ••••1866 order history): SOFI Oct 30 $17C x2 BOUGHT BACK 10/26 @ $0.07 + $0.08 ($15) vs
  $40 sold = +$25 (the logged idea, followed). After earnings, sold 2x Nov 20 $17C 10/27 @ $0.62 ($124 credit).
- 2026-10-28 | SNAPSHOT (8:39 CT): account $4,521 (+$618 since 10/26), cash $1,794, BP $3,130. SOFI 200 sh @ $16.16, now
  $17.07 = $3,413 (+$181). Short 2x Nov 20 $17C: mark $0.875 ($175 to close), -$51 vs the $124 credit; delta 0.54, now ITM.
  If called at $17: +$168 on shares + $124 = +$292 max. NVDA 2x Nov 13 215/205 bull put (credit $770): 215P 4.25/4.40,
  205P 1.80/1.84, so the spread mark is ~$2.50 ($501 to close) = +$269 (35% of max). NVDA $219.51, $4.51 above the short
  strike; 16 DTE; max loss is still $1,230 = 27% of the account (4.5x the 6% cap).
- 2026-10-28 | NVDA management: CLOSE both as one 2-lot spread at ~$2.50 net debit (work $2.45 to $2.60) = about +$270 locked.
  That's a better exit than the 10/26 rec ($616 to close) after NVDA's bounce to $219.5. Minimum: close 1. Hard exit stays at
  NVDA < $210 | management: CLOSE | pending owner
- 2026-10-28 | SOFI covered call: HOLD. It's a covered short, and assignment at $17 is a +$292 outcome. Only act if the owner
  wants to keep the shares above $17 (roll up/out) | management: HOLD | pending owner
- 2026-11-02 | OUTCOMES (from ••••1866 order history): the 10/28 NVDA close order (2-lot 215/205 at $2.40 debit) was placed but
  went UNFILLED and was cancelled at the 10/28 close. The spread is still open. SOFI 2x Nov 20 $17C are still short (sold 10/27 @ $0.62).
- 2026-11-02 | SNAPSHOT (11:00 CT): account $3,984, cash $1,799, BP $3,140. SOFI 200 sh @ $16.16, now $17.37 = $3,474 (+$242),
  87% of the account. Regime RISK-OFF (QQQ $694 / SPY $760 under declining 10/20-EMAs). Election 11/3 is a binary event.
- 2026-11-02 | NVDA management: the HARD EXIT has TRIGGERED. NVDA closed $204.64 on 10/30 (low $200.92), below the $210 line, and is $207.04 now.
  2x Nov 13 215/205 bull put: 215P 10.30/10.45 (mark 10.375), 205P 4.85/5.00 (mark 4.925), so the spread mark is $5.45 = $1,090 to
  close vs the $770 credit = -$320 (-8% of the account). Holding risks another ~$910 (max loss $1,230). 11 DTE, short leg $8 ITM
  (early-assignment risk is low while it carries ~$2.40 of extrinsic, but it rises into expiry). The election is tomorrow | CLOSE both now as one
  2-lot spread order at ~$5.45 net debit (work $5.40 to $5.55); never leg out | management: CLOSE | pending owner
- 2026-11-02 | SOFI covered call: HOLD. The short 2x Nov 20 $17C has a mark of $0.99 ($198 to close, -$74 vs the $124 credit), delta 0.60, ITM,
  18 DTE. It's a covered short with no dividend, and assignment at $17 = +$168 on shares + $124 = +$292. Act only to keep the shares (a roll up/out
  for a credit) | management: HOLD | pending owner
- 2026-11-02 | BA Nov 20 175/165 put debit spread (from Robbin's candidates), CONDITIONAL: only on a rejection at $178–182, then a 5-min
  ORL break on ≥1.5x volume. Quoted 11:00 CT with BA at $177.2: 175P 3.75/4.00 (OI 7,401), 165P 1.11/1.23 (OI 5,114), so $2.70 net
  = $270 max loss, $730 max gain, BE $172.30, debit 27% of width. Invalidation: close above $184 | B (V1/S1/C2/RS2/R2 = 8 on the
  trigger; IV 32% does not meet the "IV > 80%" debit-spread A+ bar; $270 > the $239 6% cap, and the NVDA spread already uses the whole
  advisory risk budget) | watch only

---

## Savings & retirement accounts review — 2026-12-14 11:31 AM CT (owner asked from /trade; advice only, Robbin cannot trade these)

| Account | Value | Cash | Unrealized | Main issue |
|---|---|---|---|---|
| Roth IRA (••7501) | $2,040 | $26 | +$72 (+3.7%) | 20 positions; ~55% tech/AI (QQQ, VGT, SMH, CIBR, CHAT, NVDA, META, PLTR, VONG, IBM); SPY and VOO duplicate each other |
| Emergency Fund (••6977) | $1,449 (+$60 pending) | $3 | -$26 (-1.8%) | only 44% in T-bill ETFs (SGOV, USFR); 56% equities including GDX (-12%), which is mismatched for emergency money |
| Car (••6977→••7279) | $1,027 (+$42 pending) | $6 | -$23 (-2.4%) on stocks | 62% in two single stocks (AMZN, NFLX) + QQQ + ~$85 crypto; risky if the purchase is within ~2 years |
| House Fund (••6106) | $298 | $0.47 | -$26 (-8.0%) | six small single stocks (AMZN, VYM, AMD -21%, AAPL, F -19%, SOFI -29%) |

Suggestions given (owner executes manually): Emergency → move GDX, QQQ, SCHD and VYM into SGOV/USFR (or cash sweep); taxable, so the losses are harvestable (watch wash sales).
Car / House → match the risk to the time horizon: money needed within ~2-3 years goes to T-bills; consolidate single stocks into one broad fund only if the horizon is 5+ years.
Roth → consolidate into ~4-5 funds (one US total-market/S&P core, international, optional dividend + growth tilt); sell inside the Roth is tax-free; invest the idle cash; 2026 contribution room until 2027-04-15.
Note: the agent account's open SLV put spread is bearish metals while the Emergency Fund holds GDX (bullish miners); they partially offset.
