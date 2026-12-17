"""Daily-bar backtest of Robbin's breakout / breakdown setups and the 2026-12-17 chart checks.

What it tests (daily bars only, so the 5-min opening range and 30-min stop are approximated):
  PUT  breakdown: 10-EMA < 20-EMA, prior close < 10-EMA, today's low breaks the lowest low of
       the prior N sessions. Entry at that level (or the open, if it gapped through).
  CALL breakout: the mirror (10 > 20, prior close > 10-EMA, today's high breaks the N-day high).
  Gates applied to every signal (as in brain.py): EXTENSION <= 2 ADR from the 10-EMA at entry,
  day volume >= VOL_MULT x 20-day average (NOTE: uses the full day's volume = mild lookahead;
  live, volume pace is read intraday).
  Exit: stop = entry +/- STOP_ADR x ADR, triggered on a daily CLOSE beyond it (exit at that close;
  the 30-min-close rule live is somewhat tighter). Target = TARGET_R x risk, touched intraday.
  Time stop after MAX_DAYS sessions (exit at close).
Results are in R = (underlying P&L) / (initial risk). Options P&L roughly scales with this.

Chart-check flags (each signal is tagged; nothing is excluded, so each check can be judged):
  rsi        RSI(14) of the prior close: put < 35 / call > 75 -> FAIL
  run        consecutive prior closes in the trade direction >= 4 (entry = 5th+ day) -> FAIL
  level      a prior swing low (put) / high (call) from 11-60 sessions back lies between the entry
             and stop + 0.3 ADR, i.e. the stop does not clear the broken level by 0.3 ADR -> FAIL
  market     put: SPY, QQQ or IWM closed within 1% above a 60-day swing low; call: within 1%
             below a 60-day swing high -> FAIL
Survivorship bias: the universe is today's liquid names (no delisted losers). Treat absolute
numbers with caution; the comparison between pass/fail buckets is the point.

Usage: python backtest/backtest.py [--stop 0.5] [--target 2] [--lookback 10] [--vol 1.2] [--days 15]
"""
import argparse, csv, glob, os
from statistics import mean

HERE = os.path.dirname(os.path.abspath(__file__))


def load(sym_path):
    rows = list(csv.DictReader(open(sym_path)))
    return [dict(date=r["date"], o=float(r["open"]), h=float(r["high"]), l=float(r["low"]),
                 c=float(r["close"]), v=float(r["volume"])) for r in rows]


def ema(vals, n):
    k, out, e = 2 / (n + 1), [], None
    for x in vals:
        e = x if e is None else x * k + e * (1 - k)
        out.append(e)
    return out


def rsi(closes, n=14):
    out = [None] * len(closes)
    if len(closes) <= n:
        return out
    g = sum(max(closes[i] - closes[i - 1], 0) for i in range(1, n + 1)) / n
    l = sum(max(closes[i - 1] - closes[i], 0) for i in range(1, n + 1)) / n
    out[n] = 100 - 100 / (1 + g / l) if l else 100
    for i in range(n + 1, len(closes)):
        d = closes[i] - closes[i - 1]
        g = (g * (n - 1) + max(d, 0)) / n
        l = (l * (n - 1) + max(-d, 0)) / n
        out[i] = 100 - 100 / (1 + g / l) if l else 100
    return out


def swing_points(bars, k=3):
    """Indices of swing lows / highs: extreme within +/-k bars."""
    lows, highs = set(), set()
    for i in range(k, len(bars) - k):
        win = bars[i - k:i + k + 1]
        if bars[i]["l"] == min(b["l"] for b in win):
            lows.add(i)
        if bars[i]["h"] == max(b["h"] for b in win):
            highs.add(i)
    return lows, highs


def prep(bars):
    c = [b["c"] for b in bars]
    e10, e20 = ema(c, 10), ema(c, 20)
    r = rsi(c)
    adr, vavg = [None] * len(bars), [None] * len(bars)
    for i in range(20, len(bars)):
        w = bars[i - 20:i]
        adr[i] = mean((b["h"] - b["l"]) for b in w)  # dollar ADR of the prior 20 sessions
        vavg[i] = mean(b["v"] for b in w)
    lows, highs = swing_points(bars)
    return dict(e10=e10, e20=e20, rsi=r, adr=adr, vavg=vavg, lows=lows, highs=highs)


def market_flags(index_data):
    """date -> (near_support, near_resistance) using SPY/QQQ/IWM closes vs 60-day swing points.
    Swing points need 3 bars on each side to confirm, so only points >= 3 bars old are used."""
    flags = {}
    for bars, p in index_data:
        for i in range(63, len(bars)):
            c = bars[i]["c"]
            sup = [bars[j]["l"] for j in p["lows"] if i - 60 <= j <= i - 3]
            res = [bars[j]["h"] for j in p["highs"] if i - 60 <= j <= i - 3]
            ns = any(0 <= (c / s - 1) <= 0.01 for s in sup)
            nr = any(0 <= (1 - c / r) <= 0.01 for r in res)
            a, b = flags.get(bars[i]["date"], (False, False))
            flags[bars[i]["date"]] = (a or ns, b or nr)
    return flags


def rel_strength(bars, prev, qqq_c, qqq_dates, qqq_pos, n=63):
    """Stock's n-day return minus QQQ's over the same dates (None if unavailable)."""
    if prev < n:
        return None
    d0, d1 = bars[prev - n]["date"], bars[prev]["date"]
    if d0 not in qqq_c or d1 not in qqq_c:
        return None
    return (bars[prev]["c"] / bars[prev - n]["c"]) - (qqq_c[d1] / qqq_c[d0])


def run(args):
    files = sorted(glob.glob(os.path.join(HERE, "data", "*.csv")))
    data = {os.path.basename(f)[:-4]: load(f) for f in files}
    idx = [(data[s], prep(data[s])) for s in ("SPY", "QQQ", "IWM") if s in data]
    mkt = market_flags(idx)
    # regime: QQQ prior close vs its 10- and 20-EMA (brain.py MARKET REGIME)
    regime = {}
    if "QQQ" in data:
        qb, qp = data["QQQ"], prep(data["QQQ"])
        for k, bq in enumerate(qb):
            up = bq["c"] > qp["e10"][k] and bq["c"] > qp["e20"][k]
            dn = bq["c"] < qp["e10"][k] and bq["c"] < qp["e20"][k]
            regime[bq["date"]] = "on" if up else "off" if dn else "chop"
    qqq_c = {bq["date"]: bq["c"] for bq in data.get("QQQ", [])}
    qqq_dates = [bq["date"] for bq in data.get("QQQ", [])]
    qqq_pos = {d: k for k, d in enumerate(qqq_dates)}
    trades = []
    for sym, bars in data.items():
        p = prep(bars)
        i, n = 61, len(bars)
        while i < n - 1:
            prev = i - 1
            adr = p["adr"][i]
            if adr is None or adr <= 0:
                i += 1
                continue
            lo_n = min(b["l"] for b in bars[i - args.lookback:i])
            hi_n = max(b["h"] for b in bars[i - args.lookback:i])
            b = bars[i]
            vol_ok = b["v"] >= args.vol * p["vavg"][i]
            side = None
            if args.setup == "breakout":
                if (p["e10"][prev] < p["e20"][prev] and bars[prev]["c"] < p["e10"][prev]
                        and b["l"] < lo_n and vol_ok):
                    side, entry = "put", min(lo_n, b["o"])
                elif (p["e10"][prev] > p["e20"][prev] and bars[prev]["c"] > p["e10"][prev]
                        and b["h"] > hi_n and vol_ok):
                    side, entry = "call", max(hi_n, b["o"])
            else:  # pullback: leader dips into the rising 10-EMA / laggard bounces into the falling one
                pb = bars[prev]
                chg63 = pb["c"] / bars[prev - 63]["c"] - 1 if prev >= 63 else 0
                light = mean(x["v"] for x in bars[prev - 2:prev + 1]) < p["vavg"][prev]
                if (p["e10"][prev] > p["e20"][prev] and pb["c"] > p["e20"][prev]
                        and pb["l"] <= p["e10"][prev] + 0.5 * adr and chg63 >= args.trend
                        and light and b["h"] > pb["h"]):
                    side, entry = "call", max(pb["h"], b["o"])
                elif (p["e10"][prev] < p["e20"][prev] and pb["c"] < p["e20"][prev]
                        and pb["h"] >= p["e10"][prev] - 0.5 * adr and chg63 <= -args.trend
                        and light and b["l"] < pb["l"]):
                    side, entry = "put", min(pb["l"], b["o"])
            if not side:
                i += 1
                continue
            sgn = -1 if side == "put" else 1
            # EXTENSION gate: distance from the prior 10-EMA, in ADR
            ext = sgn * (entry - p["e10"][prev]) / adr
            if ext > 2:
                i += 1
                continue
            risk = args.stop * adr
            stop = entry - sgn * risk
            target = entry + sgn * args.target * risk
            # --- chart-check flags (all from data known before entry) ---
            r_ = p["rsi"][prev]
            f_rsi = r_ is not None and ((side == "put" and r_ < 35) or (side == "call" and r_ > 75))
            run_len, j = 0, prev
            while j > 0 and sgn * (bars[j]["c"] - bars[j - 1]["c"]) > 0:
                run_len += 1
                j -= 1
            f_run = run_len >= 4
            pts = p["lows"] if side == "put" else p["highs"]
            lvls = [bars[k]["l"] if side == "put" else bars[k]["h"]
                    for k in pts if i - 60 <= k <= i - 11]
            lo_b, hi_b = sorted((entry, stop - sgn * 0.3 * adr))
            f_level = any(lo_b < L < hi_b for L in lvls)
            ms, mr = mkt.get(bars[prev]["date"], (False, False))
            f_mkt = ms if side == "put" else mr
            # --- simulate ---
            exit_px, exit_i, why = None, None, None
            for k in range(i, min(i + args.days, n)):
                bk = bars[k]
                if sgn * (target - (bk["l"] if side == "put" else bk["h"])) <= 0:
                    exit_px, exit_i, why = target, k, "target"
                    break
                if sgn * (stop - bk["c"]) >= 0:
                    exit_px, exit_i, why = bk["c"], k, "stop"
                    break
            if exit_px is None:
                exit_i = min(i + args.days, n) - 1
                exit_px, why = bars[exit_i]["c"], "time"
            R = sgn * (exit_px - entry) / risk
            trades.append(dict(sym=sym, date=b["date"], side=side, R=R, why=why, rsi=r_, run=run_len,
                               f_rsi=f_rsi, f_run=f_run, f_level=f_level, f_mkt=f_mkt,
                               days=exit_i - i + 1, ext=ext,
                               regime=regime.get(bars[prev]["date"], "?"),
                               rs=rel_strength(bars, prev, qqq_c, qqq_dates, qqq_pos)))
            i = exit_i + 1  # one position per symbol at a time
    return trades


def summarize(ts, label):
    if not ts:
        return f"{label:<38} n=0"
    Rs = [t["R"] for t in ts]
    w = [r for r in Rs if r > 0]
    l = [r for r in Rs if r <= 0]
    pf = (sum(w) / -sum(l)) if l and sum(l) < 0 else float("inf")
    return (f"{label:<38} n={len(ts):>5}  win {len(w) / len(ts):5.1%}  avg {mean(Rs):+.3f}R  "
            f"avgW {mean(w) if w else 0:+.2f}  avgL {mean(l) if l else 0:+.2f}  PF {pf:4.2f}")


def report(trades, args):
    print(f"SETUP: {args.setup}")
    print(f"Params: stop {args.stop} ADR on daily close | target {args.target}R | breakout of "
          f"{args.lookback}-day extreme | volume >= {args.vol}x | time stop {args.days} sessions")
    for side in ("put", "call"):
        ts = [t for t in trades if t["side"] == side]
        print(f"\n=== {side.upper()} {'breakdowns' if side == 'put' else 'breakouts'} ===")
        print(summarize(ts, "ALL signals"))
        for f, name in (("f_rsi", "RSI check"), ("f_run", "run-length check"),
                        ("f_level", "level/stop-room check"), ("f_mkt", "market-context check")):
            print(summarize([t for t in ts if not t[f]], f"  {name}: PASS"))
            print(summarize([t for t in ts if t[f]], f"  {name}: FAIL"))
        allpass = [t for t in ts if not (t["f_rsi"] or t["f_run"] or t["f_level"] or t["f_mkt"])]
        anyfail = [t for t in ts if (t["f_rsi"] or t["f_run"] or t["f_level"] or t["f_mkt"])]
        print(summarize(allpass, "ALL FOUR PASS"))
        print(summarize(anyfail, "ANY CHECK FAILS"))
        for rg in ("on", "chop", "off"):
            print(summarize([t for t in ts if t["regime"] == rg], f"  QQQ regime {rg}"))
        for lo_, hi_ in ((0, 30), (30, 35), (35, 40), (40, 50), (50, 60), (60, 70), (70, 75), (75, 101)):
            print(summarize([t for t in ts if t["rsi"] is not None and lo_ <= t["rsi"] < hi_],
                            f"  RSI {lo_}-{hi_}"))
        rs_ts = sorted([t for t in ts if t["rs"] is not None], key=lambda t: t["rs"])
        q = len(rs_ts) // 5
        for qi in range(5):
            chunk = rs_ts[qi * q:(qi + 1) * q] if qi < 4 else rs_ts[4 * q:]
            if chunk:
                print(summarize(chunk, f"  RS quintile {qi + 1} ({chunk[0]['rs']:+.0%}..{chunk[-1]['rs']:+.0%})"))
        by = {}
        for t in ts:
            by.setdefault(t["date"][:4], []).append(t)
        for y in sorted(by):
            print(summarize(by[y], f"  year {y}"))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stop", type=float, default=0.5, help="stop distance in ADR")
    ap.add_argument("--target", type=float, default=2.0, help="target in R")
    ap.add_argument("--lookback", type=int, default=10, help="N-day high/low breakout")
    ap.add_argument("--vol", type=float, default=1.2, help="day volume vs 20-day avg")
    ap.add_argument("--days", type=int, default=15, help="time stop in sessions")
    ap.add_argument("--csv", help="write every trade to this CSV")
    ap.add_argument("--setup", default="breakout", choices=["breakout", "pullback"])
    ap.add_argument("--trend", type=float, default=0.15, help="pullback: min 63-day move (leader/laggard)")
    a = ap.parse_args()
    tr = run(a)
    report(tr, a)
    if a.csv:
        with open(a.csv, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(tr[0].keys()))
            w.writeheader()
            w.writerows(tr)
