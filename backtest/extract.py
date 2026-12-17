"""Convert saved Robinhood get_equity_historicals JSON dumps into one CSV per symbol.

Daily dumps:    python backtest/extract.py [--out DIR] <dump.txt> [...]
Intraday dump (today's 30-min/5-min bars) appended as a PROVISIONAL daily bar for a live scan:
                python backtest/extract.py --out DIR --today <intraday_dump.txt>
Default DIR is backtest/data (the 2021+ backtest set). The live scanner uses backtest/scan_data."""
import argparse, csv, json, os

HERE = os.path.dirname(os.path.abspath(__file__))


def write_daily(path, out):
    d = json.load(open(path))
    for r in d["data"]["results"]:
        bars = [b for b in r["bars"] if not b.get("interpolated")]
        with open(os.path.join(out, f"{r['symbol']}.csv"), "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["date", "open", "high", "low", "close", "volume"])
            for b in bars:
                w.writerow([b["begins_at"][:10], b["open_price"], b["high_price"],
                            b["low_price"], b["close_price"], int(float(b["volume"]))])
        print(r["symbol"], len(bars), bars[0]["begins_at"][:10] if bars else "-",
              bars[-1]["begins_at"][:10] if bars else "-")


def append_today(path, out):
    d = json.load(open(path))
    for r in d["data"]["results"]:
        bars = [b for b in r["bars"] if not b.get("interpolated")]
        if not bars:
            continue
        day = bars[-1]["begins_at"][:10]
        bars = [b for b in bars if b["begins_at"][:10] == day]
        row = [day, bars[0]["open_price"], max(float(b["high_price"]) for b in bars),
               min(float(b["low_price"]) for b in bars), bars[-1]["close_price"],
               int(sum(float(b["volume"]) for b in bars))]
        fp = os.path.join(out, f"{r['symbol']}.csv")
        if not os.path.exists(fp):
            continue
        rows = list(csv.reader(open(fp)))
        rows = [x for x in rows if x[0] != day]  # replace an earlier provisional bar
        rows.append([str(v) for v in row])
        csv.writer(open(fp, "w", newline="")).writerows(rows)
        print(r["symbol"], "provisional", day, row[1:])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(HERE, "data"))
    ap.add_argument("--today", action="store_true", help="dump holds today's intraday bars")
    ap.add_argument("dumps", nargs="+")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for p in a.dumps:
        (append_today if a.today else write_daily)(p, a.out)
