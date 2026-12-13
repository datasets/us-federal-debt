"""Download Debt to the Penny (daily, 1993-) and Historical Debt Outstanding (annual, 1790-) from the US Treasury Fiscal Data API into archive/."""
import json
import urllib.request
from pathlib import Path

root = Path(__file__).resolve().parent.parent
BASE = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service"


def fetch(endpoint, name):
    rows, page = [], 1
    while True:
        url = f"{BASE}/{endpoint}?sort=record_date&page%5Bsize%5D=10000&page%5Bnumber%5D={page}"
        with urllib.request.urlopen(url, timeout=60) as r:
            d = json.load(r)
        rows += d["data"]
        if page >= d["meta"]["total-pages"]:
            break
        page += 1
    (root / "archive" / f"{name}.json").write_text(json.dumps({"endpoint": endpoint, "rows": rows}, indent=0))
    print(name, len(rows))


fetch("v2/accounting/od/debt_to_penny", "debt_to_penny")
fetch("v2/accounting/od/debt_outstanding", "debt_outstanding")
