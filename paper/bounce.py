#!/usr/bin/env python3
"""Paper tracker for the 'bounce after an earnings gap-down in a falling market' hypothesis.

No money is involved. Rules: paper/BOUNCE_RULES.md. Data: paper/bounce_trades.json.
"""
import argparse, json, os, sys
from datetime import date

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bounce_trades.json")
MARK_DAYS = (5, 10, 20)
# Backtest benchmarks (research/2026-12-10-spotlight-backtest): falling tape, 2019-2026
BENCH = {"follow": {10: (2.0, 60), 20: (5.2, 64)}, "flush": {10: (8.6, 74), 20: (8.3, 62)}}


def load():
    if not os.path.exists(PATH):
        return []
    with open(PATH) as f:
        return json.load(f)


def save(rows):
    with open(PATH, "w") as f:
        json.dump(rows, f, indent=1)


def find(rows, tid):
    for r in rows:
        if r["id"] == tid:
            return r
    sys.exit(f"no paper trade {tid}")


def ret(r, px):
    return 100.0 * (px / r["entry"] - 1.0)


def cmd_add(a):
    rows = load()
    tid = f"{a.symbol.upper()}-{a.date}"
    if any(r["id"] == tid for r in rows):
        sys.exit(f"{tid} already logged")
    rows.append(dict(id=tid, symbol=a.symbol.upper(), date=a.date, variant=a.variant,
                     entry=a.entry, gap=a.gap, day=a.day, relvol=a.relvol,
                     provisional=a.provisional, spread=a.spread, spread_debit=a.spread_debit,
                     marks={}, status="open", note=a.note or "", postmortem=""))
    save(rows)
    print(f"logged {tid} ({a.variant}) entry ${a.entry:.2f}" + (" [PROVISIONAL]" if a.provisional else ""))


def cmd_confirm(a):
    rows = load(); r = find(rows, a.id)
    if a.reject:
        r["status"] = "void"; r["note"] += f" | voided: {a.reject}"
    else:
        r["entry"] = a.entry; r["provisional"] = False
        if a.relvol is not None: r["relvol"] = a.relvol
        if a.day is not None: r["day"] = a.day
    save(rows); print(f"{a.id}: {'void' if a.reject else 'confirmed at $%.2f' % a.entry}")


def cmd_mark(a):
    rows = load(); r = find(rows, a.id)
    r["marks"][str(a.day)] = dict(price=a.price, ret=round(ret(r, a.price), 2),
                                  spread=a.spread_value)
    msg = f"{a.id} day {a.day}: ${a.price:.2f} ({ret(r, a.price):+.1f}%)"
    if a.day >= 20:
        r["status"] = "backfired" if ret(r, a.price) < 0 else "worked"
        msg += f" -> CLOSED, {r['status'].upper()}"
        if r["status"] == "backfired":
            msg += "  (add a post-mortem: bounce.py postmortem ...)"
    save(rows); print(msg)


def cmd_postmortem(a):
    rows = load(); r = find(rows, a.id); r["postmortem"] = a.text; save(rows)
    print(f"post-mortem saved for {a.id}")


def cmd_report(a):
    rows = [r for r in load() if r["status"] != "void"]
    if not rows:
        print("no paper trades yet"); return
    print(f"{'id':18} {'var':6} {'entry':>8}  " + "  ".join(f"d{d:<2}" + " " * 5 for d in MARK_DAYS) + " status")
    for r in rows:
        cells = []
        for d in MARK_DAYS:
            m = r["marks"].get(str(d))
            cells.append(f"{m['ret']:+6.1f}% " if m else "   ...  ")
        flag = " PROVISIONAL" if r.get("provisional") else ""
        print(f"{r['id']:18} {r['variant']:6} {r['entry']:8.2f}  " + "  ".join(cells) + f" {r['status']}{flag}")
    for v in ("follow", "flush"):
        for d in (10, 20):
            xs = [r["marks"][str(d)]["ret"] for r in rows if r["variant"] == v and str(d) in r["marks"]]
            if xs:
                m = sum(xs) / len(xs); w = 100 * sum(x > 0 for x in xs) / len(xs)
                bm, bw = BENCH[v][d]
                print(f"{v:6} {d}d: n={len(xs)} mean {m:+.1f}% win {w:.0f}%  (backtest {bm:+.1f}% / {bw}%)")
    done = [r for r in rows if "10" in r["marks"]]
    if len(done) >= 10:
        xs = [r["marks"]["10"]["ret"] for r in done]
        m = sum(xs) / len(xs); w = 100 * sum(x > 0 for x in xs) / len(xs)
        if m < 0 or w < 50:
            print(f"KILL SWITCH: {len(xs)} trades, 10d mean {m:+.1f}%, win {w:.0f}% -> drop the hypothesis")
        elif len(xs) >= 20 and m >= 1.5 and w >= 55:
            print(f"PROMOTION BAR MET: {len(xs)} trades, 10d mean {m:+.1f}%, win {w:.0f}% -> take to the owner")
    bf = [r for r in rows if r["status"] == "backfired"]
    if bf:
        print("\nBACKFIRES:")
        for r in bf:
            print(f"  {r['id']} 20d {r['marks']['20']['ret']:+.1f}% | {r['postmortem'] or 'POST-MORTEM MISSING'}")


p = argparse.ArgumentParser(description=__doc__)
s = p.add_subparsers(dest="cmd", required=True)
x = s.add_parser("add"); x.add_argument("symbol"); x.add_argument("--date", default=date.today().isoformat())
x.add_argument("--variant", choices=("follow", "flush"), required=True); x.add_argument("--entry", type=float, required=True)
x.add_argument("--gap", type=float, required=True, help="open gap %%"); x.add_argument("--day", type=float, required=True, help="day change %%")
x.add_argument("--relvol", type=float, required=True); x.add_argument("--provisional", action="store_true")
x.add_argument("--spread", help="reference option spread, e.g. 'Jan15 250/270C'"); x.add_argument("--spread-debit", type=float)
x.add_argument("--note"); x.set_defaults(f=cmd_add)
x = s.add_parser("confirm"); x.add_argument("id"); x.add_argument("--entry", type=float); x.add_argument("--relvol", type=float)
x.add_argument("--day", type=float); x.add_argument("--reject"); x.set_defaults(f=cmd_confirm)
x = s.add_parser("mark"); x.add_argument("id"); x.add_argument("--day", type=int, required=True); x.add_argument("--price", type=float, required=True)
x.add_argument("--spread-value", type=float); x.set_defaults(f=cmd_mark)
x = s.add_parser("postmortem"); x.add_argument("id"); x.add_argument("text"); x.set_defaults(f=cmd_postmortem)
x = s.add_parser("report"); x.set_defaults(f=cmd_report)
a = p.parse_args(); a.f(a)
