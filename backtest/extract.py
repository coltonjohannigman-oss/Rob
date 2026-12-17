"""Convert saved Robinhood get_equity_historicals JSON dumps into one CSV per symbol.
Usage: python backtest/extract.py <dump.txt> [<dump.txt> ...]"""
import json, sys, os, csv
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(out, exist_ok=True)
for path in sys.argv[1:]:
    d = json.load(open(path))
    for r in d["data"]["results"]:
        bars = [b for b in r["bars"] if not b.get("interpolated")]
        with open(os.path.join(out, f"{r['symbol']}.csv"), "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["date", "open", "high", "low", "close", "volume"])
            for b in bars:
                w.writerow([b["begins_at"][:10], b["open_price"], b["high_price"],
                            b["low_price"], b["close_price"], int(float(b["volume"]))])
        print(r["symbol"], len(bars), bars[0]["begins_at"][:10] if bars else "-", bars[-1]["begins_at"][:10] if bars else "-")
