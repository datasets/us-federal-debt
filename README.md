US federal debt passed $40 trillion on 18 August 2026, five months after it passed $39 trillion and four and a half years after $30 trillion. It reached its first $10 trillion only in September 2008 and $20 trillion in September 2017. On 23 December 2026 it stood at $40.8 trillion, $2.5 trillion more than a year earlier.

This dataset gives total public debt outstanding as the Treasury reports it for business days since April 1993 (daily from April 2005, monthly or annual before), split into debt held by the public and debt held by government accounts such as the Social Security trust funds, and once a year since 1790, from the US Treasury.

## What stands out

The debt went from $10 trillion (30 September 2008) to $20 trillion (8 September 2017) in nine years, and from $30 trillion (31 January 2022) to $40 trillion (18 August 2026) in four and a half. The last four trillions came unevenly, between two and nine months apart: $37 trillion on 11 August 2025 (after a debt-limit freeze), $38 trillion on 21 October 2025, $39 trillion on 17 March 2026 and $40 trillion on 18 August 2026.

In 1790 the debt was $71 million. It first passed $1 trillion in fiscal 1982 and $5 trillion in 1996 (on 23 February).

About four fifths of today's debt (81%, $33 trillion) is held by the public; the rest is owed to federal trust funds and other government accounts.

## Data

`data/debt-daily.csv`: one row per Treasury-reported observation, from 1 April 1993 to the latest day the Treasury has published: business days from 4 April 2005, with sparser (monthly or annual) observations before and occasional gaps. Amounts in US dollars, not adjusted for inflation.

- `date`: the record date.
- `total_debt`: total public debt outstanding.
- `debt_held_by_public`: debt held by individuals, companies, the Federal Reserve, state and local governments and foreign governments. Reported from 30 September 1997, sparsely until 4 April 2005 (empty where not reported).
- `intragovernmental_holdings`: debt held by federal trust funds and other government accounts. Same coverage as `debt_held_by_public`.

`data/debt-annual.csv`: total debt outstanding once a year since 1790. `date` is the measurement date as published (1 January to 1843, 1 July from 1843 to 1920, 30 June or the last June business day from 1921 to 1976, and the end of the fiscal year, 30 September or the last September business day, from 1977; 1843 has two rows because the fiscal year changed), `fiscal_year`, `total_debt` in US dollars.

## Caveats

- Amounts are nominal dollars: a trillion in 2008 bought more than a trillion today, and the economy has grown too. For comparisons over time, divide by GDP or adjust for inflation.
- The long flat stretches in the daily series in 2023 (19 January to 2 June) and 2025 (21 January to 3 July) were debt-limit standoffs, when the Treasury used extraordinary measures and the measured debt stayed roughly flat; it jumped by about $360 billion within days of the limit being suspended or raised.
- Values are as published; on a few dates the components and totals differ by cents or dollars from each other or from the annual series, as in the Treasury's own data.
- Total public debt outstanding is a gross measure; analysts often prefer debt held by the public, which excludes what the government owes itself.

## Source and licence

US Department of the Treasury, Bureau of the Fiscal Service, Fiscal Data: Debt to the Penny (https://fiscaldata.treasury.gov/datasets/debt-to-the-penny/) and Historical Debt Outstanding (https://fiscaldata.treasury.gov/datasets/historical-debt-outstanding/), retrieved through the Fiscal Data API.

Licence: public domain (US-PD), as a work of the US federal government (17 U.S.C. 105). Source: US Department of the Treasury, Fiscal Data.

## Cite as

US Department of the Treasury, Bureau of the Fiscal Service, Fiscal Data: Debt to the Penny and Historical Debt Outstanding. Packaged as "US federal debt since 1790", DataHub, https://datahub.io/core/us-federal-debt.

## Upkeep

Updated daily, Tuesday to Saturday: a job fetches both series from the Treasury and checks them before publishing. The Treasury posts each business day's figure on the next one. Figures quoted here are as of 23 December 2026. `scripts/fetch.py` downloads both series from the Fiscal Data API into `archive/` and `scripts/build.py` rebuilds the CSVs.
