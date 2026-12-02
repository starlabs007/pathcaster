# §11 Rule data and source governance

> Part of the [PathCaster PRD](README.md). This file has the rules for tax, benefit and premium values ("rule data"): what each value stores, which values are likely to change, the assumption sources for inflation and returns, and how rule updates are released. **Values are not written here.** They are in the `## Parameters (United States)` table of each [category file](../foundation/research/strategy_catalog_index.md), with ID, value, year, source and change risk.

Features: [F-P1](07_features/rules_transparency.md#f-p1), [F-P2](07_features/rules_transparency.md#f-p2), [F-W10](07_features/withdrawals_risk.md#f-w10). Base: synthesis §5.1 #6 and §8; D7; D11; D17; Q49.

## 11.1 What every rule value stores

Each value the engine uses is versioned data, not a constant in code (synthesis §8, D7, D11):

| Field | Meaning |
|---|---|
| Parameter ID | The permanent `Cn-Pnn` ID from the category table |
| Value | The number, table or rule text |
| Applies to | Tax year, coverage year or plan year |
| Effective dates | Start and end date in law (for example, a sunset) |
| Jurisdiction | United States federal at launch (D7) |
| Source | Link to the primary source, and its publication or retrieval date |
| Last verified | The date someone last checked the value against the source |
| Change risk | Annual / Sunset YYYY / Pending / Stable (the category-table scale) |
| Index pattern | Price-indexed / wage-indexed / other index / not indexed, as the law or program sets it (§11.4) |
| Rounding | The rounding rule for an indexed value, from its source (for example, round down to a multiple of $50 under 26 U.S.C. §1(f)(7)) |
| Rule version | The release of the rule set that holds this value |

## 11.2 Rules with high change risk

These parameters are "Pending" or "Sunset" in the category tables on December 1, 2026. The engine must apply their end dates, and a new law or final rule must trigger a rule update (§11.5).

| Parameter | Rule | Change risk | Features |
|---|---|---|---|
| C2-P04, C2-P05, C2-P28 | Enhanced senior deduction: amount, phaseout start, phaseout rate | Sunset 2028 (C2-P28: recheck the final 2026 form) | F-X3 |
| C2-P24 | Conversion of after-tax IRA money (backdoor Roth) | Pending | F-S4 |
| C5-P18 | Premium tax credit income ceiling | Pending | F-M3 |
| C5-P19 | Repayment cap on excess advance credit | Pending | F-M3 |
| C7-P01 | RMD applicable age (1959 birth year per proposed regulations) | Pending | F-S12 |

Also watch (not Pending, but with an open review): C7-P07 Uniform Lifetime Table (a review is expected by about 2030, A6); C2-P11 NIIT thresholds are not indexed, so more households reach them each year (3a).

## 11.3 Assumption reference sources

These are not rules. They are published assumptions that the app shows as reference (item 8b). Each one is a parameter in its category table ([Category 5](../foundation/research/categories/category_05_healthcare_planning.md#parameters-united-states), [Category 7](../foundation/research/categories/category_07_withdrawal_portfolio_strategies.md#parameters-united-states)), so that a yearly update changes one table row.

| Parameter | Use in the app | Source (opened December 1, 2026) |
|---|---|---|
| C7-P08 | **Inflation pre-fill** (F-W4): the one official long-run value. Also the COLA start (F-I7) | SSA, 2026 OASDI Trustees Report, intermediate assumptions |
| C7-P09 | Return reference panel entry (F-W10) | Vanguard return forecasts (10-year) |
| C7-P10 | Return reference panel entry (F-W10) | J.P. Morgan 2027 Long-Term Capital Market Assumptions (10–15 years) |
| C7-P11 | Return reference panel entry (F-W10) | Schwab 2026 Long-Term Capital Market Expectations (10 years) |
| C5-P23 | Health-cost growth panel entry (F-M13); opened December 1, 2026 | 2026 Medicare Trustees Report: per capita Part B + Part D cost growth; total Part B cost growth |
| C5-P24 | Health-cost growth panel entry (F-M13); opened December 1, 2026 | CMS National Health Expenditure Projections 2025–34 (totals, not per person) |

**Why SSA for inflation (item 8b allowed SSA or CBO):** the Trustees Report states one long-run CPI assumption with low, intermediate and high values. The CBO page opened ([The Budget and Economic Outlook: 2026 to 2036](https://www.cbo.gov/publication/61882), February 11, 2026) states its inflation path for PCE inflation ("roughly in line with the Federal Reserve's long-run goal of 2 percent in 2030"), not for the CPI; CBO's CPI series is in a data file that was not opened. SSA's measure is the CPI-W, which also drives the Social Security COLA, so "COLA follows inflation" uses the same index.

**Experts disagree on returns.** The three panel sources give different U.S. stock values for different horizons and dates (see C7-P09 to C7-P11). The panel must show each value with its source, horizon and date, and must not average them or pick one (D15, F-W10.2). The panel list is a starting set, not final; Phase 4 designs the panel.

### Pattern: reference-panel input

Named and approved December 1, 2026 (review finding 5). Use this pattern for every user assumption about the future that published sources estimate and that the app must not choose (D15).

1. **Blank start.** The input starts blank. The app does not pre-fill, average or pick a value.
2. **Panel.** Next to the input, a panel lists published, dated sources. Each entry shows the source, what it measures, the period, the value or range, the publication date and a link.
3. **The user types the value.** There is no "use this" button and nothing is pre-selected.
4. **Disclosure.** The panel says that the sources measure different things and disagree, and that the values are not forecasts by the app.
5. **Rule data.** Each panel entry is a research-reference parameter in a category table. The panel is rule data (F-P1): a new source edition changes one table row.
6. **While blank.** Each input states what the engine does while the input is blank, and labels it on every result that it affects (F-P5).
7. **Advice flag.** A feature that uses this pattern has Advice = Yes, with the controls in [§12](12_advice_boundary.md).

| Input | Feature | While blank | Panel parameters |
|---|---|---|---|
| Expected return for each asset class | F-W4.2, F-W10 | No withdrawals, balances or outcome strip: cash-flow view only (F-W4.6) | C7-P09, C7-P10, C7-P11 |
| Health-cost growth | F-M13 | Health costs grow with the timeline inflation, labeled "health-cost growth not entered: grows with inflation" | C5-P23, C5-P24 |

Not this pattern: inflation is pre-filled from one official source (approved exception, item 8b), and COLA follows inflation (F-I7). Candidates to review later: yield (F-W4.7) and fees (F-W4.1), which have no panel sources yet.

## 11.4 Values for future years

The category tables hold values for 2026 and some for 2027. A projection runs for decades. Rule (O-8, option B, approved December 1, 2026). For a year with no published value:

1. **Indexed values** (price-indexed, wage-indexed or other index) grow from the last published value with the timeline's inflation rate (F-W4). The engine applies the value's rounding rule each year. Examples: bracket edges and the standard deduction (the law uses the chained CPI, [26 U.S.C. §1(f)(3)](https://www.law.cornell.edu/uscode/text/26/1)); the Social Security wage base (the law uses the national average wage index, [SSA](https://www.ssa.gov/oact/COLA/cbb.html)).
2. **Values that are not indexed** stay at their value in law. Examples: NIIT thresholds (C2-P11), Social Security taxation base amounts (C2-P27), the SE tax minimum (C2-P31).
3. **End dates in law** (§11.2) apply.
4. Each projected value is labeled "projected" with the inflation rate used (F-P4). The label also names the index the law uses (price, wage, or program cost), so the user sees that the inflation rate stands in for that index and is not a forecast of it (review 2 P3-02). A published value always replaces a projected one at the next rule update (§11.5).

The Part B standard premium (C5-P07) and the IRMAA amounts (C5-P10) are set each year from program costs, not by a price index. For years with no published value they grow with the timeline's health-cost growth (F-M13), not with general inflation. The IRMAA income thresholds (C5-P09) are price-indexed and follow rule 1.

In today's dollars (approval 5b), an indexed limit stays flat. The law uses the chained CPI, and the inflation pre-fill is a CPI-W value (C7-P08). If the chained CPI grows more slowly than the CPI-W, projected limits grow slightly faster than the law makes them grow. This gap is an assumption: it is not yet measured from an opened source (F-P12 "reconsider when"). A separate projected index for each pattern is F-P12 (Later).

Wage-indexed values have the same kind of gap. The Social Security wage base (C6-P05) for year Y is the 1994 base times the ratio of the national average wage index for year Y − 2 to the 1992 index, rounded to a multiple of $300 ([SSA, Contribution and benefit base determination](https://www.ssa.gov/oact/COLA/cbbdet.html), opened December 1, 2026). Wages and prices can grow at different rates. If wages grow faster than the timeline's inflation, the projected wage base is too low, so the Social Security tax (F-X17) and self-employment tax (F-I2.3) on earnings above it are too low. This gap is not measured either (F-P12 "reconsider when").

The reference cases keep frozen 2026 values (rule 1A) as test fixtures only.

## 11.5 Rule updates

- A rule set is released as a version. A timeline shows the version it used (F-P2).
- Before a rule set is used in a user-facing result, it must pass the reference-case regression suite (all cases in the reference-case file, NF-18) and the formula and boundary checks that D17 requires.
- Each changed value records its new source and last-verified date.
- **Still open (Q49):** the source hierarchy, the last-verified policy and the review process. They are owned by product / domain QA and must be set before public launch ([§14](14_release_open_items.md#14-release-gates)).
