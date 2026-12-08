"""
AnalystLab Africa - Week 7 - Track A (Data Analytics)
Data preparation for Remote Work Survey 2020 + 2021.
Run:  python prep_rws.py --in <folder with 2020_rws.csv & 2021_rws.csv> --out <output folder>
Outputs (clean/): dim_respondent, fact_remote_time, fact_productivity, fact_likert,
                  fact_time_allocation, fact_maxdiff, fact_barrier_change_2021,
                  fact_policy_hybrid_2021, question_dictionary
Docs: data_quality_report.md
Design rules: each survey kept separate (no respondent matching), no blanks counted as answers,
questions only flagged comparable when wording is identical.
"""
import argparse, os, re
import numpy as np, pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument("--in", dest="inp", default="/mnt/user-data/uploads")
ap.add_argument("--out", default="/mnt/user-data/outputs/week7_data_prep")
a = ap.parse_args()
CLEAN = os.path.join(a.out, "clean"); DOCS = os.path.join(a.out, "docs")
os.makedirs(CLEAN, exist_ok=True); os.makedirs(DOCS, exist_ok=True)

raw = {2020: pd.read_csv(f"{a.inp}/2020_rws.csv", encoding_errors="replace"),
       2021: pd.read_csv(f"{a.inp}/2021_rws.csv", encoding_errors="replace")}
log = []          # data-quality / transformation log lines
def L(s=""): log.append(s)

def clean_txt(s):
    return re.sub(r"\s+", " ", str(s).replace("\u2019", "'")).strip()
for y, d in raw.items():
    d.columns = [clean_txt(c) for c in d.columns]
    for c in d.select_dtypes(include=["object", "string"]).columns:
        d[c] = d[c].map(lambda v: clean_txt(v) if pd.notna(v) else np.nan)
d20, d21 = raw[2020], raw[2021]
def col(y, i): return raw[y].columns[i]
def key(y): return raw[y]["Response ID"].map(lambda v: f"{y}-{v}")

# ---------------------------------------------------------------- helpers
def pct_parse(v):
    """Remote-time answers -> (label, order, midpoint %). 'Less than 10%' = 5 (assumption)."""
    if pd.isna(v): return (np.nan, np.nan, np.nan)
    t = v.lower()
    if t.startswith("rarely") or "not have preferred" in t or "prefer not to work" in t:
        return ("None (0%)", 0, 0)
    if t.startswith("less than 10"): return ("Less than 10%", 1, 5)
    m = re.match(r"(\d+)%", t)
    n = int(m.group(1)); return (f"{n}%", n // 10 + 1, n)
def pct_band(mid):
    if pd.isna(mid): return np.nan
    return "None" if mid == 0 else "Low (<10-30%)" if mid <= 30 else "Mid (40-60%)" if mid <= 60 else "High (70-100%)"

LIK = {"strongly disagree":1,"somewhat disagree":2,"neither agree nor disagree":3,"somewhat agree":4,"strongly agree":5,
       "very unlikely":1,"somewhat unlikely":2,"neither unlikely or likely":3,"somewhat likely":4,"very likely":5,
       "strongly negative":1,"somewhat negative":2,"neither positive nor negative":3,"somewhat positive":4,"strongly positive":5}
def lik_scale(v):
    t = v.lower()
    return "Likelihood" if "likely" in t else "Positive/Negative" if ("positive" in t or "negative" in t) else "Agreement"
def lik_label(v):  # standard casing
    return v[0].upper() + v[1:].lower()

def prod_parse(v):
    if pd.isna(v): return (np.nan, np.nan)
    t = v.lower()
    if "about same" in t: return ("About the same", 0)
    n = int(re.search(r"(\d+)%", t).group(1))
    return (("More productive" if "more productive" in t else "Less productive"), n if "more" in t else -n)

# ---------------------------------------------------------------- dim_respondent
ind20 = sorted(d20[col(2020,3)].unique())
def ind_std(v):
    if v in ind20: return v
    m = [x for x in ind20 if x.startswith(v)]
    assert len(m) == 1, v; return m[0]
OCC = {"managers":"Managers","professionals":"Professionals","clerical":"Clerical and Administrative Workers",
       "sales":"Sales Workers","technicians":"Technicians and Trades Workers","community":"Community and Personal Service Workers",
       "labourers":"Labourers","machinery":"Machinery Operators and Drivers"}
def occ_std(v):
    t = v.split(" - ")[0].lower()
    return next(val for k, val in OCC.items() if t.startswith(k))
def org_std(v): return "Sole trader / only employee" if ("only employee" in v or "sole trader" in v) else v
def gender_std(v): return "Prefer not to say" if "rather not say" in v.lower() else v
def age_group(a):
    if pd.isna(a): return np.nan
    return "18-24" if a<25 else "25-34" if a<35 else "35-44" if a<45 else "45-54" if a<55 else "55-64" if a<65 else "65+"

dims = []
for y, d in raw.items():
    c = lambda i: d[col(y, i)]
    by = c(1).where(c(1) >= 1935)     # 1900 treated as invalid (age 120)
    ind = c(3 if y == 2020 else 4); occ = c(6 if y == 2020 else 5)
    dims.append(pd.DataFrame({
        "respondent_key": key(y), "survey_year": y, "response_id": d["Response ID"],
        "birth_year": by, "age": (y - by), "age_group": (y - by).map(age_group),
        "gender": c(2).map(gender_std),
        "industry": ind.map(ind_std),
        "occupation_major": (c(5) if y == 2020 else c(5)).map(occ_std),
        "occupation_detail": occ,
        "org_size": c(7 if y == 2020 else 6).map(org_std),
        "household": c(9 if y == 2020 else 7).str.replace(r"\s+", " ", regex=True),
        "job_tenure": c(10 if y == 2020 else 3),
        "metro_regional": c(11 if y == 2020 else 8),
        "manages_people": c(8 if y == 2020 else 96).fillna("Not answered"),
    }))
dim = pd.concat(dims, ignore_index=True)
dim["org_size"] = pd.Categorical(dim["org_size"], ["Sole trader / only employee","Between 1 and 4","Between 5 and 19","Between 20 and 199","More than 200"], ordered=True)
dim.to_csv(f"{CLEAN}/dim_respondent.csv", index=False)

# ---------------------------------------------------------------- fact_remote_time
RT = {2020: [(12,"reported","Last year (2019, pre-COVID reference)","q2020_reported_lastyear"),
             (19,"preferred","Last year (2019, pre-COVID reference)","q2020_preferred_lastyear"),
             (20,"reported","Last 3 months","q2020_reported_3m"),
             (27,"preferred","Last 3 months","q2020_preferred_3m"),
             (28,"preferred","Post-COVID (hypothetical)","post_covid_pref")],
      2021: [(9,"reported","Oct-Dec 2020","q2021_reported_q4_2020"),
             (10,"preferred","Oct-Dec 2020","q2021_preferred_q4_2020"),
             (11,"reported","2021 year to date","q2021_reported_ytd"),
             (12,"preferred","2021 year to date","q2021_preferred_ytd"),
             (13,"preferred","Post-COVID (hypothetical)","post_covid_pref")]}
rows = []
for y, specs in RT.items():
    for i, kind, ref, qid in specs:
        s = raw[y][col(y, i)]; p = s.map(pct_parse)
        t = pd.DataFrame({"respondent_key": key(y), "survey_year": y, "question_id": qid, "measure": kind, "reference_period": ref,
                          "answer_raw": s, "pct_label": p.str[0], "pct_order": p.str[1], "pct_mid": p.str[2]})
        t["pct_band"] = t["pct_mid"].map(pct_band)
        rows.append(t.dropna(subset=["answer_raw"]))
f_rt = pd.concat(rows, ignore_index=True)
f_rt["directly_comparable_across_years"] = (f_rt.question_id == "post_covid_pref")
f_rt.to_csv(f"{CLEAN}/fact_remote_time.csv", index=False)

# ---------------------------------------------------------------- fact_productivity
rows = []
for y, specs in {2020: [(32, "Self (remote vs workplace)")], 2021: [(107, "Self (remote vs workplace)"), (108, "Managers rating their team")]}.items():
    for i, who in specs:
        s = raw[y][col(y, i)]; p = s.map(prod_parse)
        t = pd.DataFrame({"respondent_key": key(y), "survey_year": y, "rated_party": who, "answer_raw": s,
                          "direction": p.str[0], "change_pct": p.str[1]})
        rows.append(t.dropna(subset=["answer_raw"]))
f_prod = pd.concat(rows, ignore_index=True)
f_prod.to_csv(f"{CLEAN}/fact_productivity.csv", index=False)

# ---------------------------------------------------------------- fact_likert (long, blanks dropped)
LK = {2020: [(range(13,19),"Experience: last year","Last year","Organisation & experience"),
             (range(21,27),"Experience: last 3 months","Last 3 months","Organisation & experience"),
             (range(29,32),"Post-COVID expectations","Post-COVID (hypothetical)","Post-COVID expectations")],
      2021: [(range(20,24),"Employer policy","Current","Employer policy"),
             (range(25,32),"Experience: last 6 months","Last 6 months","Organisation & experience"),
             (range(34,37),"Post-COVID expectations","Post-COVID (hypothetical)","Post-COVID expectations"),
             (range(93,96),"Wellbeing","Current","Wellbeing"),
             (range(98,107),"Manager perceptions (managers only)","Current","Managing remote staff"),
             ([24],"Feeling about employer policy","Current","Employer policy"),
             ([32],"Remote working: positive/negative for employer","Current","Employer policy")]}
rows = []
for y, blocks in LK.items():
    for rng, block, ref, theme in blocks:
        for i in rng:
            c = col(y, i); s = raw[y][c]
            stmt = c.split(" - ")[-1] if " - " in c else c.split("?")[0]
            if i == 24 and y == 2021: stmt = "How do you feel about your employer's remote working policy?"
            if i == 32 and y == 2021: stmt = "Is remote working a positive or negative for your employer?"
            t = pd.DataFrame({"respondent_key": key(y), "survey_year": y, "block": block, "theme": theme, "reference_period": ref,
                              "statement": stmt.strip(), "response": s.map(lambda v: lik_label(v) if pd.notna(v) else v)})
            t = t.dropna(subset=["response"])
            t["score_1_5"] = t.response.str.lower().map(LIK)
            assert t.score_1_5.notna().all(), (y, i, t[t.score_1_5.isna()].response.unique())
            t["scale"] = t.response.map(lik_scale)
            rows.append(t)
f_lik = pd.concat(rows, ignore_index=True)
f_lik.to_csv(f"{CLEAN}/fact_likert.csv", index=False)

# ---------------------------------------------------------------- fact_time_allocation
ACT = {"Preparing for work and commuting":"Preparing & commuting","Working":"Working","Personal and family time":"Personal & family",
       "Caring and domestic responsibilities":"Caring & domestic","Sleep":"Sleep"}
TA = {2020: [(33,"Workplace day"),(34,"Workplace day"),(35,"Workplace day"),(36,"Workplace day"),
             (37,"Remote day"),(38,"Remote day"),(39,"Remote day"),(40,"Remote day")],
      2021: [(i,"Workplace day") for i in range(37,42)] + [(i,"Remote day") for i in range(42,47)]}
rows = []
for y, specs in TA.items():
    for i, loc in specs:
        c = col(y, i); act = ACT[c.split(" - ")[-1].strip()]
        rows.append(pd.DataFrame({"respondent_key": key(y), "survey_year": y, "day_type": loc, "activity": act, "hours_raw": raw[y][c]}))
f_ta = pd.concat(rows, ignore_index=True).dropna(subset=["hours_raw"])
tot = f_ta.groupby(["respondent_key", "day_type"]).hours_raw.transform("sum")
mx = f_ta.groupby(["respondent_key", "day_type"]).hours_raw.transform("max")
f_ta["flag_invalid"] = (f_ta.hours_raw < 0) | (f_ta.hours_raw > 24) | (tot > 24.05) | (mx > 24)
f_ta["hours_clean"] = f_ta.hours_raw.where(~f_ta.flag_invalid)
f_ta["comparable_across_years"] = f_ta.activity != "Sleep"
f_ta.to_csv(f"{CLEAN}/fact_time_allocation.csv", index=False)

# ---------------------------------------------------------------- fact_maxdiff (most/least style blocks)
def parse_set(c): return [clean_txt(x) for x in c.split(" - ", 1)[1].split(" ; ")]
MD = {2020: [("barrier_to_remote_work", range(41,61)), ("best_worst_aspect_of_remote_work", range(61,73))],
      2021: [("barrier_when_colleagues_remote", range(65,93))]}
rows = []; md_notes = []
for y, groups in MD.items():
    for g, rng in groups:
        rng = list(rng)
        for n, i in enumerate(rng):
            c = col(y, i); is_most = ("most significant" in c or "best aspect" in c or "biggest" in c)
            shown = list(dict.fromkeys(parse_set(c)))            # de-duplicate repeated labels in headers
            s = raw[y][c].dropna()
            unseen = set(s.unique()) - set(shown)
            if unseen: shown += sorted(unseen); md_notes.append(f"{y} col {i}: answer options not in header added to shown-set: {sorted(unseen)}")
            rows.append(pd.DataFrame({"respondent_key": key(y)[s.index], "survey_year": y, "question_group": g, "block_no": n // 2 + 1,
                                      "pick_type": "Most (biggest/best)" if is_most else "Least (smallest/worst)",
                                      "item": s.values, "options_shown": " | ".join(shown)}))
f_md = pd.concat(rows, ignore_index=True)
f_md.to_csv(f"{CLEAN}/fact_maxdiff.csv", index=False)
# best-worst score table: score = (times most - times least) / times shown
def bw(g):
    out = []
    for (y, qg), d in f_md.groupby(["survey_year", "question_group"]):
        # exposure: respondents answering a block x blocks containing the item
        blocks = d.drop_duplicates(["block_no", "pick_type"])[["block_no", "options_shown"]].drop_duplicates("block_no")
        for item in sorted(d.item.unique()):
            exp = sum(d[(d.block_no == b)].respondent_key.nunique() for b, o in zip(blocks.block_no, blocks.options_shown) if item in o.split(" | "))
            most = ((d.item == item) & d.pick_type.str.startswith("Most")).sum(); least = ((d.item == item) & d.pick_type.str.startswith("Least")).sum()
            out.append((y, qg, item, exp, most, least, round(100*most/exp,1), round(100*least/exp,1), round(100*(most-least)/exp,1)))
    return pd.DataFrame(out, columns=["survey_year","question_group","item","times_shown","times_most","times_least","pct_most","pct_least","best_worst_score"])
bwt = bw(f_md); bwt.to_csv(f"{CLEAN}/fact_maxdiff_scores.csv", index=False)

# ---------------------------------------------------------------- fact_barrier_change_2021
rows = []
for i in range(49, 65):
    c = col(2021, i); s = raw[2021][c]
    rows.append(pd.DataFrame({"respondent_key": key(2021), "survey_year": 2021, "barrier": c.split(" - ")[-1].strip(), "response": s}))
fb = pd.concat(rows, ignore_index=True)
fb["is_barrier_for_respondent"] = fb.response != "Not a barrier for me"
fb["direction"] = fb.response.map(lambda v: "Improved" if "improved" in v else "Worsened" if "worsened" in v else "Stayed the same" if "same" in v else "Not a barrier")
fb.to_csv(f"{CLEAN}/fact_barrier_change_2021.csv", index=False)

# ---------------------------------------------------------------- fact_policy_hybrid_2021 (one row / respondent)
d = d21; c = lambda i: d[col(2021, i)]
ph = pd.DataFrame({"respondent_key": key(2021), "policy_updated": c(14), "worked_hybrid_6m": c(15),
    "hybrid_freq_actual": c(16), "hybrid_freq_preferred": c(17), "employer_requires_attendance": c(18),
    "required_attendance_pct": c(19), "most_supportive_of_remote": c(33), "would_consider_pay_cut_for_remote": c(47),
    "max_pay_cut_pct": (c(48) * 100)})
for k_ in ["hybrid_freq_actual", "hybrid_freq_preferred", "required_attendance_pct"]:
    ph[k_ + "_mid"] = ph[k_].map(pct_parse).str[2]
ph["hybrid_pref_minus_actual_pts"] = ph.hybrid_freq_preferred_mid - ph.hybrid_freq_actual_mid
ph.to_csv(f"{CLEAN}/fact_policy_hybrid_2021.csv", index=False)

# ---------------------------------------------------------------- question dictionary
qd = []
for y, d in raw.items():
    for i, c in enumerate(d.columns): qd.append((y, i, c))
qd = pd.DataFrame(qd, columns=["survey_year", "col_index", "question_text"])
def theme_of(r):
    y, i = r.survey_year, r.col_index
    sets = {2020: [(range(0,12),"Demographics/employment"),(range(12,13),"Remote time reported"),(range(13,19),"Experience statements (last year)"),
                   (range(19,20),"Remote time preferred"),(range(20,21),"Remote time reported"),(range(21,27),"Experience statements (last 3 months)"),
                   (range(27,29),"Remote time preferred"),(range(29,32),"Post-COVID expectations"),(range(32,33),"Productivity"),
                   (range(33,41),"Time allocation"),(range(41,61),"Barriers (most/least)"),(range(61,73),"Best/worst aspects")],
            2021: [(range(0,9),"Demographics/employment"),(range(9,14),"Remote time"),(range(14,20),"Hybrid & policy"),(range(20,25),"Employer policy"),
                   (range(25,32),"Experience statements (last 6 months)"),(range(32,34),"Employer perceptions"),(range(34,37),"Post-COVID expectations"),
                   (range(37,47),"Time allocation"),(range(47,49),"Pay-cut trade-off"),(range(49,65),"Barrier change"),(range(65,93),"Colleague-remote barriers"),
                   (range(93,96),"Wellbeing"),(range(96,107),"Managers"),(range(107,109),"Productivity")]}[y]
    return next(t for rg, t in sets if i in rg)
qd["theme"] = qd.apply(theme_of, axis=1)
COMP_Y = {"post_covid": "Comparable (identical wording)"}
def comp(r):
    t, i, y = r.theme, r.col_index, r.survey_year
    if t == "Demographics/employment": return "Comparable (harmonised categories)"
    if t == "Post-COVID expectations": return "Comparable (identical wording)"
    if t == "Productivity": return "Comparable (identical wording, self-reported)" if not (y == 2021 and i == 108) else "2021 only (managers)"
    if (y, i) in [(2020, 28), (2021, 13)]: return "Comparable (identical wording)"
    if t.startswith("Remote time") or t.startswith("Experience statements") or t == "Time allocation": return "Comparable with caveat (reference period/wording differs)"
    if t in ("Barriers (most/least)", "Best/worst aspects"): return "2020 only (different option sets)"
    return "2021 only"
qd["comparability"] = qd.apply(comp, axis=1)
qd["missing_n"] = [raw[r.survey_year].iloc[:, r.col_index].isna().sum() for r in qd.itertuples()]
qd["missing_pct"] = (qd.missing_n / qd.survey_year.map({y: len(d) for y, d in raw.items()}) * 100).round(1)
qd.to_csv(f"{CLEAN}/question_dictionary.csv", index=False)

# ---------------------------------------------------------------- data-quality report
L("# Data-Quality Assessment - Remote Work Survey 2020 & 2021"); L()
L("## 1. Structure"); L("| File | Rows | Columns | Duplicate Response IDs | Fully duplicated rows |"); L("|---|---|---|---|---|")
for y, d in raw.items(): L(f"| {y}_rws.csv | {len(d):,} | {d.shape[1]} | {d['Response ID'].duplicated().sum()} | {d.duplicated().sum()} |")
L(); L("Response ID is unique within each file but is NOT a cross-year identifier. A `respondent_key` (`YYYY-ID`) is used. No panel matching.")
L(); L("## 2. Missing values: structural (skip logic) vs. true gaps"); L("| Year | Question (shortened) | Missing n | Missing % | Likely reason |"); L("|---|---|---|---|---|")
reason = {(2020,8):"Manager question not answered by 136",(2020,28):"Same 136 rows as manager question",
          (2021,16):"Only asked if worked hybrid (No=591)",(2021,17):"Only asked if worked hybrid",(2021,19):"Only if employer requires attendance",
          (2021,48):"Only if would consider pay cut (No=1,027)",(2021,97):"Managers only (non-managers=815)",(2021,108):"Managers whose staff work remotely"}
for r in qd[qd.missing_n > 0].sort_values(["survey_year","col_index"]).itertuples():
    why = reason.get((r.survey_year, r.col_index), "Skip logic (see notes)" if r.missing_pct > 20 else "")
    if 13 <= r.col_index <= 18 and r.survey_year == 2020: why = "Skipped if 'Rarely or never' remote last year (n=250)"
    if 21 <= r.col_index <= 26 and r.survey_year == 2020: why = "Skipped if no remote work in last 3 months"
    if r.survey_year == 2021 and 65 <= r.col_index <= 92: why = "Asked only of those with remote colleagues at workplace"
    if r.survey_year == 2021 and 98 <= r.col_index <= 106: why = "Managers only"
    if r.survey_year == 2021 and 37 <= r.col_index <= 46: why = "Unanswered time-allocation cell (not applicable day type?)"
    L(f"| {r.survey_year} | {r.question_text[:70]}... | {r.missing_n} | {r.missing_pct}% | {why} |")
L(); L("Rule applied: blanks are never recoded to 'No' or 0. Long tables hold answered rows only, so counts = valid respondents for that question (the correct denominator).")
L(); L("## 3. Inconsistent categories and fixes"); 
L("- Column names carried trailing/double spaces and curly apostrophes -> whitespace/apostrophes normalised.")
L("- Industry: 2021 names lacked the word 'Services' for 7 industries -> mapped to 2020 names.")
L("- Occupation: 2020 has a major-group column; 2021 has only detailed ANZSCO-style text -> major group derived from text before ' - '; labels harmonised.")
L("- Org size: 'I am the only employee' (2020) vs 'I am a sole trader/owner-operator' (2021) -> 'Sole trader / only employee'.")
L("- Gender: 'Rather not say' / 'I would rather not say' -> 'Prefer not to say'. 2021 also has 'Other' (n=1). Small groups should not be shown on their own (privacy).")
L("- Household: 'One  parent family' (double space) fixed.")
L("- Remote-time answers are text ('Rarely or never', 'I would not have preferred...', 'Less than 10%', '20%'...) -> parsed to label, order, midpoint %. 'Rarely/never' and 'would not prefer' = 0; 'Less than 10%' = 5 (assumption).")
L("- Likert text -> 1-5 scores (agreement, likelihood, positive/negative kept as separate scales). Ordinal scores support medians and %-agree, treat means with caution.")
L("- Productivity text -> direction + signed % change (e.g. 'I'm 20% less productive' = -20). Self-reported, not measured output.")
L(); L("## 4. Outliers and invalid values")
by20 = raw[2020][col(2020,1)]
L(f"- 2020 birth year: {int((by20<1935).sum())} value(s) below 1935 (min {by20.min()}) -> set to blank, age group blank.")
t = f_ta
for y in (2020, 2021):
    x = t[t.survey_year == y]
    L(f"- {y} time allocation: {int(x.flag_invalid.sum())} of {len(x):,} cells flagged invalid (negative, >24h, or a day's activities totalling >24h) and excluded from `hours_clean`; raw value kept in `hours_raw`.")
neg = (raw[2020].iloc[:, 33:41] < 0).sum().sum()
L(f"- 2020 negative hour values: {int(neg)}. 2020 workplace/remote day totals are well below 24h on average because 2020 has no Sleep category; 2021 asks totals to equal 24h (a handful differ by rounding, e.g. 23.95).")
L(); L("## 5. Comparability between 2020 and 2021"); L("| Topic | 2020 | 2021 | Verdict |"); L("|---|---|---|---|")
L("| Preferred remote time post-COVID | Imagine COVID cured... | Same wording | **Comparable** |")
L("| Post-COVID employer expectations (3 statements) | Same | Same | **Comparable** |")
L("| Self-reported productivity | Same wording | Same wording | **Comparable** (self-reported) |")
L("| Reported/preferred remote time | Last year; last 3 months | Oct-Dec 2020; 2021 YTD | **Not equivalent** (different reference periods) |")
L("| Experience statements (6) | Last year / last 3 months | Last 6 months | Caveat: wording same, period differs |")
L("| Time allocation | 4 activities, no sleep, no 24h rule | 5 activities incl. sleep, sums to 24h | Compare the 4 shared activities only, with caveat |")
L("| Barriers | Most/least significant (6-option blocks) | Improved/worsened + colleague-barrier blocks | **Not comparable** - separate pages/views |")
L("| Hybrid, policy, pay cut, manager items | - | 2021 only | 2021 only |")
L(); L("## 6. Barrier questions: structure note")
L("Barrier and aspect questions are best-worst blocks: each respondent saw several blocks of 4-6 options and picked a most and a least. Options appear in different numbers of blocks, so raw counts are not comparable between options. Use `fact_maxdiff_scores`: pct_most, pct_least and best_worst_score = (most - least) / times shown. Positive means more often picked as the biggest barrier.")
for n_ in md_notes: L(f"- note: {n_}")
L(); L("## 7. Output tables"); 
for f in sorted(os.listdir(CLEAN)): 
    n = len(pd.read_csv(os.path.join(CLEAN, f))); L(f"- `{f}`: {n:,} rows")
open(f"{DOCS}/data_quality_report.md", "w").write("\n".join(log))
print("\n".join(log[-14:]))
print(bwt[bwt.survey_year==2020].sort_values("best_worst_score", ascending=False).head(6))
