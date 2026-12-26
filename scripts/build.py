"""Build data/debt-daily.csv and data/debt-annual.csv from the Treasury Fiscal Data downloads in archive/."""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent


def amt(v):
    return "" if v in (None, "", "null") else f"{float(v):.2f}"


daily = json.loads((root / "archive" / "debt_to_penny.json").read_text())["rows"]
with open(root / "data" / "debt-daily.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["date", "total_debt", "debt_held_by_public", "intragovernmental_holdings"])
    for r in sorted(daily, key=lambda r: r["record_date"]):
        w.writerow([r["record_date"], amt(r["tot_pub_debt_out_amt"]), amt(r["debt_held_public_amt"]), amt(r["intragov_hold_amt"])])

assert len(daily) > 8400 and len({r["record_date"] for r in daily}) == len(daily), len(daily)
assert all(float(r["tot_pub_debt_out_amt"]) > 4e12 for r in daily)

annual = json.loads((root / "archive" / "debt_outstanding.json").read_text())["rows"]
with open(root / "data" / "debt-annual.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["date", "fiscal_year", "total_debt"])
    for r in sorted(annual, key=lambda r: r["record_date"]):
        w.writerow([r["record_date"], r["record_fiscal_year"], amt(r["debt_outstanding_amt"])])
