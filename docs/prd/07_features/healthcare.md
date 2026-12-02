# §7 Features: healthcare (F-M)

> Part of the [PathCaster PRD](../README.md). Scales and entry rules: [07_features/README.md](README.md). Health costs run in stage 3 of the [§9 stage map](../09_calculation_outcomes.md#91-stage-map).

## Summary

| ID | Feature | Tier | R | I | C | Required by | Advice |
|---|---|---|---|---|---|---|---|
| F-M1 | Coverage timeline for each person, by month: employer, spouse's employer, COBRA, Marketplace, Medicare | Launch | 1.0 | 2 | 80% | D8, D2 (C), Approval 1 | No |
| F-M2 | Premiums and cost sharing for each coverage period, entered by the user (Medicare Part D, Medigap and Medicare Advantage included) | Launch | 1.0 | 2 | 80% | D8 | No |
| F-M3 | Premium tax credit estimate by the Form 8962 method, only when all inputs are present. The missing inputs are shown | Launch | 0.5 | 2 | 80% | D8, A1, A2, A4, A9 | No |
| F-M4 | Benchmark premium (SLCSP) entered by the user | Launch | 0.5 | 2 | 80% | A3, D8 | No |
| F-M5 | Benchmark premium from CMS data | Later | 0.5 | 0.5 | 50% | n/a | No |
| F-M6 | Medicare start months from the birth date; premium-free Part A status | Launch | 1.0 | 2 | 80% | D8, A8 | No |
| F-M7 | Part B premium and IRMAA, from the MAGI two years earlier. In the first two years, the user enters the past MAGI | Launch | 1.0 | 2 | 80% | D8, Approval 4a | No |
| F-M8 | Deadline warnings: Medicare enrollment, Part B special enrollment, Part D creditable-coverage gap, COBRA, Marketplace, and "the credit ends at Medicare" | Launch | 0.75 | 1 | 80% | D8, A9 | No |
| F-M9 | HSA: the user sets the yearly qualified draw (tax-free); a non-qualified draw is separate; the premium rules are education | Launch | 0.1 | 1 | 80% | Approval 3c | No |
| F-M10 | Plan selection or recommendation, networks and formularies, enrollment | Out | 0.75 | 0.5 | 50% | n/a | **Yes** |
| F-M11 | Medicaid, Medicare Savings Program and state-assistance eligibility | Out | 0.1 | 1 | 50% | n/a | **Yes** |
| F-M12 | Affordability of an employer coverage offer calculated from employee premiums and household income (C5-P16) | Later | 0.25 | 1 | 50% | n/a | No |
| F-M13 | Health-cost growth assumption: blank input with a panel of dated official projections (reference-panel input); applies to entered premiums and cost sharing, and to Part B and IRMAA amounts in future years | Launch | 1.0 | 1 | 80% | Review finding 5 | **Yes** |

Batch approved December 1, 2026 (F-M9 Reach changed to 0.1). F-M3.7 and F-M12 added by review finding 3 (option A, December 1, 2026). F-M13 added by review finding 5 (option B without a pre-fill, December 1, 2026).

**Common rule:** the app does not recommend plans, read networks or formularies, submit enrollment, or decide state program eligibility (D8, D15). The coverage year, the tax year and the Medicare income lookback are separate time concepts (D8).

## Launch features

<a id="f-m1"></a>
### F-M1 Coverage timeline by person and month

**Basis:** all users change coverage at some point in the horizon. Without it, health costs are wrong.
**Links:** D8; D2 (C); Approval 1; D5; A8; synthesis §4 ("Employer coverage / COBRA" seam); matrix [Category 5](../08_support_matrix.md#category-5-healthcare).

**Requirements**
- F-M1.1 Each person has a coverage source for each month: own employer, spouse's employer, COBRA, Marketplace, Medicare or none.
- F-M1.2 Coverage periods start and end on dates (D5). Months in a transition year come from the dates (F-I3).
- F-M1.3 COBRA is not treated as active-employment coverage for Medicare deadlines (synthesis §4).

**Acceptance criteria**
- F-M1.AC1 For case HY4 (A on Medicare, B on the Marketplace), each person shows the right source for each month.

<a id="f-m2"></a>
### F-M2 Premiums and cost sharing, user-entered

**Basis:** health costs are a large part of spending before Medicare.
**Links:** D8; Q13.

**Requirements**
- F-M2.1 For each coverage period, the user enters the premium and expected cost sharing.
- F-M2.2 Medicare Part D, Medigap and Medicare Advantage premiums are user-entered. Part B and IRMAA are calculated (F-M7).
- F-M2.3 Amounts are labeled "user-entered" with their date (F-P4).

**Acceptance criteria**
- F-M2.AC1 A COBRA premium of $1,500 a month for 6 months adds $9,000 to that year's health costs.

<a id="f-m3"></a>
### F-M3 Premium tax credit estimate

**Basis:** users who leave work before 65 without employer coverage. The credit income ceiling (C5-P18) is a cliff. C5-P18 and C5-P19 are Pending: high change risk ([§11.2](../11_rule_data.md#112-rules-with-high-change-risk)).
**Links:** D8; A1, A2, A4, A9; C5-P16, C5-P17, C5-P18, C5-P19, C5-P21; cases R05, R08, HY2, HY2-S, HY4, HY7; [IRS PTC Q&A](https://www.irs.gov/affordable-care-act/individuals-and-families/questions-and-answers-on-the-premium-tax-credit), Q1 and Q11–Q12 (opened December 1, 2026); Q5, Q15 and Q18 (opened December 2, 2026).

**Requirements**
- F-M3.1 The estimate runs only when all inputs are present: tax-family size, coverage months, location, plan premium, benchmark premium (F-M4), the employer-offer answer (F-M3.7) and credit MAGI (F-X5). Otherwise the app shows which inputs are missing and gives no credit (D8).
- F-M3.2 The calculation follows the Form 8962 method, including its rounding (A2): % of the poverty line from the guidelines in effect at the start of the open enrollment before the coverage year (A1, C5-P21), the applicable percentage (C5-P17), and the required contribution rounded to whole dollars.
- F-M3.3 Family size and household income use the tax family. The benchmark covers only the coverage family (A9).
- F-M3.4 A person's credit months end by their Medicare status (A9; corrected by review 2 P2-01, option A, approved December 1, 2026) ([26 CFR 1.36B-2(c)(2)(i)–(ii)](https://www.law.cornell.edu/cfr/text/26/1.36B-2) and its Example 3; [HealthCare.gov, Medicare and the Marketplace](https://www.healthcare.gov/medicare/); both opened December 1, 2026):
  - (a) Enrolled in Part A or Part C (coverage timeline, F-M1): no credit from the first month of that coverage.
  - (b) Eligible for premium-free Part A (F-M6.3 "yes") and not enrolled: credit months continue through the third full calendar month after the month of the eligibility event (turning 65, C5-P22). From the first day of the fourth calendar month, the person is treated as eligible for Medicare, and there is no credit. A warning shows if they keep the Marketplace plan.
  - (c) Not eligible for premium-free Part A (F-M6.3 "no") and not enrolled in Part A or Part C: Medicare does not end the credit months.
- F-M3.5 Simple model (approval 4c; wording per review 2 P2-03). The engine uses the projected final credit as the credit in the year's premium cash flow. It does not model monthly advance payments (APTC) or the Form 8962 reconciliation, so the projection never contains a repayment or a refund. A warning states this as a real-world risk, not a calculated amount: if the advance payments are higher than the final credit, the excess must be repaid with the tax return, with no repayment cap (C5-P19).
- F-M3.6 Above the income ceiling (C5-P18), the credit is $0.
- F-M3.7 Employer coverage offer (review finding 3, option A, approved December 1, 2026). A person cannot get the credit for a month in which they can get employer coverage that is affordable and gives minimum value, from their own job or a family member's job (IRS PTC Q&A: Q5 and Q18 state the rule; Q11 and Q12 define "affordable" for an own-job and a family-member offer; Q15 defines "minimum value"). For each Marketplace person, the app asks for the months in which a person in the tax family has wages (F-I3): "Is there an offer of affordable, minimum-value employer coverage for this person?" The answer is yes, no or unknown. **Yes:** no credit for that person in those months, and the person is not in the coverage family for the benchmark (F-M3.3). **No:** the estimate runs. **Unknown or blank:** no credit estimate for the year, and the app names the missing input. Education text explains the test (C5-P16) with the source; the app does not decide whether an offer is affordable (F-M12, Later).

**Acceptance criteria**
- F-M3.AC1 Cases R05, R08, HY2, HY2-S, HY4 and HY7 give their expected credit.
- F-M3.AC2 With no benchmark premium, the year shows "credit not estimated: benchmark premium not entered".
- F-M3.AC3 Case HY3 (conversion above the ceiling) gives a credit of $0.
- F-M3.AC4 A couple where A works all year and B has Marketplace coverage all year: with "yes" for B, the year shows a credit of $0 and the label "employer offer: yes"; with "unknown", it shows "credit not estimated: employer offer not answered"; with "no", the estimate runs.

<a id="f-m4"></a>
### F-M4 Benchmark premium, user-entered

**Basis:** F-M3 needs it. D8: "never invent local benchmark / plan values".
**Links:** A3; D8; Q11.

**Requirements**
- F-M4.1 The user enters the benchmark (second-lowest-cost silver) premium for the coverage family and year.
- F-M4.2 The app never supplies or estimates a benchmark value (D8).
- F-M4.3 Education text explains where to find the value (HealthCare.gov or the state exchange), without a plan recommendation.

**Acceptance criteria**
- F-M4.AC1 The app has no default benchmark value; an empty field blocks only F-M3, not the projection.

<a id="f-m6"></a>
### F-M6 Medicare start months

**Basis:** sets when the credit ends and Part B begins.
**Links:** D8; A8; C5-P01, C5-P02, C5-P22; case R09.

**Requirements**
- F-M6.1 The engine derives each person's Medicare eligibility month and default Part A / B start month from the birth date (C5-P22).
- F-M6.2 The user can set a later Part B start (for example, still covered by current employment), and the deadline warnings apply (F-M8).
- F-M6.3 Each person has the input "eligible for premium-free Part A: yes / no". The default is "yes", labeled "assumed". "No" is for a person who would have to pay a premium for Part A (for example, not enough years of work with Medicare tax). F-M3.4 uses it (review 2 P2-01).
- F-M6.4 Medicare before 65 (through disability or ESRD) is not calculated. If the user enters Medicare coverage before 65 on the coverage timeline (F-M1), the credit ends by F-M3.4 (a), and an F-P6 warning says that the eligibility dates and enrollment rules for that path are not calculated.

**Acceptance criteria**
- F-M6.AC1 Case R09 gives its expected Medicare start month.
- F-M6.AC2 A person who turns 65 in June 2027 (Medicare eligibility from June 1, 2027), keeps the Marketplace plan and does not enroll: with premium-free Part A "yes", the credit continues for July, August and September and ends on October 1, 2027, with the warning; with "no", the credit continues for all of 2027.

<a id="f-m7"></a>
### F-M7 Part B premium and IRMAA

**Basis:** all users reach Medicare in the horizon.
**Links:** D8; Approval 4a; C2-P20, C5-P07, C5-P09, C5-P10; cases R06, HY4.

**Requirements**
- F-M7.1 Part B premium = the standard premium (C5-P07) plus the IRMAA amount for the IRMAA MAGI from two years earlier (C2-P20, C5-P10).
- F-M7.2 The engine also applies the Part D IRMAA amount (C5-P10) to people with Part D coverage.
- F-M7.3 For the first two projection years, the user enters the past MAGI. If it is not entered, the app shows "IRMAA not estimated" (F-P5).
- F-M7.4 A life-changing-event appeal (for example, work stopped) is not modeled. A note explains that it can lower IRMAA (case HY4 notes).

**Acceptance criteria**
- F-M7.AC1 Cases R06 and HY4 give their expected premiums.

<a id="f-m8"></a>
### F-M8 Deadline warnings

**Basis:** missed windows cause penalties or gaps.
**Links:** D8; A9; C5-P02, C5-P03, C5-P05, C5-P11, C5-P14.

**Requirements**
- F-M8.1 The timeline warns before these windows: Medicare initial enrollment (C5-P02), Part B special enrollment after current employment ends (C5-P03), COBRA election (C5-P11), Marketplace special enrollment after loss of job coverage (C5-P14), and a gap in Part D or other creditable drug coverage after Medicare eligibility (C5-P05), which can cause a late-enrollment penalty.
- F-M8.2 The timeline warns before the month in which Medicare ends a person's credit by F-M3.4 (a) or (b): "the credit ends at Medicare" (A9).
- F-M8.3 Warnings explain the rule with a source link. They do not tell the user which plan to pick.

**Acceptance criteria**
- F-M8.AC1 A person who leaves work at 66 with employer coverage gets the Part B special-enrollment warning in the exit year.
- F-M8.AC2 A person on Medicare with no Part D and no other drug coverage entered (F-M2) gets the creditable-coverage warning.

<a id="f-m9"></a>
### F-M9 HSA draws

**Basis:** only HSA holders. Additional tax before 65 on non-qualified use (C5-P20).
**Links:** Approval 3c; D6; C5-P20; [IRS Pub 969 (2025)](https://www.irs.gov/publications/p969), "Insurance premiums" (premium list read word for word December 1, 2026, O-6).

**Requirements**
- F-M9.1 For each year, the user enters "HSA pays $X of qualified medical costs". The engine treats it as tax-free, lowers the HSA balance and lowers the health costs paid from other money by $X.
- F-M9.2 A non-qualified HSA draw is a separate input. It is taxable income, plus the additional tax before 65 (C5-P20).
- F-M9.3 The engine does not decide which costs qualify (D10, D15). Education text gives the IRS list of premiums that can be qualified, with the source: long-term care insurance (limits by age, adjusted each year); continuation coverage such as COBRA; coverage while the person receives unemployment compensation; and Medicare and other coverage at 65 or older, but not a Medicare supplemental policy such as Medigap. It also says that, for an account holder under 65, Medicare premiums for a spouse or dependent aged 65 or older are generally not qualified. The text states only rules read from the source.
- F-M9.4 HSA contributions stop when Medicare coverage starts (synthesis §4.1).
- F-M9.5 Warnings (O-6, option B, approved December 1, 2026). (1) The qualified draw for a year is more than the health costs entered for that year (F-M2): "the qualified draw is more than this year's health costs". (2) A year with a qualified draw also has Marketplace coverage months (F-M1) or a Medigap premium (F-M2): "Marketplace and Medigap premiums are generally not qualified HSA expenses", with the source. Each warning says "generally" and never tells the user to pay a cost from the HSA.

**Acceptance criteria**
- F-M9.AC1 A $5,000 qualified draw lowers the HSA balance by $5,000, lowers other spending need by $5,000 and does not change AGI.
- F-M9.AC2 A $2,000 non-qualified draw at 60 adds $2,000 to AGI and the additional tax.
- F-M9.AC3 A person aged 62 on Marketplace coverage all year with a $3,000 qualified draw sees warning (2). With $2,500 of health costs entered for that year, the same person also sees warning (1).

<a id="f-m13"></a>
### F-M13 Health-cost growth assumption

**Basis:** health costs often grow faster than general inflation. CMS sets the Part B premium each year from program costs (C5-P07), and the Medicare Trustees project Medicare costs to grow faster than prices (C5-P23). Without this input, health costs over 20–30 years can be much too low (review finding 5, approved December 1, 2026: official sources listed, no pre-fill).
**Links:** C5-P07, C5-P09, C5-P10, C5-P23, C5-P24; [§11.3 reference-panel input](../11_rule_data.md#pattern-reference-panel-input); [§11.4](../11_rule_data.md#114-values-for-future-years); F-M2, F-M7; [§12](../12_advice_boundary.md).

**Requirements**
- F-M13.1 Each timeline has a "health-cost growth" assumption: a yearly rate. It follows the reference-panel input pattern (§11.3): it starts blank, and a panel next to it shows the dated official projections C5-P23 and C5-P24, each with what it measures (total or per person; Medicare or all health spending), the period, the value and the date. Nothing is pre-selected and there is no "use this" button.
- F-M13.2 The rate applies to the premiums and cost sharing that the user enters (F-M2), from the year after the year they are entered for, and to the Part B standard premium and IRMAA amounts (C5-P07, C5-P10) in years with no published value (§11.4). IRMAA income thresholds (C5-P09) are not changed by it.
- F-M13.3 While the input is blank, health costs grow with the timeline inflation, and each result that uses a grown health cost shows "health-cost growth not entered: grows with inflation" (F-P5).
- F-M13.4 The panel says that the sources measure different things and disagree, and that the values are not forecasts by the app (D15).

**Acceptance criteria**
- F-M13.AC1 A new household shows a blank health-cost growth field and the panel with C5-P23 and C5-P24 and their dates. The field stays blank after the panel is opened.
- F-M13.AC2 A Marketplace premium of $1,000 a month entered for 2027, with growth 6%, gives $12,720 for 2028. With the field blank and inflation 2.4%, it gives $12,288 for 2028 and the label shows.
- F-M13.AC3 In the first year with no published Part B premium, the standard premium is the last published value × (1 + the health-cost growth rate), labeled "projected".

## Later and Out features

| Feature | At launch in its place | What the user sees | Reconsider when |
|---|---|---|---|
| [F-M5](#summary) Benchmark premium from CMS data | User-entered value (F-M4) | Field with "where to find it" help | A reliable, maintained data source is shown (Q11); the result is the same when the user enters the value |
| [F-M10](#summary) Plan selection, networks, formularies, enrollment | User-entered premiums (F-M2) | No plan list | Never at launch (D8, D15); later only after D19 legal review |
| [F-M11](#summary) Medicaid, MSP and state-assistance eligibility | None | Education text: "the app does not check eligibility for state programs" | Never at launch (D8, D15) |
| [F-M12](#summary) Affordability of an employer offer, calculated | User answers yes / no / unknown (F-M3.7) | Question and education text on the test (C5-P16) | Users often answer "unknown", or tests show wrong answers; needs the employee premium inputs and the household-income loop (D11) |
