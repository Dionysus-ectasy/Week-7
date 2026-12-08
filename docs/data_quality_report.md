# Data-Quality Assessment - Remote Work Survey 2020 & 2021

## 1. Structure
| File | Rows | Columns | Duplicate Response IDs | Fully duplicated rows |
|---|---|---|---|---|
| 2020_rws.csv | 1,507 | 73 | 0 | 0 |
| 2021_rws.csv | 1,512 | 109 | 0 | 0 |

Response ID is unique within each file but is NOT a cross-year identifier. A `respondent_key` (`YYYY-ID`) is used. No panel matching.

## 2. Missing values: structural (skip logic) vs. true gaps
| Year | Question (shortened) | Missing n | Missing % | Likely reason |
|---|---|---|---|---|
| 2020 | Do you manage people as part of your current occupation?... | 136 | 9.0% | Manager question not answered by 136 |
| 2020 | Thinking about remote working last year, how strongly do you agree or ... | 250 | 16.6% | Skipped if 'Rarely or never' remote last year (n=250) |
| 2020 | Thinking about remote working last year, how strongly do you agree or ... | 250 | 16.6% | Skipped if 'Rarely or never' remote last year (n=250) |
| 2020 | Thinking about remote working last year, how strongly do you agree or ... | 250 | 16.6% | Skipped if 'Rarely or never' remote last year (n=250) |
| 2020 | Thinking about remote working last year, how strongly do you agree or ... | 250 | 16.6% | Skipped if 'Rarely or never' remote last year (n=250) |
| 2020 | Thinking about remote working last year, how strongly do you agree or ... | 250 | 16.6% | Skipped if 'Rarely or never' remote last year (n=250) |
| 2020 | Thinking about remote working last year, how strongly do you agree or ... | 250 | 16.6% | Skipped if 'Rarely or never' remote last year (n=250) |
| 2020 | Thinking about remote working in the last 3 months, how strongly do yo... | 31 | 2.1% | Skipped if no remote work in last 3 months |
| 2020 | Thinking about remote working in the last 3 months, how strongly do yo... | 31 | 2.1% | Skipped if no remote work in last 3 months |
| 2020 | Thinking about remote working in the last 3 months, how strongly do yo... | 31 | 2.1% | Skipped if no remote work in last 3 months |
| 2020 | Thinking about remote working in the last 3 months, how strongly do yo... | 31 | 2.1% | Skipped if no remote work in last 3 months |
| 2020 | Thinking about remote working in the last 3 months, how strongly do yo... | 31 | 2.1% | Skipped if no remote work in last 3 months |
| 2020 | Thinking about remote working in the last 3 months, how strongly do yo... | 31 | 2.1% | Skipped if no remote work in last 3 months |
| 2020 | Imagine that COVID-19 is cured or eradicated. Going forward, how much ... | 136 | 9.0% | Same 136 rows as manager question |
| 2021 | How often do you work this way?... | 591 | 39.1% | Only asked if worked hybrid (No=591) |
| 2021 | How often would you like to work this way?... | 591 | 39.1% | Only asked if worked hybrid |
| 2021 | How much of your work time does your employer's policy require you to ... | 750 | 49.6% | Only if employer requires attendance |
| 2021 | Think about your experience this year. On a day when you attend your e... | 3 | 0.2% | Unanswered time-allocation cell (not applicable day type?) |
| 2021 | Think about your experience this year. On a day when you attend your e... | 3 | 0.2% | Unanswered time-allocation cell (not applicable day type?) |
| 2021 | Think about your experience this year. On a day when you attend your e... | 17 | 1.1% | Unanswered time-allocation cell (not applicable day type?) |
| 2021 | Think about your experience this year. On a day when you attend your e... | 5 | 0.3% | Unanswered time-allocation cell (not applicable day type?) |
| 2021 | Think about your experience this year. On a day when you attend your e... | 12 | 0.8% | Unanswered time-allocation cell (not applicable day type?) |
| 2021 | Think about your experience this year. On a day when you work remotely... | 24 | 1.6% | Unanswered time-allocation cell (not applicable day type?) |
| 2021 | Think about your experience this year. On a day when you work remotely... | 3 | 0.2% | Unanswered time-allocation cell (not applicable day type?) |
| 2021 | Think about your experience this year. On a day when you work remotely... | 18 | 1.2% | Unanswered time-allocation cell (not applicable day type?) |
| 2021 | Think about your experience this year. On a day when you work remotely... | 7 | 0.5% | Unanswered time-allocation cell (not applicable day type?) |
| 2021 | Think about your experience this year. On a day when you work remotely... | 9 | 0.6% | Unanswered time-allocation cell (not applicable day type?) |
| 2021 | What is the biggest pay cut you would accept? Please give your answer ... | 1027 | 67.9% | Only if would consider pay cut (No=1,027) |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Think about when you worked at your employer's workplace and some of y... | 616 | 40.7% | Asked only of those with remote colleagues at workplace |
| 2021 | Do employees you manage ever work remotely?... | 815 | 53.9% | Managers only (non-managers=815) |
| 2021 | How strongly do you agree or disagree with the following statements? -... | 917 | 60.6% | Managers only |
| 2021 | How strongly do you agree or disagree with the following statements? -... | 917 | 60.6% | Managers only |
| 2021 | How strongly do you agree or disagree with the following statements? -... | 917 | 60.6% | Managers only |
| 2021 | How strongly do you agree or disagree with the following statements? -... | 917 | 60.6% | Managers only |
| 2021 | How strongly do you agree or disagree with the following statements? -... | 917 | 60.6% | Managers only |
| 2021 | How strongly do you agree or disagree with the following statements? -... | 917 | 60.6% | Managers only |
| 2021 | How strongly do you agree or disagree with the following statements? -... | 917 | 60.6% | Managers only |
| 2021 | How strongly do you agree or disagree with the following statements? -... | 917 | 60.6% | Managers only |
| 2021 | How strongly do you agree or disagree with the following statements? -... | 917 | 60.6% | Managers only |
| 2021 | Now think about the productivity of the employees you manage. Roughly ... | 815 | 53.9% | Managers whose staff work remotely |

Rule applied: blanks are never recoded to 'No' or 0. Long tables hold answered rows only, so counts = valid respondents for that question (the correct denominator).

## 3. Inconsistent categories and fixes
- Column names carried trailing/double spaces and curly apostrophes -> whitespace/apostrophes normalised.
- Industry: 2021 names lacked the word 'Services' for 7 industries -> mapped to 2020 names.
- Occupation: 2020 has a major-group column; 2021 has only detailed ANZSCO-style text -> major group derived from text before ' - '; labels harmonised.
- Org size: 'I am the only employee' (2020) vs 'I am a sole trader/owner-operator' (2021) -> 'Sole trader / only employee'.
- Gender: 'Rather not say' / 'I would rather not say' -> 'Prefer not to say'. 2021 also has 'Other' (n=1). Small groups should not be shown on their own (privacy).
- Household: 'One  parent family' (double space) fixed.
- Remote-time answers are text ('Rarely or never', 'I would not have preferred...', 'Less than 10%', '20%'...) -> parsed to label, order, midpoint %. 'Rarely/never' and 'would not prefer' = 0; 'Less than 10%' = 5 (assumption).
- Likert text -> 1-5 scores (agreement, likelihood, positive/negative kept as separate scales). Ordinal scores support medians and %-agree, treat means with caution.
- Productivity text -> direction + signed % change (e.g. 'I'm 20% less productive' = -20). Self-reported, not measured output.

## 4. Outliers and invalid values
- 2020 birth year: 2 value(s) below 1935 (min 1900) -> set to blank, age group blank.
- 2020 time allocation: 41 of 12,056 cells flagged invalid (negative, >24h, or a day's activities totalling >24h) and excluded from `hours_clean`; raw value kept in `hours_raw`.
- 2021 time allocation: 0 of 15,019 cells flagged invalid (negative, >24h, or a day's activities totalling >24h) and excluded from `hours_clean`; raw value kept in `hours_raw`.
- 2020 negative hour values: 1. 2020 workplace/remote day totals are well below 24h on average because 2020 has no Sleep category; 2021 asks totals to equal 24h (a handful differ by rounding, e.g. 23.95).

## 5. Comparability between 2020 and 2021
| Topic | 2020 | 2021 | Verdict |
|---|---|---|---|
| Preferred remote time post-COVID | Imagine COVID cured... | Same wording | **Comparable** |
| Post-COVID employer expectations (3 statements) | Same | Same | **Comparable** |
| Self-reported productivity | Same wording | Same wording | **Comparable** (self-reported) |
| Reported/preferred remote time | Last year; last 3 months | Oct-Dec 2020; 2021 YTD | **Not equivalent** (different reference periods) |
| Experience statements (6) | Last year / last 3 months | Last 6 months | Caveat: wording same, period differs |
| Time allocation | 4 activities, no sleep, no 24h rule | 5 activities incl. sleep, sums to 24h | Compare the 4 shared activities only, with caveat |
| Barriers | Most/least significant (6-option blocks) | Improved/worsened + colleague-barrier blocks | **Not comparable** - separate pages/views |
| Hybrid, policy, pay cut, manager items | - | 2021 only | 2021 only |

## 6. Barrier questions: structure note
Barrier and aspect questions are best-worst blocks: each respondent saw several blocks of 4-6 options and picked a most and a least. Options appear in different numbers of blocks, so raw counts are not comparable between options. Use `fact_maxdiff_scores`: pct_most, pct_least and best_worst_score = (most - least) / times shown. Positive means more often picked as the biggest barrier.
- note: 2020 col 55: answer options not in header added to shown-set: ['Caring responsibilities', 'Difficulty collaborating remotely', 'IT equipment (computer, printer, etc.)', 'Lack of remote working skills', 'Management discourages remote working', 'My living situation (e.g. location, home size, who I live with)']
- note: 2020 col 57: answer options not in header added to shown-set: ["I have tasks that can't be done remotely", "My organisation's software and systems", 'My workspace (e.g. suitable chair, lighting, noise levels, facilities)']
- note: 2020 col 59: answer options not in header added to shown-set: ['Cyber security', 'Lack of motivation']

## 7. Output tables
- `dim_respondent.csv`: 3,019 rows
- `fact_barrier_change_2021.csv`: 24,192 rows
- `fact_likert.csv`: 55,002 rows
- `fact_maxdiff.csv`: 73,312 rows
- `fact_maxdiff_scores.csv`: 34 rows
- `fact_policy_hybrid_2021.csv`: 1,512 rows
- `fact_productivity.csv`: 3,716 rows
- `fact_remote_time.csv`: 14,959 rows
- `fact_time_allocation.csv`: 27,075 rows
- `question_dictionary.csv`: 182 rows