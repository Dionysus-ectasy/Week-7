# Remote Work Intelligence Dashboard (2020-2021) - AnalystLab Africa Week 7, Track A (Data Analytics)

**Author:** Divine Okezie Nwaoha  |  **Programme:** AnalystLab Africa Experience Lab Internship  |  **Tool stack:** Python (pandas), Power BI Desktop (Power Query, DAX)

## 1. Purpose
An interactive Power BI dashboard that helps HR leaders and workplace-strategy consultants understand remote-working participation, preferences, self-reported productivity, organisational support, barriers, time allocation and employer policy across two survey samples (2020: 1,507 respondents; 2021: 1,512 respondents).

## 2. Folder structure
```
Week 7 - <Full Name> - Data Analytics/
  data/raw/            2020_rws.csv, 2021_rws.csv
  data/clean/          dim_respondent, fact_* tables, question_dictionary (generated)
  scripts/             prep_rws.py, build_kpi_sheet.py
  docs/                data_quality_report.md, KPI_Definition_Sheet.xlsx, Common Tasks write-up, Executive Summary
  dashboard/           RemoteWork.pbix, nav icons, logo
  screenshots/         one per page + filter states
  validation/          Validation Log (in KPI sheet), screenshots of checks
  README.md
```

## 3. Setup and run
1. Install Python 3.10+ and run `pip install pandas numpy openpyxl`.
2. Put `2020_rws.csv` and `2021_rws.csv` in one folder with `prep_rws.py`.
3. Run `python prep_rws.py --in . --out .` (writes `clean/` and `docs/data_quality_report.md`).
4. Optional: `python build_kpi_sheet.py` rebuilds the KPI sheet with independently computed expected values.
5. Open the `.pbix`. If the file paths break, use Transform data -> Data source settings and point each CSV to your `clean/` folder.

## 4. Method
1. **Inspect** both files: shape, missing values, duplicate Response IDs and duplicate rows (none), categories, reference periods.
2. **Clean and standardise** (documented in `docs/data_quality_report.md`): trimmed text, harmonised industry, occupation, organisation size, gender and household labels; parsed percentage-style answers into label, order and midpoint; converted agreement scales to 1-5; converted productivity answers to direction and signed % change; flagged invalid time-allocation cells.
3. **Reshape** wide survey blocks into long fact tables so Power BI can filter and aggregate them.
4. **Model** in Power BI: `dim_year` -> `dim_respondent` -> fact tables on `respondent_key` (one-to-many, single direction); `fact_policy_hybrid_2021` is one-to-one; `fact_maxdiff_scores` links to `dim_year` only.
5. **Measure** with DAX. Every percentage uses the number of valid answers to that question as denominator; blanks are never counted as "No".
6. **Validate** against independent pandas calculations (see section 7).

## 5. Data model
| Table | Grain | Notes |
|---|---|---|
| dim_year | one row per survey year | year slicer |
| dim_respondent | one row per respondent (3,019) | demographics, `respondent_key` = year-ID |
| fact_remote_time | respondent x remote-time question | reported/preferred, pct label, order, midpoint, band |
| fact_productivity | respondent x productivity rating | self and managers' team rating |
| fact_likert | respondent x statement | agreement, likelihood, positive/negative |
| fact_time_allocation | respondent x day type x activity | `hours_clean` excludes invalid cells |
| fact_maxdiff / fact_maxdiff_scores | best-worst picks / aggregated scores | barriers and aspects |
| fact_barrier_change_2021 | respondent x barrier | improved, worsened, same, not a barrier |
| fact_policy_hybrid_2021 | one row per 2021 respondent | policy, hybrid, attendance, pay cut |

## 6. Dashboard pages
1. Overview - respondents, participation, preference distribution, industry and occupation.
2. Preferences - reported and preferred remote time, by industry, organisation size, age, Metro/Regional.
3. Productivity and experience - self-reported productivity, organisational support, collaboration, time allocation.
4. Barriers - most and least significant barriers, 2021 barrier change.
5. Employer policy and hybrid (2021 only) - policy updates, hybrid actual vs preferred, attendance, policy feelings.

Key definitions for all 24 KPIs (measure name, base, reference period, caveats) are in `docs/KPI_Definition_Sheet.xlsx`.

## 7. Validation
- `docs/KPI_Definition_Sheet.xlsx` -> **Validation Log** and **Dashboard Reconciliation** tabs compare dashboard figures with independent Python calculations (respondents 1,507 and 1,512; 2,883 valid post-COVID answers; 93.1% prefer any remote time; 50.4% attendance required; top barrier score 15.2 and others).
- Year filters were checked with screenshots for 2020 only, 2021 only and both years. The remote participation KPI is blank when both years are selected by design.
- **Chart Fixes** tab lists visuals that were corrected after review.

## 8. Assumptions and decisions
- "Less than 10%" is treated as 5% and band midpoints are used as numeric values.
- Birth years before 1935 are treated as invalid.
- Time-allocation cells with negative values or a day total above 24 hours are excluded from averages; raw values are kept.
- Agreement scales are ordinal, so the dashboard reports % favourable (4-5) rather than averages.
- Barrier questions are best-worst blocks, so scores are (% picked most - % picked least) relative to times shown.

## 9. Limitations
- Self-reported perceptions; no measured productivity or output.
- Two separate samples; no respondent matching. No claim that individuals changed their views.
- Only identical-wording questions are compared directly across years: post-COVID preference, self-reported productivity and the three post-COVID expectation statements. Reported/preferred remote time use different reference periods and are not compared as equivalent.
- 2020 and 2021 barrier questions differ and are not shown as a trend.
- Associations only; no causal claims. Sampling details unknown, so results are not treated as nationally representative.
- Privacy: no Response IDs or row-level data are displayed, and very small categories are not reported on their own.

## 10. Sources and attributions
- Data: AnalystLab Africa Week 7 assignment files `2020_rws.csv` and `2021_rws.csv`.
- Tools: Python, pandas, NumPy, openpyxl, Power BI Desktop.
- Navigation icons: Lucide (https://lucide.dev), ISC licence. Dashboard mark: original abstract design.
- AI assistance: an AI assistant (Claude by Anthropic) helped draft the preparation script, DAX measures and documentation. I reviewed, ran and validated the work.
