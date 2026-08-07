# AEP Monthly Residential Performance Report — Automation

Automated monthly generation of Kitchen Concepts Plus, LLC's Residential Sales
Pipeline report (AEP-branded `.docx`), pulled from HubSpot.

## How the automation works

Because HubSpot is reached through the **HubSpot MCP connector**, which is only
available to a Claude (Cowork) session — not to a plain cron script — the report
is produced by a **scheduled Cowork task** that fires on the **1st of each month
(06:00 America/New_York)** and covers the month that just ended.

Each run, the session:

1. Clones/pulls this repo.
2. Runs the **repo integrity check** (RUNBOOK §0.5) to confirm no file was
   scrambled, then follows **`RUNBOOK.md`** step by step: runs the HubSpot
   queries for the new month, computes every metric (including the contamination
   handling and the month-end reconstructions), and updates the values/labels in
   the scripts.
3. Rebuilds the report:
   `python3 make_trends_chart.py && python3 make_charts.py && node build_report.js && python3 patch_footnotes.py`
4. **Stores the data** (see below) so history never rolls off.
5. Delivers the `.docx` and commits the updated scripts + data back to the repo.

## Repo layout

All scripts live in the repo root (flat layout — no `scripts/` subfolder):

```
build_report.js       assembles the .docx (docx-js)
make_trends_chart.py  matplotlib charts (activity, cycle, age, close/AWR)
make_charts.py        matplotlib charts (close rates, AWR by cohort)
patch_footnotes.py    post-processes the .docx (continuous footnotes, footer)
package.json          docx-js dependency
data/
  metrics.csv         append-only metric time-series (long format)
  snapshots/          one raw deal-level CSV per month (the audit trail)
RUNBOOK.md            the month-by-month procedure + every query and definition
```

The generated `.docx`/`.pdf` and the chart PNGs are build artifacts; they are
regenerated each run and delivered, not tracked as source of truth.

## Data storage (why both files matter)

HubSpot is a live system that back-fills and re-stages records, so a past
month-end state cannot be reliably reconstructed later. Every run therefore writes:

- **`data/metrics.csv`** — the report's numbers, one row per (period, metric,
  value). This is what makes the "builds-forward" trends (open pipeline, deal
  age, aging by stage) accumulate real history.
- **`data/snapshots/deals_YYYY-MM.csv`** — a full dump of every Residential deal
  as it stood at month-end (stage, entry/exit dates, amounts, close date). This
  is the insurance policy: with it, any metric can be recomputed or audited for
  any past month, forever.

## Manual run (to test or backfill)

Open a Cowork session with the HubSpot connector, then: "Follow RUNBOOK.md and
generate the report for <month year>." Review the output before distributing —
the first couple of runs especially, since live-CRM curveballs (new import
batches, re-staged deals) need a human eye.
