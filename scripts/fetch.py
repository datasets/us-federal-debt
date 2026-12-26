"""Download Debt to the Penny (daily, 1993-) and Historical Debt Outstanding (annual, 1790-) from the US Treasury Fiscal Data API into archive/."""
import json
import time
import urllib.request
from pathlib import Path

root = Path(__file__).resolve().parent.parent
BASE = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service"


def fetch(endpoint, name):
    rows, page = [], 1
    while True:
        url = f"{BASE}/{endpoint}?sort=record_date&page%5Bsize%5D=10000&page%5Bnumber%5D={page}"
        req = urllib.request.Request(url, headers={"User-Agent": "DataHub (+https://datahub.io)"})
        for i in range(5):
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    d = json.load(r)
                break
            except OSError:
                if i == 4:
                    raise
                time.sleep(10 * (i + 1))
        rows += d["data"]
        if page >= d["meta"]["total-pages"]:
            break
        page += 1
    (root / "archive" / f"{name}.json").write_text(json.dumps({"endpoint": endpoint, "rows": rows}, indent=0))
    print(name, len(rows))


fetch("v2/accounting/od/debt_to_penny", "debt_to_penny")
fetch("v2/accounting/od/debt_outstanding", "debt_outstanding")
