# RUNBOOK — Monthly Report Regeneration

This is the authoritative procedure for regenerating the AEP Residential
Performance report each month. A Cowork session (with the HubSpot connector)
follows this end to end. **Read the Principles first — they encode the judgment
calls that make the numbers correct.**

---

## 0. Principles (do not skip)

- **Pipeline filter:** everything is the Residential Sales Pipeline only:
  `WHERE pipeline = 'default'`. Never include the Commercial pipeline
  (`836516204`) or its stages.
- **Stage IDs:**
  - Field Measure Scheduled = `qualifiedtobuy`
  - Design & Estimation = `decisionmakerboughtin`
  - Proposal Sent = `contractsent`
  - Revision = `1277756827`
  - Qualified Stalled = `1117716295`
  - Stalled & Ghosted = `1364415414`
  - Closed Won = `closedwon`; Closed Lost = `closedlost`
  - Open stages = the first four above.
- **Historical-import contamination:** deals were bulk-imported in **Jul–Nov 2025**
  as already-won/lost (large spikes: Aug-25 ≈ 545 won, Nov-25 ≈ 444–1075 lost).
  They were created straight into terminal stages, so **they have no stage
  history** (`hs_v2_date_entered_<stage>` is null). Two consequences:
  - Any funnel/stage metric filtered by `hs_v2_date_entered_<stage> IS NOT NULL`
    automatically excludes them (they never entered a stage).
  - The live pipeline is effectively **created in 2026 onward**. `createdate >=
    '2026-01-01'` gives a clean cohort (227 deals through Jun-26).
- **2025 comparison columns are `n/m`** (pipeline went live mid-2025; almost no
  real deals before then). Same for YoY. Revisit only when a full clean prior
  year exists.
- **Durations** (`hs_v2_cumulative_time_in_*`, `hs_v2_time_in_current_stage`) are
  in **milliseconds**. Divide by `86,400,000` for days. `days_to_close` is
  already in days.
- **`AVG(<date property>)`** returns an epoch value (ms); mixed results may come
  back as ISO strings — parse both. Compute date differences as
  `AVG(later) − AVG(earlier)` over the **same filtered set**.
- **Two-stage-history conditions in one WHERE 400s.** e.g. `entered_X <= D AND
  exited_X > D` fails. Use single-condition queries and subtract, or the
  `AVG(date)` difference trick.
- Round rates to whole %, dollars to $K/$M, days to whole numbers, matching the
  existing report.

---

## 1. Set the period (`M` = the month that just ended)

If run on 2026-08-01, `M = July 2026`. Define labels used throughout:

| token | example (M = Jul-26) |
|---|---|
| Report title month | `July 2026` |
| Current month col | `Jul-26` |
| Prior month col | `Jun-26` |
| YTD col | `Jul-26 YTD` (Jan–Jul 2026) |
| Prior-year cols | `Jul-25`, `Jul-25 YTD` → **n/m** |
| Output filename | `AEP_Pipeline_Volume_Coverage_July2026.docx` |
| 6-month chart window | shift to the trailing 6 months ending M |

**Global updates** (search/replace across `scripts/`):
- Output filename in `build_report.js` and `patch_footnotes.py`.
- Cover-page + `sectionHead`/footer month = new month.
- Every column header `Jun-26 → Jul-26`, `May-26 → Jun-26`, `Jun-26 YTD → Jul-26 YTD`, `Jun-25* → Jul-25*`.
- Chart month arrays in the python scripts (`MONTHS6`, `months`, etc.) shift to
  the trailing-6 window ending M.
- Rewrite the month-specific prose sentences (the narrative paragraphs and chart
  summaries that cite specific figures) to the new month's numbers.

---

## 2. Data dictionary — run each query, update the target

`Y = current year`. `Mn` = month number of M. Dates below are examples for M = Jul-26;
substitute the real window. All queries include `pipeline = 'default'`.

### 2.1 Pipeline Volume & Coverage (page 3)
- **New Deals (#) / month**, trailing 6 mo: `SELECT DATE_TRUNC(createdate,'MONTH'), COUNT(*) ... WHERE createdate BETWEEN <win start> AND <M end> GROUP BY 1`
- **New Deals ($) / month**: same with `SUM(amount)`.
- **Open Deals (#) and ($) (period cohort, still open):** deals created in the
  period currently in an open stage. `WHERE createdate BETWEEN <M start> AND <M end> AND dealstage IN (open4)` → COUNT and SUM(amount).
- **Total Open Pipeline (all open, month-end):** see §2.6 reconstruction; count + value.
- Targets: `build_report.js` pipeline `rows`; `make_trends_chart.py` `value`/`count`/`avg_vals`, `bl_vals`/`bl_counts`.

### 2.2 Conversion Rates by Resolution Date (page 6 table + charts 7–10)
Resolution basis: won/lost by **closedate**; stalled by **entered-stalled date**.
- **Closed Won (#), ($), Avg**: `WHERE dealstage='closedwon' AND closedate BETWEEN <period>` → COUNT, SUM(amount), avg=SUM/COUNT. Run for M, prior-month, YTD.
- **Closed Lost (#), ($), Avg**: same with `closedlost`.
- **Stalled (#), ($), Avg**: QS entered + Ghosted entered in period:
  `WHERE dealstage=... ` no — use entered dates:
  `SELECT COUNT(*),SUM(amount) WHERE hs_v2_date_entered_1117716295 BETWEEN <period>` (QS) and same for `_1364415414` (Ghosted); sum the two.
- **Close Rate (won ÷ open at month-end):** numerator = Closed Won by closedate in
  period; denominator = open book at period-end (§2.6). YTD exceeds 100% → `n/m`.
- **Adjusted Win Rate:** `Won ÷ (Won + Lost + Stalled)` on the resolution counts above.
- **Charts (7–10):** monthly activity (value bars + count line) and avg-deal for
  Won / Lost / Stalled over the trailing-6 window (`make_trends_chart.py`
  `won_val/won_cnt`, `lost_*`, `stalled_*`); the Close-Rate and Adj-Win-Rate bar
  charts (`chart_close_resolution`, `chart_awr_resolution`).

### 2.3 Conversion Rates by Creation Date (page 11 table + charts 12–14)
Cohort basis (deals grouped by createdate month, current stage):
- One query does most of it:
  `SELECT DATE_TRUNC(createdate,'MONTH'), dealstage, COUNT(*) WHERE createdate BETWEEN '2026-01-01' AND <M end> GROUP BY 1,2` → gives, per cohort, current stage split → Closed Won (#), Closed Lost (#), Stalled (#), Still Open (#), Adj. Win Rate (won ÷ resolved), and the cohort totals.
- **Close Rate (same-month):** deals created in month X that closed won **within X**.
  `SELECT DATE_TRUNC(createdate,'MONTH'), DATE_TRUNC(closedate,'MONTH'), COUNT(*) WHERE dealstage='closedwon' AND createdate BETWEEN '2026-01-01' AND <M end> GROUP BY 1,2` → diagonal (create month = close month) ÷ created-in-month. YTD = Σ diagonal ÷ Σ created. **This is the number that must match the same-month chart on the next page.**
- **Charts:** same-month, trailing-3-month, trailing-6-month close rate; and the
  three Adjusted-Win-Rate cohort charts (`make_charts.py` `sm_vals`, `t3_vals`,
  `t6_vals`, `chart_sm_awr`, `chart_t3_awr`, `chart_t6_awr`).

### 2.4 Sales Velocity (pages 16–17)
- **Average Sales Cycle (days, won by close month):**
  `SELECT DATE_TRUNC(closedate,'MONTH'), COUNT(*), AVG(days_to_close) WHERE dealstage='closedwon' AND closedate BETWEEN <period> GROUP BY 1`. YTD = count-weighted.
- **Average Deal Age (Open):** avg age of current open book = report-date − createdate,
  over `dealstage IN (open4)`. Compute from create-month distribution or
  `AVG(createdate)`.
- **Sales Velocity = (open deals × Adj. Win Rate × avg deal $) ÷ avg cycle**, per day.
  Use period-end open, period Adj. Win Rate, period won-avg deal, period cycle.
- Charts: `chart_cycle` (6-mo cycle bars), `chart_openage` (single bar, grows).

### 2.5 Stage Bottleneck Analysis (page 18)
- **Conversion (entered stage → now won):** for each of FMS/Design/Proposal/Revision:
  `SELECT dealstage, COUNT(*) WHERE hs_v2_date_entered_<stage> IS NOT NULL GROUP BY dealstage` → won ÷ total-entered. For Qualified Stalled / Stalled & Ghosted use their entered dates the same way (recovery rate). **Closed Lost recovery:** restrict to live pipeline to exclude imports — add `AND createdate >= '2026-01-01'`.
- **Cycle Time by Stage (won, YTD):** for each stage,
  `SELECT AVG(closedate), AVG(hs_v2_date_entered_<stage>) WHERE dealstage='closedwon' AND hs_v2_date_entered_<stage> IS NOT NULL AND closedate BETWEEN '<YTD>'` → (AVG close − AVG entered)/86.4M days.
- **Avg. Days in Stage (current):**
  `SELECT dealstage, AVG(hs_v2_time_in_current_stage) WHERE dealstage IN (all six) GROUP BY dealstage` /86.4M.
- **Aged Deals (>30 days in current stage):**
  `SELECT dealstage, COUNT(*) WHERE dealstage IN (open4) AND hs_v2_date_entered_current_stage <= <report date − 30 days> GROUP BY dealstage`. (Do **not** compare the ms duration to a number — the engine reads it as a date and 400s; use the entered-date cutoff.)

### 2.6 Month-end open book reconstruction (used in 2.1, 2.2, 2.4)
Open at month-end D, robust to import contamination:
```
open(D) = current_open_count − (deals created after D that are currently open)
                             + (deals created ≤ D that resolved after D)
```
Get current open (COUNT + SUM amount, `dealstage IN (open4)`), then the two
adjustment terms from createdate / resolution-date queries in the (D, now] window.
Validate: `open(D) + created_after_D − resolved_after_D == current_open`.
(For M = Jun-26 this gave 84 deals / $3.75M and reconciled to 88 today.)

---

## 3. Store the data (every run, before building)

1. **Append to `data/metrics.csv`** (create with header if missing):
   `period,metric,value` — one row per metric for period M (e.g.
   `2026-07,close_won_count,14`). Include every headline number.
2. **Save the raw snapshot** `data/snapshots/deals_<YYYY-MM>.csv`: dump all
   Residential deals with `hs_object_id, dealstage, createdate, closedate,
   amount, hs_v2_date_entered_{each stage}, hs_v2_date_exited_{each stage},
   hs_v2_time_in_current_stage`. This is the permanent audit/recompute trail.

---

## 4. Build, verify, deliver

```bash
cd scripts
python3 make_trends_chart.py && python3 make_charts.py
node build_report.js
python3 patch_footnotes.py
soffice --headless --convert-to pdf ../output/AEP_..._<Month><Year>.docx --outdir ../output
pdftoppm -jpeg -r 100 ../output/AEP_...pdf /tmp/page
```
**Verify before delivering:** page count (~18), TOC page numbers, footer size/spacing,
no em dashes, and that the page-11 Close Rate matches the page-12 same-month chart.
Then deliver the `.docx`, commit scripts + `data/` back to the repo.

---

## 5. Known gotchas
- Em dashes are banned — use colons/commas/parentheses.
- Footer page number needs the `patch_footnotes.py` result-run patch (already in place).
- Footnotes renumber by document position (continuous), not by ID.
- If a table row overflows to a second page, tighten the intro paragraph spacing.
- Small monthly samples make some rates (esp. per-stage cycle time) jumpy — the
  YTD column is the stable read; keep that caveat in the footnotes.
