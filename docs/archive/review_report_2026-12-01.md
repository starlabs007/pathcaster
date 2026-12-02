# PathCaster PRD Review — 2026-12-01

> **Archived December 2, 2026.** Findings addressed in PR #29.

## Executive summary

Reviewed the complete PRD file set indexed by `docs/prd/README.md` on branch `dev`: the index, all section files, the feature-area index, and all eight feature-area files (18 Markdown files in total).

The PRD has a clear structure and generally strong traceability. The feature inventory reconciles: **118 unique features** (78 Launch, 23 Later, 17 Out), with **19 advice-flagged features**. I did not find duplicate feature IDs or a mismatch in those totals.

The most consequential risks are in account distribution and tax treatment. In particular, designated Roth workplace accounts are listed as supported without a complete distribution-tax specification; workplace plan withdrawals are treated as available at age 59½ regardless of the plan's terms; and the Roth-conversion pro-rata calculation depends on IRA balances and basis that the supported account model does not clearly capture.

### Severity-ranked findings

| Rank | ID | Severity | Finding |
|---:|---|---|---|
| 1 | P1-01 | **High** | Designated Roth workplace accounts are supported, but their distribution tax rules are not specified |
| 2 | P1-02 | **High** | Current-employer workplace plans become automatically withdrawable at age 59½ |
| 3 | P1-03 | **High** | Roth-conversion pro-rata calculation depends on IRA assets and basis not fully represented by the account model |
| 4 | P2-01 | **Medium** | Marketplace premium-tax-credit cutoff uses an overbroad Medicare-eligibility test |
| 5 | P2-02 | **Medium** | Social Security first-year monthly earnings rule is keyed to the wrong event and requires monthly data not specified elsewhere |
| 6 | P2-03 | **Medium** | The APTC/actual PTC assumption conflicts with the repayment-risk treatment |
| 7 | P2-04 | **Medium** | Alternative Minimum Tax is absent from the federal tax support boundary and has no unsupported-case warning |
| 8 | P3-01 | **Low** | Date-only approvals and status dates do not declare a timezone convention |
| 9 | P3-02 | **Low** | Future indexed values use household inflation as a proxy for multiple distinct statutory indices |

Severity guide:
- **High (P1):** Can materially distort a supported calculation or cash-flow result. Resolve, or explicitly disable the affected calculation, before accepting the affected feature as launch-ready.
- **Medium (P2):** Affects a narrower but meaningful cohort, or leaves an important calculation boundary ambiguous. Resolve before public release, or add a clear unsupported-case treatment.
- **Low (P3):** A documentation or disclosed-modeling limitation that should be clarified to prevent mistaken expectations.

---

## Findings

### P1-01 — Designated Roth workplace accounts are supported without a complete distribution-tax specification

**Affected files**
- `docs/prd/07_features/household_timelines.md` — F-H4.1, F-H4.5
- `docs/prd/07_features/accumulation_access.md` — F-S8.5
- `docs/prd/08_support_matrix.md` — Household and accounts
- `docs/prd/09_calculation_outcomes.md` — stages 4–6

**Issue**

The account model lists designated Roth 401(k)/403(b) accounts as supported. The support matrix marks them **C (calculated)**. However, F-S8's distribution-ordering and five-year-clock requirements primarily specify Roth IRA rules. F-S8.5 only says designated Roth workplace accounts are kept separate from Roth IRAs; it does not define how distributions from those workplace accounts are taxed.

That distinction is material. Designated Roth workplace distributions do not use the Roth IRA contribution-first ordering rule. A nonqualified designated Roth distribution is generally allocated pro rata between contribution basis and earnings; the earnings portion may be taxable and may be subject to the early-distribution additional tax. A qualified distribution has its own five-taxable-year participation period and age/disability/death conditions.

**Risk**

A timeline that draws from a designated Roth 401(k), 403(b), or governmental 457(b) could show incorrect taxable income, additional tax, and downstream cash flow while the account is represented as fully supported.

**Recommendation**

Either:
1. Specify and test designated Roth workplace distributions as a separate account treatment, including contribution basis, earnings, plan-specific five-year period, qualified-distribution conditions, taxable pro-rata treatment, and additional-tax treatment; or
2. Reclassify those accounts or their distributions as unsupported until that behavior is implemented, with a visible F-P6 warning and no silently calculated result.

Add reference cases for both qualified and nonqualified distributions, including a partial distribution.

**External rule reference:** [IRS — Designated Roth account distributions](https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-designated-roth-account) and [IRS — FAQs on designated Roth accounts](https://www.irs.gov/retirement-plans/retirement-plans-faqs-on-designated-roth-accounts).

### P1-02 — Current-employer workplace plans become automatically withdrawable at age 59½

**Affected files**
- `docs/prd/07_features/withdrawals_risk.md` — F-W3.5
- `docs/prd/09_calculation_outcomes.md` — §9.2, rule 4b
- `docs/prd/08_support_matrix.md` — Category 4, early access

**Issue**

F-W3.5 says that a current-employer 401(k), 403(b), or 457(b) is unavailable before age 59½ unless the user marks that in-service withdrawals are allowed. It then says that **from age 59½ the plan is available**, with only a note to check the plan's rules. The orchestration rule and support matrix repeat this boundary.

Reaching age 59½ can be a legally permitted distributable event for some plan contributions, but the plan is not required to allow every distribution event. The plan document and summary plan description determine which events the plan actually permits. Age 59½ therefore does not guarantee that a participant can withdraw from a current employer's plan.

**Risk**

The engine may use assets that the user cannot access under their actual plan. This can overstate funded spending, understate shortfalls or depletion, and make the account-order comparison materially wrong.

**Recommendation**

Make plan distribution availability a plan-specific input at all ages, not just before 59½. At minimum, distinguish **yes / no / unknown** for in-service access and the relevant distribution type. If availability is unknown, do not silently treat the account as liquid; show an unsupported/unknown warning or require the user to confirm the plan permits the distribution. Keep the existing note to consult plan terms, but do not rely on that note to correct the calculation.

**External rule reference:** [IRS — When can a retirement plan distribute benefits?](https://www.irs.gov/retirement-plans/plan-participant-employee/when-can-a-retirement-plan-distribute-benefits). The IRS states that plans are not required to allow distributions for every possible distributable event and directs participants to the plan document/summary plan description.

### P1-03 — Roth-conversion pro-rata calculation depends on IRA assets and basis not fully represented by the account model

**Affected files**
- `docs/prd/07_features/tax.md` — F-X6.2
- `docs/prd/07_features/household_timelines.md` — F-H4.1–F-H4.5
- `docs/prd/05_journeys_household.md` — §6.3
- `docs/prd/08_support_matrix.md` — Household and accounts

**Issue**

F-X6.2 calculates the nontaxable share of a Roth conversion using the owner's basis and the December 31 value of **all traditional, SEP, and SIMPLE IRAs**, plus distributions and conversions for the year.

The launch account list in F-H4.1 includes Traditional IRAs but does not include SEP or SIMPLE IRAs. F-H4.2 lists the account fields but does not explicitly define a Traditional IRA after-tax basis field or explain how balances held outside the modeled account list enter the pro-rata calculation. F-H4.5 explicitly describes basis storage for Roth accounts, while the pro-rata calculation requires Traditional IRA basis.

The broader classification table in §6.3 calls IRA basis a fact, but that does not resolve how the required balances and basis are captured, maintained, and aggregated for F-X6.

**Risk**

A user with a SEP IRA, SIMPLE IRA, or Traditional IRA basis not represented in the modeled accounts could receive an understated taxable-conversion result. The problem is particularly important because F-X6 is a Launch feature and the pro-rata rule is central to its stated correctness.

**Recommendation**

Make the conversion data contract explicit:
- Capture the owner's Traditional, SEP, and SIMPLE IRA year-end balances, including balances not otherwise tracked as supported accounts.
- Capture and maintain the owner's aggregate Traditional IRA after-tax basis and the transactions that change it.
- Define how rollovers, distributions, and conversions are included in the annual calculation.
- If the user cannot provide complete information, suppress the conversion tax result or show a blocking unsupported-case warning instead of calculating from incomplete account data.

Add reference cases with an external SEP/SIMPLE IRA balance and with nonzero Traditional IRA basis.

**External rule reference:** [IRS — Instructions for Form 8606](https://www.irs.gov/instructions/i8606). The instructions state that “traditional IRA” includes traditional SEP and SIMPLE IRAs and use the year-end value of all traditional IRAs in the calculation.

### P2-01 — Marketplace premium-tax-credit cutoff uses an overbroad Medicare-eligibility test

**Affected files**
- `docs/prd/07_features/healthcare.md` — F-M3.4, F-M6.1, F-M8.2
- `docs/prd/08_support_matrix.md` — Category 5, healthcare
- `docs/prd/09_calculation_outcomes.md` — stage 3

**Issue**

F-M3.4 says Marketplace credit months end at the first full month of **Medicare eligibility**, even if the person is not enrolled. F-M8.2 repeats the broad rule as “the credit ends at Medicare.” F-M6.1 derives Medicare eligibility from birth date.

The premium-tax-credit rule is more specific than generic Medicare eligibility. In particular, eligibility for **premium-free Medicare Part A** can end PTC eligibility even if the person does not enroll. A person who is not eligible for premium-free Part A and has not enrolled in premium Part A (or Medicare Advantage) may still be able to use Marketplace coverage and qualify for a credit. Medicare eligibility can also arise before age 65 through disability or ESRD, which a birth-date-only derivation does not capture.

**Risk**

Some people could have their Marketplace credit incorrectly cut off at age 65, while people whose Medicare eligibility arises before age 65 may not be handled by the date-of-birth-only path. The resulting health-cost and cash-flow projections may be materially wrong.

**Recommendation**

Express the PTC eligibility condition in terms of the applicable Medicare status, not a generic “Medicare eligible” flag. Distinguish at least:
- eligible for premium-free Part A;
- enrolled in premium Part A;
- enrolled in Medicare Advantage/Part C; and
- not eligible for premium-free Part A and not enrolled in Part A/Part C.

Add a way to enter or flag Medicare eligibility before age 65, or explicitly mark those paths unsupported. Add acceptance cases for a person age 65+ who is not eligible for premium-free Part A and has not enrolled, and for a person whose Medicare eligibility begins before age 65.

**External rule references:** [CMS — Medicare Part A and Part B eligibility](https://www.cms.gov/medicare/enrollment-renewal/original-part-a-b), [CMS — Medicare Overview Job Aid](https://www.cms.gov/marketplace/technical-assistance-resources/medicare-overview-job-aid.pdf), and [HealthCare.gov — Medicare and Marketplace coverage](https://www.healthcare.gov/medicare/).

### P2-02 — Social Security's special monthly earnings rule is keyed to the wrong event and requires monthly data not specified elsewhere

**Affected files**
- `docs/prd/07_features/income_work_timing.md` — F-I2.1, F-I5.5–F-I5.8
- `docs/prd/05_journeys_household.md` — §6.3
- `docs/prd/09_calculation_outcomes.md` — stage 2

**Issue**

F-I5.7 describes the special monthly earnings rule as applying in the **first year with benefits**. SSA describes it as a special rule for a year of retirement, usually the first year of retirement; the relevant question is whether the person is considered retired in a particular whole month. A person may begin receiving benefits while continuing to work and retire in a later year. “First year with benefits” is therefore not a reliable proxy for the year in which the special rule applies.

There is also an input-granularity gap. F-I2.1 specifies earned income by year, but F-I5.7 requires a month-level test. For self-employment, the test also depends on whether substantial services were performed in each month. Annual income alone cannot establish which individual months qualify.

**Risk**

The engine may apply the monthly rule in the wrong year, or be unable to determine the qualifying months from the specified input data. This can misstate Social Security cash flows for people who claim while working and retire later, or who have self-employment income.

**Recommendation**

Use SSA's “grace year” / first qualifying year-of-retirement concept rather than “first year with benefits.” Specify the event and state transitions that identify a qualifying month. Add a month-level earnings or retired-status schedule, including the self-employment substantial-services input, or make the affected months explicitly user-entered. Add a regression case where benefits begin before the person retires and the qualifying retirement year is later.

**External rule references:** [SSA — Special Earnings Limit Rule](https://www.ssa.gov/benefits/retirement/planner/rule.html), [SSA — Special rule in the first year of retirement](https://www.ssa.gov/faqs/en/questions/KA-01927.html), and [SSA Handbook — Grace year and non-service month](https://www.ssa.gov/OP_Home/handbook/handbook.18/handbook-1807.html).

### P2-03 — The APTC/actual PTC assumption conflicts with the repayment-risk treatment

**Affected files**
- `docs/prd/09_calculation_outcomes.md` — §9.2, rule 4c
- `docs/prd/07_features/healthcare.md` — F-M3.5
- `docs/prd/08_support_matrix.md` — Category 5, premium tax credit

**Issue**

The PRD says the **advance premium tax credit equals the final credit**, but also warns about repayment risk because advance payments may exceed the final allowed credit. Those statements describe different situations. The actual Premium Tax Credit is determined from the tax return, while APTC is paid during the year based on Marketplace estimates and must be reconciled against the final credit. If the model sets APTC equal to final PTC, its modeled cash flow contains no APTC overpayment to repay.

The PRD does not specify a separate user assumption for monthly APTC, a reconciliation step, or how an excess advance payment changes the following tax/cash-flow result.

**Risk**

Users may read the warning as if repayment exposure is included in the projection, when the stated equality assumption removes that difference from the calculation.

**Recommendation**

Choose and state one model:
- **Simplified projection:** apply the projected final PTC to premium cash flow, explicitly say that monthly APTC and Form 8962 reconciliation are not modeled, and make the repayment-risk warning a real-world caveat rather than a calculated exposure; or
- **Reconciliation model:** capture an APTC amount or path separately, compare it with the projected final PTC, and model the resulting refund or repayment.

Do not describe APTC as equal to final PTC while implying that excess APTC repayment is part of the modeled cash flow.

**External rule reference:** [IRS — Reconciling advance payments of the Premium Tax Credit](https://www.irs.gov/individuals/reconciling-your-advance-payments-of-the-premium-tax-credit). The IRS explains that APTC is based on Marketplace estimates and is reconciled against the actual allowed PTC on Form 8962.

### P2-04 — Alternative Minimum Tax is absent from the federal tax support boundary and has no unsupported-case warning

**Affected files**
- `docs/prd/08_support_matrix.md` — Category 2, federal tax
- `docs/prd/07_features/tax.md` — F-X1–F-X9, F-X17
- `docs/prd/07_features/rules_transparency.md` — F-P6

**Issue**

The federal tax support matrix lists regular income-tax brackets, capital-gains stacking, deductions, taxable Social Security, MAGI, Roth conversions, NIIT, and payroll taxes. It does not mention the Alternative Minimum Tax (AMT). There is no Later/Out row or named unsupported case for AMT, so F-P6's warning mechanism does not clearly cover a household for which AMT changes the tax result.

The IRS describes AMT as a separate tax calculation that can increase a taxpayer's liability beyond regular tax. A retirement projection involving large conversions or other AMT-sensitive items could therefore understate federal tax if only the regular-tax calculation is shown.

**Risk**

A user may interpret the federal tax result as complete for their modeled income even though a separate tax regime could increase the liability.

**Recommendation**

AMT does not necessarily need to be a Launch calculation. Add an explicit support-matrix row and an F-P6 warning for AMT-sensitive or unmodeled circumstances, or add a Later feature with a clear launch limitation. Make sure the tax view does not imply that regular income tax plus NIIT is the complete federal tax liability for all users.

**External rule reference:** [IRS — Instructions for Form 6251, Alternative Minimum Tax](https://www.irs.gov/instructions/i6251).

### P3-01 — Date-only approvals and status dates do not declare a timezone convention

**Affected files**
- `docs/prd/README.md` — document control and approval record
- `docs/prd/14_release_open_items.md` — release gate status table
- Multiple feature files — approval and source-opened dates

**Issue**

The PRD records approvals and source checks with date-only values, but does not say whether those dates use UTC or the project owner's local timezone. This is not evidence that PR #28 failed its gate: GitHub records PR #28 as merged at `2026-12-02T03:04:48Z`, which is December 1, 2026 at 7:04 p.m. Pacific. The README records the approval as December 2, while §14 labels the gate-status snapshot December 1. Those dates can describe the same event under different timezone conventions, but the convention is not stated.

**Risk**

Future handoffs may mistake a UTC date for a local date, especially when an approval happens in the evening in the project owner's timezone.

**Recommendation**

State the date convention in the PRD document-control section (for example, “all dates are America/Los_Angeles” or “all dates are UTC”) and normalize approval, source-verification, and gate-status dates to that convention.

**Reference:** [PR #28](https://github.com/starlabs007/pathcaster/pull/28).

### P3-02 — Future indexed values use household inflation as a proxy for multiple distinct statutory indices

**Affected files**
- `docs/prd/11_rule_data.md` — §11.1, §11.4
- `docs/prd/07_features/rules_transparency.md` — F-P12
- `docs/prd/14_release_open_items.md` — O-8

**Issue**

The rule-data schema records an index pattern (price-indexed, wage-indexed, or another index). However, §11.4 applies the timeline's inflation rate to all indexed values when a future-year published value is unavailable. The examples themselves use different statutory indices: federal tax thresholds use a chained-price measure, while the Social Security contribution and benefit base is wage-indexed using the National Average Wage Index (AWI).

O-8 explicitly approves this as a first-release approximation and F-P12 defers separate projected indices. This is therefore a **known simplification**, not an undisclosed contradiction. The remaining gap is that the PRD's general “indexed values” rule can be read as a single coherent projection of the law, even though a household inflation assumption is only a proxy for those other indices.

**Risk**

Future-year tax thresholds and Social Security wage bases may diverge from the statutory index paths. This can affect payroll-tax projections and other indexed limits over long horizons.

**Recommendation**

Keep the O-8 simplification if it is still the owner's chosen scope, but make the disclosure explicit for each affected index family (price, wage, Medicare/program cost). Show the proxy rate and the fact that it is not a forecast of the statutory index. Keep F-P12 as the path to separate source-based index projections.

**External rule reference:** [SSA — Contribution and Benefit Base Determination](https://www.ssa.gov/oact/COLA/cbbdet.html), which describes the wage-indexed formula for the Social Security contribution and benefit base.

---

## Positive checks and review boundaries

- The PRD index resolves to the full file set: 18 Markdown files across the PRD root and `07_features/`.
- Feature inventory totals reconcile to 118 unique feature IDs: 78 Launch, 23 Later, 17 Out.
- The 19 advice-flagged feature count is consistent with the feature index and advice-boundary section.
- The PRD consistently keeps tax/rule parameter values out of the feature requirements and points to category parameter tables.
- The branch-semantics rules are described consistently across §6, F-T6–F-T8, and the engine/orchestration documents.
- The intentional O-8 future-index approximation, the PTC same-year cash-flow choice, and the deferral of source-governance/privacy decisions are documented as explicit scope choices or gates; they are not treated here as accidental inconsistencies.

## Review scope and limitations

This was a requirements/documentation review of the PRD files indexed from `docs/prd/README.md`, supplemented by spot checks against relevant IRS, SSA, and CMS primary sources. It was not a code review, TDD review, full legal opinion, or exhaustive audit of every parameter value in the research/category files. A finding means the PRD is incomplete, internally ambiguous, or at risk of producing an incorrect result if implemented as written; it does not establish that the current application code has that defect.
