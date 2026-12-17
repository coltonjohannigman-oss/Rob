"""Chart scanner — finds setups FORMING on the daily chart, so trades are found from the chart
instead of only vetting names the movers' scanners surface (owner directive 2026-12-17).

Run each session after refreshing backtest/scan_data (see .claude/commands/trade.md step 6):
    python backtest/chartscan.py [--data backtest/scan_data] [--ceiling-stock 180] [--ceiling-etf 360]

Setups it looks for on the LAST bar (each with trigger, stop, target, reward:risk):
  CALL pullback   10>20 EMA, close above the 20-EMA, low tagged the 10/20-EMA area
                  (within 0.5 ADR), light volume (3-day avg < 20-day avg).
                  Trigger = last bar's high.
  CALL base       10>20 EMA, last 10 bars span < 2.5 ADR (tight), close within 1 ADR of the
                  20-day high. Trigger = the 20-day high.
  PUT bounce      10<20 EMA, close below the 20-EMA, high tagged the falling 10/20-EMA area
                  (within 0.5 ADR), light volume. Trigger = last bar's low.
  PUT base        10<20 EMA, last 10 bars span < 2.5 ADR, close within 1 ADR of the 20-day
                  low. Trigger = the 20-day low.
Stop: the far side of the last bar / base, held between 0.5 and 1.0 ADR from the trigger
(brain.py MINIMUM STOP DISTANCE). Target: the next swing high (call) / low (put) beyond the
trigger within 120 sessions; if none, 3R.

Gates (backtest/RESULTS.md):
  - RSI(14): no put under 35 (hard). Call over 75 = soft flag.
  - No call while SPY/QQQ/IWM closed within 1% below a 60-day swing high (hard).
  - EXTENSION: trigger no more than 2 ADR beyond the 10-EMA (hard).
  - reward:risk >= 2 (hard).
  - Regime (QQQ vs its 10/20 EMA) is printed; the PERSONA's regime rules apply on top.
Informational: RS vs QQQ (63 days), run length, ADR%.
THE BACKTEST FOUND NO EDGE IN THESE PATTERNS ALONE. Output = candidates for the SETUP
SCORECARD; volume pace at the trigger, catalyst and RS still decide the grade.
"""
import argparse, csv, glob, os
from statistics import mean

from backtest import ema, rsi, swing_points  # same math as the backtest

HERE = os.path.dirname(os.path.abspath(__file__))
ETFS = {"SPY", "QQQ", "IWM", "SMH", "XLK", "XLE", "XLF", "GLD", "SLV", "GDX", "TLT", "XBI",
        "ARKK", "KRE", "XLV", "XLI", "EEM", "EWZ", "FXI", "KWEB", "XLY", "XLP", "XLU", "XME",
        "GDXJ", "USO", "IBIT", "TQQQ", "SQQQ", "SOXL", "SOXS", "DIA", "XRT", "ITB", "IYR"}


def load(fp):
    return [dict(date=r["date"], o=float(r["open"]), h=float(r["high"]), l=float(r["low"]),
                 c=float(r["close"]), v=float(r["volume"])) for r in csv.DictReader(open(fp))]


def near_resistance(bars):
    """Index closed within 1% below a 60-day swing high (swing confirmed by 3 bars)."""
    _, highs = swing_points(bars)
    i, c = len(bars) - 1, bars[-1]["c"]
    return any(0 <= 1 - c / bars[j]["h"] <= 0.01 for j in highs if i - 60 <= j <= i - 3)


def analyze(sym, bars, qqq):
    if len(bars) < 70:
        return []
    c = [b["c"] for b in bars]
    e10, e20, e50 = ema(c, 10), ema(c, 20), ema(c, 50)
    r = rsi(c)
    i = len(bars) - 1
    b = bars[i]
    adr = mean(x["h"] - x["l"] for x in bars[i - 19:i + 1])
    if adr <= 0:
        return []
    vavg = mean(x["v"] for x in bars[i - 19:i + 1])
    light = mean(x["v"] for x in bars[i - 2:i + 1]) < vavg
    hi20 = max(x["h"] for x in bars[i - 19:i + 1])
    lo20 = min(x["l"] for x in bars[i - 19:i + 1])
    span10 = max(x["h"] for x in bars[i - 9:i + 1]) - min(x["l"] for x in bars[i - 9:i + 1])
    lows, highs = swing_points(bars)
    rs = None
    if qqq and len(qqq) > 63 and len(bars) > 63:
        rs = (c[i] / c[i - 63]) - (qqq[-1]["c"] / qqq[-64]["c"])
    run, j = 0, i
    up = c[i] > c[i - 1]
    while j > 0 and ((c[j] > c[j - 1]) if up else (c[j] < c[j - 1])):
        run += 1
        j -= 1
    out = []
    pinned = (max(x["h"] for x in bars[i - 4:i + 1]) - min(x["l"] for x in bars[i - 4:i + 1])) < 0.01 * c[i]

    def add(side, setup, trigger, far):
        sgn = 1 if side == "call" else -1
        dist = abs(trigger - far)
        dist = min(max(dist, 0.5 * adr), 1.0 * adr)
        stop = trigger - sgn * dist
        lv = sorted((bars[k]["h"] for k in highs if i - 120 <= k <= i - 3 and bars[k]["h"] > trigger + 0.25 * adr)) \
            if side == "call" else \
            sorted((bars[k]["l"] for k in lows if i - 120 <= k <= i - 3 and bars[k]["l"] < trigger - 0.25 * adr), reverse=True)
        target = lv[0] if lv else trigger + sgn * 3 * dist
        rr = sgn * (target - trigger) / dist
        ext = sgn * (trigger - e10[i]) / adr
        flags = []
        if side == "put" and r[i] is not None and r[i] < 35:
            flags.append("RSI<35 BLOCK")
        if side == "call" and r[i] is not None and r[i] > 75:
            flags.append("RSI>75 soft")
        if ext > 2:
            flags.append(f"EXT {ext:.1f}ADR BLOCK")
        if rr < 2:
            flags.append(f"R:R {rr:.1f} BLOCK")
        out.append(dict(sym=sym, side=side, setup=setup, last=c[i], trigger=trigger, stop=stop,
                        target=target, rr=rr, rsi=r[i], rs=rs, adrp=adr / c[i], ext=ext, run=run,
                        flags=flags, pinned=pinned))

    if e10[i] > e20[i]:
        if c[i] > e20[i] and b["l"] <= max(e10[i], e20[i]) + 0.5 * adr and light:
            add("call", "pullback", b["h"], b["l"])
        if span10 < 2.5 * adr and hi20 - c[i] <= adr:
            add("call", "base", hi20, min(x["l"] for x in bars[i - 4:i + 1]))
    if e10[i] < e20[i]:
        if c[i] < e20[i] and b["h"] >= min(e10[i], e20[i]) - 0.5 * adr and light:
            add("put", "bounce", b["l"], b["h"])
        if span10 < 2.5 * adr and c[i] - lo20 <= adr:
            add("put", "base", lo20, max(x["h"] for x in bars[i - 4:i + 1]))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=os.path.join(HERE, "scan_data"))
    ap.add_argument("--ceiling-stock", type=float, default=180)
    ap.add_argument("--ceiling-etf", type=float, default=360)
    ap.add_argument("--all", action="store_true", help="also list blocked candidates")
    a = ap.parse_args()
    data = {os.path.basename(f)[:-4]: load(f) for f in sorted(glob.glob(os.path.join(a.data, "*.csv")))}
    if not data:
        raise SystemExit(f"no CSVs in {a.data} — refresh it first (trade.md step 6)")
    qqq = data.get("QQQ")
    asof = max(v[-1]["date"] for v in data.values())
    regime = "?"
    if qqq:
        qc = [b["c"] for b in qqq]
        q10, q20 = ema(qc, 10)[-1], ema(qc, 20)[-1]
        regime = "RISK-ON" if qc[-1] > q10 and qc[-1] > q20 else "RISK-OFF" if qc[-1] < q10 and qc[-1] < q20 else "CHOP"
    idx_res = [s for s in ("SPY", "QQQ", "IWM") if s in data and near_resistance(data[s])]
    print(f"CHART SCAN as of {asof} | QQQ regime {regime} | indexes near resistance: "
          f"{', '.join(idx_res) or 'none'}{' -> NO NEW CALLS' if idx_res else ''}")
    rows = []
    for sym, bars in data.items():
        if bars[-1]["date"] != asof:
            continue
        ceiling = a.ceiling_etf if sym in ETFS else a.ceiling_stock
        if bars[-1]["c"] > ceiling:
            continue
        for row in analyze(sym, bars, qqq):
            if row["side"] == "call" and idx_res:
                row["flags"].append("INDEX@RES BLOCK")
            # backtest: calls in RISK-OFF underperform; puts in RISK-ON are counter-regime too
            if (row["side"] == "call" and regime == "RISK-OFF") or (row["side"] == "put" and regime == "RISK-ON"):
                row["flags"].append("vs-regime")
            # 5-day range under 1% of price = pinned (pending deal / merger arb): not a chart setup
            if row.get("pinned"):
                row["flags"].append("PINNED BLOCK")
            rows.append(row)
    ok = [x for x in rows if not any("BLOCK" in f for f in x["flags"])]
    blocked = [x for x in rows if any("BLOCK" in f for f in x["flags"])]
    # rank: reward:risk, then relative strength in the trade's direction
    key = lambda x: (x["rr"], (x["rs"] or 0) * (1 if x["side"] == "call" else -1))
    hdr = f"{'sym':<6}{'side':<5}{'setup':<9}{'last':>8}{'trigger':>9}{'stop':>9}{'target':>9}{'R:R':>5}{'RSI':>5}{'RS63':>7}{'ADR%':>6}{'ext':>5}  flags"
    for title, lst in (("CANDIDATES (grade on the SETUP SCORECARD; watch the trigger for volume)", ok),
                       ("BLOCKED", blocked if a.all else [])):
        if title == "BLOCKED" and not a.all:
            print(f"\n{len(blocked)} blocked (run with --all to list)")
            continue
        print(f"\n{title}: {len(lst)}")
        print(hdr)
        for x in sorted(lst, key=key, reverse=True):
            print(f"{x['sym']:<6}{x['side']:<5}{x['setup']:<9}{x['last']:>8.2f}{x['trigger']:>9.2f}{x['stop']:>9.2f}"
                  f"{x['target']:>9.2f}{x['rr']:>5.1f}{(x['rsi'] or 0):>5.0f}{(x['rs'] or 0):>+7.0%}{x['adrp']:>6.1%}"
                  f"{x['ext']:>5.1f}  {', '.join(x['flags'])}")


if __name__ == "__main__":
    main()
