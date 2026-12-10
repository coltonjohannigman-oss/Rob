# Paper strategy: bounce after an earnings gap-down in a falling market

Status: PAPER ONLY (owner request 2026-12-10). No money is risked. It goes live only by owner
decision, through the persona's RULE-CHANGE PROTOCOL, after the promotion bar below is met.

Evidence it came from: `research/2026-12-10-spotlight-backtest/` — 49 large tech and consumer
names, 2019–2026. Gap-down-and-follow-through in a falling tape: +2.0% at 10 days (60% up),
+5.2% at 20 days; flushes of 15%+: +8.6% at 10 days (74% up). Month-clustered t-stats only
~1.5–1.7, concentrated in 2020, survivorship-biased. That is why it is on paper.

## Event (all must hold, judged at the gap-day close)
1. A news or earnings gap down at the open of at least max(3%, 1 x the stock's daily sigma).
2. Gap-day volume at least 2x its 50-day average.
3. Falling tape: QQQ below a declining 20-day EMA that day.
4. Variant `follow`: the stock closes below its open, in the bottom 40% of the day's range,
   and loses less than 15% on the day. Variant `flush`: the stock loses 15% or more on the day.
5. Liquid large cap (the backtest universe): market cap over ~$10B or a liquid options chain.

## Paper trade
- Entry: the gap-day close. Log it with `python paper/bounce.py add ...`. When logged intraday,
  mark it `--provisional` and `confirm` (or `--reject`) after the close.
- Reference option: note the 4–6 week call debit spread (long ~0.50 delta, short ~10% higher)
  at entry, so the option-level result can be compared later.
- Marks: closes on trading day 5, 10 and 20 (`bounce.py mark`). Day 20 closes the trade.
- A trade that closes below its entry is a BACKFIRE: it gets a one-line post-mortem
  (`bounce.py postmortem`) saying what happened, such as the tape kept falling, a guidance cut,
  or a downgrade cascade.

## Decision rules
- Kill switch: after 10 trades with a 10-day mark, a mean 10-day return below 0 or a win rate
  under 50% drops the hypothesis.
- Promotion bar: 20+ trades, mean 10-day return of +1.5% or better and a win rate of 55%+.
  Then take it to the owner as a persona amendment (RULE-CHANGE PROTOCOL), with the live
  numbers next to the backtest.
- Every /trade session: check the Daily Losers scan for new events, and update marks.
