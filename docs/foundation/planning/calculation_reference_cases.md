# Calculation reference cases

Status: **Parts 1 and 2 complete.** Part 1: single-rule cases R01–R15 (R01-d, R07-d, R08–R11 added November 30, 2026; R12 added December 1, 2026; R13 and R14 added December 1, 2026; R15 added December 1, 2026 by review 2). Part 2: household-year cases HY1–HY7, built from the Part 1 rules and the H1 test household.
Last updated: December 1, 2026.

## Purpose

D17 needs hand-checked reference cases before the PRD. Each Part 1 case tests **one rule** with fixed inputs and an expected result. Each Part 2 case combines the rules in one household year. Engineering can use the cases as unit-test fixtures. Reviewers can check each case by hand from the cited parameters.

Rules for this document:

- Tax year **2026** for all Part 1 cases. Part 2 uses the 2026 values for later years (see Part 2 rules). The 2027 values are for the later regression gate (D17), not for these cases.
- Each case names the parameter IDs it uses. Values live in the category parameter tables; this document repeats only the numbers that are inputs or results.
- A case shows what the rule calculates. No case says that one choice is better than another (D15).
- Amounts are US dollars. Results are not rounded unless the case states a rounding rule.
- Federal rules only. No state income tax (D7 default for these cases).
- No survivor cases (D13 is deferred).

## Case format

| Field | Content |
|---|---|
| ID | `R<rule>-<variant>`, permanent |
| Rule | The one rule under test |
| Inputs | Fixed values. Anything not stated is zero or not applicable |
| Steps | The hand calculation, in order |
| Expected | The result the engine must give |
| Parameters | IDs from the category tables |
| Notes | Assumptions, unverified items, edge cases |

## Assumptions and unverified items

These items are in the cases but are not verified from an opened primary source. Each one is a gate item before the PRD treats the case as final. An item marked **Verified** is closed; its sources are in the Sources section.

| # | Item | What the cases assume | Used in |
|---|---|---|---|
| A1 | Poverty guideline year for the 2026 premium tax credit | **Verified November 30, 2026.** The credit uses the guidelines in effect on the first day of the open enrollment period before the coverage year (26 CFR 1.36B-1(h)). Open enrollment for 2026 coverage started November 1, 2025, so the 2025 guidelines (C5-P21) apply | R05 |
| A2 | Rounding of the applicable percentage and the required contribution | **Verified November 30, 2026 (method approved: Form 8962).** % FPL drops the digits after the decimal point; the applicable figure has 4 decimals for that whole %; the required contribution is rounded to the nearest whole dollar (Form 8962 instructions, Worksheet 2 and lines 5, 7, 8a). The 2026 Table 2 is not yet published: until it is, the figure is the straight-line value at the whole % rounded to 4 decimals, which is how the 2025 table reads. Check against the published 2026 table | R05, HY2, HY2-S, HY4, HY7 |
| A3 | Benchmark (second-lowest-cost silver) premium | **Closed November 30, 2026: input by design (D8).** The benchmark is a user-entered input at launch; with no value, the app gives no credit estimate and shows the missing input. The cases use fixed test inputs ($24,000 for 2 people, $12,000 for 1). Real values depend on the rating area, ages and year. An app data source for benchmark premiums is a Later candidate in the PRD | R05, HY2, HY4, HY7 |
| A4 | MAGI definition for IRMAA and for the premium tax credit | **Closed November 30, 2026 (engine builds both).** Credit MAGI = AGI + tax-exempt interest + non-taxable Social Security + excluded foreign earned income (HealthCare.gov; IRS MAGI page). IRMAA MAGI = AGI + tax-exempt interest + the other tax-exempt items in 20 CFR 418.1010(b)(6), not non-taxable Social Security. Launch supports AGI, tax-exempt interest and non-taxable Social Security; foreign, U.S. territory and savings-bond tuition items, and dependents who must file, are unsupported and shown as a warning. R08 tests the difference. R05 and R06 still take MAGI as an input to test one rule each | R05, R06, R08 |
| A5 | First RMD deadline (required beginning date) | **Verified November 30, 2026.** The first RMD is for the year the owner reaches the applicable age and may be paid by April 1 of the next year; that next year then has two RMDs, each taxed in the year paid (IRS RMD topics page). **Engine (approved):** pay the first RMD in its own year by default; the user can choose to delay it to April 1. R07-d tests the delay | R07 |
| A6 | Uniform Lifetime Table applicability | **Verified November 30, 2026.** The current table applies to distribution years from 2022 (T.D. 9930). No automatic updates; a review is expected by about 2030 or after a new mortality study. For years after 2026 the cases use the current table as a test value (rule 1A); the engine stores the table version with each result | R07, HY6 |
| A7 | Enhanced senior deduction phaseout rate | **Verified November 30, 2026 (draft 2026 Schedule 1-A).** 6% of MAGI above the C2-P05 start, per eligible person (C2-P28). This MAGI is a third measure: AGI + excluded foreign and possession income, without tax-exempt interest. R01-b stays below the start; R01-d tests the phaseout. Recheck against the final 2026 form | R01 |

## R01: Ordinary income tax

### R01-a: MFJ, both under 65

- **Inputs:** Married filing jointly. Both spouses under 65. Ordinary income $120,000 (all wages or IRA distributions). Standard deduction.
- **Steps:** Taxable income = 120,000 − 32,200 = 87,800. Tax = 10% × 24,800 + 12% × (87,800 − 24,800) = 2,480 + 7,560.
- **Expected:** Taxable income $87,800. Tax $10,040.
- **Parameters:** C2-P01, C2-P25.

### R01-b: MFJ, both 65 or older

- **Inputs:** Married filing jointly. Both spouses 65 or older, not blind. Ordinary income $100,000. MAGI $100,000.
- **Steps:**
  1. Deductions = standard 32,200 + additional 2 × 1,650 + enhanced senior 2 × 6,000 = 47,500. MAGI is below the phaseout start, so the enhanced deduction is not reduced.
  2. Taxable income = 100,000 − 47,500 = 52,500.
  3. Tax = 2,480 + 12% × (52,500 − 24,800) = 2,480 + 3,324.
- **Expected:** Deductions $47,500. Taxable income $52,500. Tax $5,804.
- **Parameters:** C2-P01, C2-P04, C2-P05, C2-P25, C2-P26.
- **Notes:** The enhanced senior deduction ends after 2028 (C2-P04). See A7.

### R01-c: Single, under 65

- **Inputs:** Single. Under 65. Ordinary income $60,000.
- **Steps:** Taxable income = 60,000 − 16,100 = 43,900. Tax = 10% × 12,400 + 12% × (43,900 − 12,400) = 1,240 + 3,780.
- **Expected:** Taxable income $43,900. Tax $5,020.
- **Parameters:** C2-P02, C2-P25.

### R01-d: MFJ, both 65 or older, senior deduction phaseout (A7)

- **Inputs:** Married filing jointly. Both spouses 65 or older, not blind, both with valid SSNs. Ordinary income $200,000. No excluded foreign or possession income, so senior-deduction MAGI = AGI = $200,000.
- **Steps:**
  1. Excess over the joint start (C2-P05) = 200,000 − 150,000 = 50,000. Reduction per person = 6% × 50,000 = 3,000 (C2-P28). Senior amount per person = 6,000 − 3,000 = 3,000.
  2. Deductions = standard 32,200 + additional 2 × 1,650 + senior 2 × 3,000 = 41,500.
  3. Taxable income = 200,000 − 41,500 = 158,500.
  4. Tax = 2,480 + 12% × (100,800 − 24,800) + 22% × (158,500 − 100,800) = 2,480 + 9,120 + 12,694.
- **Expected:** Deductions $41,500. Taxable income $158,500. Tax **$24,294**.
- **Parameters:** C2-P01, C2-P04, C2-P05, C2-P25, C2-P26, C2-P28.
- **Notes:** The senior amount reaches $0 at MAGI $250,000 (MFJ, both eligible) or $175,000 (single). The deduction is not available after 2028 (C2-P04).

## R02: Long-term capital gains stacking

Long-term gains and qualified dividends stack on top of ordinary taxable income. The deduction reduces ordinary income first.

### R02-a: All gains in the 0% band

- **Inputs:** MFJ, both under 65. Ordinary income $60,000. Long-term capital gain $60,000. MAGI $120,000.
- **Steps:**
  1. Taxable income = 120,000 − 32,200 = 87,800. Ordinary taxable income = 60,000 − 32,200 = 27,800. Gain part = 60,000.
  2. The gain fills taxable income from 27,800 to 87,800. The 0% band ends at 98,900, so all the gain is at 0%.
  3. Tax on ordinary income = 2,480 + 12% × (27,800 − 24,800) = 2,840.
- **Expected:** Tax $2,840. Gain taxed at 0%: $60,000. NIIT $0 (MAGI below C2-P11).
- **Parameters:** C2-P01, C2-P10, C2-P11, C2-P12, C2-P25.

### R02-b: Gains cross into the 15% band

- **Inputs:** As R02-a, but long-term capital gain $100,000. MAGI $160,000.
- **Steps:**
  1. Taxable income = 160,000 − 32,200 = 127,800. Ordinary taxable income = 27,800. Gain part = 100,000.
  2. Gain at 0% = 98,900 − 27,800 = 71,100. Gain at 15% = 100,000 − 71,100 = 28,900. 15% × 28,900 = 4,335.
  3. Total = 2,840 + 4,335.
- **Expected:** Tax $7,175. NIIT $0 (MAGI $160,000 is below the $250,000 MFJ threshold).
- **Parameters:** C2-P01, C2-P10, C2-P11, C2-P12, C2-P25.
- **Notes:** The extra $40,000 of gain compared with R02-a adds $4,335 of tax. The engine must not apply 15% to the full extra amount.

## R03: Taxable Social Security benefits

Provisional income = other income (including tax-exempt interest) + half of the benefits. The cases use MFJ base $32,000 and adjusted base $44,000 (C2-P27). Formula from 26 U.S.C. §86(a):

- Tier 1 = lesser of ½ × benefits or ½ × (provisional income − base).
- If provisional income is above the adjusted base: taxable = lesser of [85% × (provisional income − adjusted base) + lesser of (tier 1, ½ × (adjusted base − base))] or 85% × benefits.

| ID | Benefits | Other income | Provisional income | Steps | Expected taxable benefits |
|---|---|---|---|---|---|
| R03-a | 40,000 | 30,000 | 50,000 | Tier 1 = min(20,000, 9,000) = 9,000. Above adjusted base by 6,000: 85% × 6,000 = 5,100; + min(9,000, 6,000) = 6,000; total 11,100; cap 85% × 40,000 = 34,000 | **$11,100** |
| R03-b | 40,000 | 20,000 | 40,000 | Between base and adjusted base: min(20,000, ½ × 8,000) | **$4,000** |
| R03-c | 40,000 | 10,000 | 30,000 | Below base | **$0** |

- **Parameters:** C2-P17, C2-P27.
- **Notes:** The base amounts are not indexed. The cases check the statutory formula; the Pub 915 worksheet gives the same result but its line text was not checked word for word.

## R04: IRA pro rata rule (Form 8606)

These are the worked examples deferred from the Category 2 section [IRA basis and the pro rata rule](../research/categories/category_02_tax_optimization.md#ira-basis-and-the-pro-rata-rule).

Formula (Form 8606 lines 6 to 10): nontaxable share = total basis ÷ (December 31 value of all the person's traditional, SEP and SIMPLE IRAs + distributions in the year + conversions in the year). The pool does not include Roth IRAs, employer plans, inherited IRAs or the spouse's IRAs.

All cases are for one person. The ratios are exact, so the Form 8606 rounding rule for line 10 does not change the results. "Remaining basis" carries to next year (line 14).

| ID | Situation | Basis | Dec 31 IRA value | Conversion | Ratio | Nontaxable | Taxable | Remaining basis |
|---|---|---|---|---|---|---|---|---|
| R04-a | Old basis, partial conversion | 20,000 | 180,000 | 20,000 | 20,000 ÷ 200,000 = 10% | 2,000 | **18,000** | 18,000 |
| R04-b | Backdoor Roth with a pre-tax IRA | 7,500 (new nondeductible contribution, no prior basis) | 92,500 | 7,500 | 7,500 ÷ 100,000 = 7.5% | 562.50 | **6,937.50** | 6,937.50 |
| R04-c | As R04-b, but the 92,500 pre-tax IRA was rolled into the person's 401(k) before Dec 31 | 7,500 | 0 | 7,500 | 7,500 ÷ 7,500 = 100% | 7,500 | **0** | 0 |
| R04-d | As R04-b, but 100,000 was rolled from a 401(k) into the IRA in November | 7,500 | 192,500 | 7,500 | 7,500 ÷ 200,000 = 3.75% | 281.25 | **7,218.75** | 7,218.75 |
| R04-e | Normal withdrawal, no conversion (review 2 P1-03) | 10,000 | 90,000 | 0 (withdrawal 10,000) | 10,000 ÷ 100,000 = 10% | 1,000 | **9,000** | 9,000 |

- **Parameters:** C1-P04 (the 7,500 contribution limit), C2-P23, C2-P24.
- **Notes:**
  - R04-b: the person also has a Roth IRA, a 401(k) and a spouse with a traditional IRA. None of these change the result. The engine must keep the pool per person.
  - R04-c: assumes the plan accepts the roll-in and the 7,500 had no earnings before the conversion. Only pre-tax amounts can roll into the plan.
  - R04-d: the December 31 value is used, not the value on the conversion date. A rollover in after the conversion still changes the ratio.
  - A case that shows these variants side by side shows the tax effect. It must not say which action the user should take (D15).

## R05: Premium tax credit (2026)

Household of 2. Poverty line $21,150 (C5-P21, see A1). Benchmark premium $24,000 a year (A3). MAGI is an input (A4).

Steps (Form 8962 method, A2): % FPL = MAGI ÷ 21,150 × 100, digits after the decimal point dropped. Applicable figure = initial % + (final % − initial %) × (position in the band), at that whole %, to 4 decimals. Required contribution = applicable figure × MAGI, rounded to the nearest whole dollar. Credit = benchmark premium − required contribution, not less than zero.

| ID | MAGI | % FPL | Applicable % | Required contribution | Expected credit |
|---|---|---|---|---|---|
| R05-a | 58,162.50 | 275% | 8.44 + (9.96 − 8.44) × 0.5 = 9.20% (0.0920) | 5,351 (5,350.95 rounded) | **$18,649** |
| R05-b | 84,600.00 | 400% | 9.96% (0.0996) | 8,426 (8,426.16 rounded) | **$15,574** |
| R05-c | 84,601.00 | above 400% | Not eligible | — | **$0** |

- **Parameters:** C5-P17, C5-P18, C5-P19, C5-P21.
- **Notes:**
  - R05-b and R05-c show the cliff: $1 more MAGI removes $15,574 of credit. The engine must show this effect. It must not suggest a way to reduce MAGI (D15).
  - With no repayment cap (C5-P19), the full advance credit is repaid if final MAGI is above 400%.
  - Rounding follows A2 (Form 8962 method).

## R06: Medicare IRMAA (2026 premiums)

The 2026 premium uses MAGI from the 2024 tax return (C2-P20). MFJ, both spouses on Part B and Part D. Amounts are per person per month.

| ID | 2024 MAGI (joint) | Tier | Part B premium | Part D adjustment | Expected annual IRMAA for the couple (Part B adjustment + Part D adjustment) |
|---|---|---|---|---|---|
| R06-a | 218,000 | None (at the threshold) | 202.90 | 0 | **$0** |
| R06-b | 218,001 | 1 | 284.10 | 14.50 | (81.20 + 14.50) × 12 × 2 = **$2,296.80** |
| R06-c | 230,000 | 1 | 284.10 | 14.50 | **$2,296.80** |

- **Parameters:** C2-P20, C5-P07, C5-P09, C5-P10.
- **Notes:**
  - R06-a and R06-b test the boundary: the first tier starts above $218,000.
  - The Part D adjustment is added to the plan premium. The plan premium is not a federal parameter and is not in these cases.
  - A life-changing-event appeal can change the lookback year. Not modeled here.

## R07: Required minimum distributions

RMD = prior December 31 balance ÷ Uniform Lifetime Table period for the owner's age at the end of the RMD year. The sole beneficiary is not a spouse more than 10 years younger (C7-P02), so the uniform table applies.

| ID | Owner birth year | Applicable age | First RMD year | Prior Dec 31 balance | Period | Expected RMD |
|---|---|---|---|---|---|---|
| R07-a | 1953 | 73 | 2026 | 500,000 | 26.5 | **$18,867.92** |
| R07-b | 1960 | 75 | 2035 | 500,000 | 24.6 | **$20,325.20** |
| R07-c | 1968 (H1 adult A) | 75 | 2043 | — | — | **No RMD before 2043** |

- **Parameters:** C7-P01, C7-P02, C7-P07.
- **Notes:**
  - Results are rounded to the cent.
  - R07-b and R07-c use the current table for a future year (A6). Store the table version with each result.
  - C7-P01 is *Pending* for the 1959 birth year. Add a 1959 case when the final regulations are out.
  - See A5 for the first-year deadline.

### R07-d: First RMD delayed to April 1 (A5)

- **Inputs:** As R07-a (born 1953, first RMD year 2026, RMD $18,867.92). The user chooses to delay the first RMD to April 1, 2027. December 31, 2026 balance (input; it includes the unpaid first RMD): $520,000. Period at age 74: 25.5 (C7-P07).
- **Steps:** 2027 RMD = 520,000 ÷ 25.5 = 20,392.16. RMD income in 2026 = 0. RMD income in 2027 = 18,867.92 + 20,392.16.
- **Expected:** 2026 RMD income **$0**. 2027 RMD income **$39,260.08** (two distributions).
- **Notes:** The case gives the December 31, 2026 balance as an input, so it does not depend on investment growth. The engine must keep the RMD year (2026) and the payment and tax year (2027) as two fields. It must not say which choice is better (D15).

## R08: Two MAGI measures in one year (2026)

Tests A4: the premium tax credit and IRMAA use different MAGI measures. The difference is non-taxable Social Security.

- **Inputs:** MFJ, both under 65. Marketplace coverage for both all year; household of 2; benchmark premium $24,000 (A3). Social Security benefits $24,000 (one spouse). Traditional IRA withdrawal $28,000 (no basis). Tax-exempt interest $2,000. Standard deduction.
- **Steps:**
  1. Taxable benefits (R03 rule): provisional income = 28,000 + 2,000 + ½ × 24,000 = 42,000. Between the base and the adjusted base (C2-P27): taxable = min(12,000, ½ × (42,000 − 32,000)) = 5,000. Non-taxable benefits = 19,000.
  2. AGI = 28,000 + 5,000 = 33,000. Taxable income = 33,000 − 32,200 = 800. Tax = 10% × 800 = 80.
  3. IRMAA MAGI = AGI + tax-exempt interest = 35,000. SSA uses it for the 2028 premium year (C2-P20).
  4. Credit MAGI = AGI + tax-exempt interest + non-taxable benefits = 33,000 + 2,000 + 19,000 = 54,000.
  5. Credit (R05 rule, A2 method): 54,000 ÷ 21,150 = 255.3% → 255. Applicable figure = 8.44 + 1.52 × 5 ÷ 50 = 8.592% → 0.0859. Contribution = 4,638.60 → 4,639. Credit = 24,000 − 4,639 = 19,361.
- **Expected:** Taxable benefits $5,000. AGI $33,000. Tax $80. IRMAA MAGI $35,000. Credit MAGI $54,000. Credit **$19,361**.
- **Parameters:** C2-P01, C2-P20, C2-P25, C2-P27, C5-P17, C5-P18, C5-P21.
- **Notes:** An engine that uses the IRMAA MAGI ($35,000, 165% FPL, figure 0.0491) for the credit gives a contribution of $1,719 and a credit of $22,281: $2,920 too high. The two measures must stay separate (D7).

## R09: Start months in a transition year (A8)

Tests how the engine derives months from dates. Inputs are test data.

| ID | Birth date | Choice | Derivation | Expected |
|---|---|---|---|---|
| R09-a (Social Security) | July 20, 1964 | Claim at the earliest month; $2,000 a month (input) | Attains 62 on July 19, 2026, so is not 62 for all of July. First benefit month: August 2026. Paid one month later: September. 2026 payments: September–December (benefits for August–November). The December benefit is paid in January 2027 | 2026 cash and taxable benefits **$8,000** (4 payments) |
| R09-a (Medicare) | July 20, 1964 | Signs up for Part B in April 2029 (before the birthday month) | Part B starts July 1, 2029. Base premium $202.90 (C5-P07; 2026 value under rule 1A) | 2029 Part B months **6**; premium **$1,217.40** |
| R09-b (Social Security) | March 1, 1964 | Claim at the earliest month | Attains 62 on February 28, 2026, so is 62 for all of March. First benefit month: March 2026, paid in April | First benefit month **March 2026**; 2026 payments **9** |
| R09-b (Medicare) | March 1, 1964 | Premium-free Part A | Birthday on the 1st: Part A starts the month before the 65th birthday | Part A start **February 1, 2029** |

- **Parameters:** C5-P07, C5-P22, C6-P01, C6-P22.
- **Notes:** The engine stores the dates; the annual row shows the month count. A user override replaces the derived month count for that year only and is shown as an override. Part B for a birthday on the 1st follows the sign-up table in C5-P22; the case does not test it.

## R10: Early withdrawals before 59½ (2026, A11 and A12)

- **Inputs:** Single, born 1970 (age 56 in 2026). Separates from employer X in 2026. Standard deduction. No other income.
  - Roth IRA: first contribution year 2015; total regular contributions $30,000; conversions $40,000 in 2020 and $40,000 in 2023, each fully taxable when converted. Roth withdrawal in 2026: $90,000.
  - Employer X 401(k) withdrawal: $30,000 (no basis). Traditional IRA withdrawal: $10,000 (no basis).
- **Steps:**
  1. Roth: not qualified (age under 59½). Ordering (A11): $30,000 from contributions (no tax, no extra tax); $40,000 from the 2020 conversion (its 5-year period 2020–2024 has ended: no extra tax); $20,000 from the 2023 conversion (inside its 2023–2027 period: extra tax 10% × 20,000 = 2,000). No earnings reached. Roth income = 0.
  2. 401(k): taxable $30,000. Rule of 55 applies (separation in 2026, the year of age 56; plan of that employer): no extra tax.
  3. IRA: taxable $10,000. The Rule of 55 does not apply to IRAs: extra tax 10% × 10,000 = 1,000.
  4. Ordinary income 40,000. Taxable income = 40,000 − 16,100 = 23,900. Tax = 1,240 + 12% × 11,500 = 2,620.
- **Expected:** Roth income **$0**. Ordinary income $40,000. Income tax **$2,620**. Additional tax **$3,000** ($2,000 Roth conversion + $1,000 IRA). Total federal tax $5,620.
- **Parameters:** C2-P02, C2-P25, C4-P01, C4-P02, C4-P03, C4-P06, C4-P07.
- **Notes:** The engine shows the additional tax as a separate line, not as income tax. It must not suggest a different withdrawal order to avoid the tax (D15). Governmental 457(b) withdrawals are not in this case; amounts rolled into a 457(b) from other plans stay subject to the additional tax.

## R11: Net investment income tax (2026)

- **Inputs:** MFJ. Realized long-term gains $60,000. Roth conversion from a traditional IRA $220,000 (no basis). No other income. No foreign income.
- **Steps:**
  1. Net investment income (NII) = gains 60,000. The conversion is not NII (IRS NIIT Q&A #9), but it is in AGI.
  2. NIIT MAGI = AGI = 220,000 + 60,000 = 280,000. Excess over the MFJ threshold (C2-P11) = 30,000.
  3. NIIT = 3.8% (C2-P10) × lesser of (60,000, 30,000) = 3.8% × 30,000.
- **Expected:** NIIT MAGI $280,000. NIIT **$1,140**.
- **Parameters:** C2-P10, C2-P11.
- **Notes:** Launch scope (support matrix 3a): NII = interest + dividends + realized gains, with no expense allocation; rental, royalty and passive income are out of scope and shown as a warning. NIIT MAGI is a fourth MAGI measure (AGI + foreign earned income exclusion adjustments). The thresholds are not indexed. Without the conversion, MAGI is $60,000 and NIIT is $0; the case does not say whether the conversion is a good choice (D15).

## R12: Self-employment tax (2026, O-2)

- **Inputs, common:** One adult. Net self-employment earnings are after business costs. No other income unless stated.
- **Parameters:** C2-P29, C2-P30, C2-P31, C2-P32, C6-P05.
- **Notes:** The wages in R12-b are Social Security wages (Form W-2 boxes 3 and 7), as on Schedule SE line 8a. The QBI deduction, the self-employed health insurance deduction, SEP / solo 401(k) contributions and the Additional Medicare Tax are not in these cases (F-X16). The cases test the tax and the AGI only; income tax follows R01.

### R12-a: Self-employment only

- **Inputs:** Net self-employment earnings $40,000.
- **Steps:** 1. Subject to SE tax = 40,000 × 92.35% = 36,940. 2. Social Security part = 12.4% × 36,940 = 4,580.56 (below the wage base). 3. Medicare part = 2.9% × 36,940 = 1,071.26. 4. Half deduction = 5,651.82 ÷ 2.
- **Expected:** SE tax **$5,651.82**. Deduction $2,825.91. AGI **$37,174.09**.

### R12-b: Wages and self-employment in the same year

- **Inputs:** Social Security wages $150,000 (January to June), then net self-employment earnings $40,000.
- **Steps:** 1. Subject to SE tax = 36,940. 2. Wage base room = 184,500 − 150,000 = 34,500. 3. Social Security part = 12.4% × smaller of (36,940, 34,500) = 4,278.00. 4. Medicare part = 1,071.26. 5. Half deduction = 5,349.26 ÷ 2.
- **Expected:** SE tax **$5,349.26**. Deduction $2,674.63. AGI **$187,325.37**.

### R12-c: Below the minimum

- **Inputs:** Net self-employment earnings $430.
- **Steps:** 430 × 92.35% = 397.11, less than $400 (C2-P31).
- **Expected:** SE tax **$0**. AGI $430.

## R13: Social Security earnings test (2026, review finding 1)

- **Inputs, common:** One person who gets retirement benefits before full retirement age (FRA) and has earnings. Benefit amounts are inputs. "Benefits paid" is the cash in the year and the amount that the taxable-benefit rule (R03) uses.
- **Parameters:** C6-P02, C6-P06, C6-P07, C6-P22, C6-P23.
- **Notes:** The engine withholds an annual dollar amount in the same year (PRD F-I5.8). SSA holds back whole monthly payments, so its timing can differ. The increase at FRA for withheld months is not calculated (PRD F-I5.9). Earnings count for the whole calendar year, also before the benefit starts; that is why R13-c needs the monthly rule. The grace year is the first year with benefits that has a non-service month before FRA (SSA Handbook 1807); R13-d shows a grace year after the first year with benefits.

### R13-a: Under FRA all year

- **Inputs:** Born March 10, 1963 (FRA 67, in 2030). Benefits $1,000 a month, 12 payments in 2026. Wages $34,480 in 2026. Not a grace year (the grace year was used in an earlier year).
- **Steps:** Excess = 34,480 − 24,480 (C6-P06) = 10,000. Withheld = 10,000 ÷ 2 = 5,000.
- **Expected:** Withheld **$5,000**. Benefits paid **$7,000**.

### R13-b: Year FRA is reached

- **Inputs:** Born July 2, 1959. FRA is 66 and 10 months (C6-P02). The person attains 66 on July 1, 2025 (C6-P22), so FRA is reached on May 1, 2026: the FRA month is May 2026. Benefits $2,000 a month, 12 payments in 2026. Wages $70,160 in January to April and $40,000 in May to December. Not a grace year (the grace year was used in an earlier year).
- **Steps:** Only January to April count. Excess = 70,160 − 65,160 (C6-P07) = 5,000. Withheld = 5,000 ÷ 3 = 1,666.67 (to the cent). The $40,000 from May does not count.
- **Expected:** Withheld **$1,666.67**. Benefits paid **$22,333.33**.

### R13-c: Grace year = first year with benefits

- **Inputs:** Born June 15, 1964. Attains 62 on June 14, 2026, so is 62 for all of July: first benefit month July 2026 (C6-P22). Wages $60,000 in January to June; leaves work June 30; no earnings after. Benefits $1,500 a month from July. No self-employment.
- **Steps:**
  1. Annual test alone: excess = 60,000 − 24,480 = 35,520; withheld = 17,760, more than all 2026 benefits. This is the result the monthly rule prevents.
  2. Monthly rule (C6-P23): 2026 is the grace year (first year with benefits, and it has non-service months). July to December each have earnings $0, at or below $2,040, and no self-employment, so each is a full-benefit month. Withheld = 0.
  3. Payment timing (C6-P22): benefits for July to November are paid in August to December; the December benefit is paid in January 2027.
- **Expected:** Withheld **$0**. 2026 benefits paid **$7,500** (5 payments).

### R13-d: Grace year later than the first year with benefits

- **Inputs:** Born June 15, 1964 (FRA 67, in 2031). Benefits $1,500 a month from July 2026, claimed while still working. Wages $3,000 every month of 2026. Wages $20,000 a month in January to March 2027; leaves work March 31, 2027; no earnings after. No self-employment. Values frozen at 2026 (rule 1A).
- **Steps:**
  1. 2026: every month has wages of $3,000, above $2,040 (C6-P23), so 2026 has no non-service month and is not the grace year. Annual test only.
  2. 2027 annual test: excess = 60,000 − 24,480 (C6-P06) = 35,520; withheld = 17,760.
  3. 2027 is the grace year: April to December are non-service months, so their benefits are paid in full. Withholding applies only to January to March, up to their benefits: 3 × 1,500 = 4,500. Withheld = min(17,760, 4,500) = 4,500.
  4. Payment timing (C6-P22): 12 payments in 2027 (the December 2026 to November 2027 benefits) = 18,000.
- **Expected:** 2027 withheld **$4,500**. 2027 benefits paid **$13,500**. (An engine that uses "first year with benefits" would find no grace year in 2027 and withhold $17,760.)

## R14: Payroll tax on wages (2026, review finding 2)

- **Inputs, common:** Wages are Form W-2 wages before pre-tax plan deferrals. One employer for each person.
- **Parameters:** C2-P30, C2-P33, C2-P34, C2-P35, C6-P05.
- **Notes:** Employer shares are not the employee's cost and are not in these cases. Withholding of the Additional Medicare tax is a payment, not a second cost.

### R14-a: Wages with a pre-tax deferral

- **Inputs:** Single. Wages $100,000; pre-tax 401(k) deferral 10% ($10,000).
- **Steps:** Social Security tax = 6.2% × 100,000 = 6,200. Medicare tax = 1.45% × 100,000 = 1,450. The deferral lowers income-tax wages to 90,000 but not payroll-tax wages.
- **Expected:** Payroll tax **$7,650**. Additional Medicare tax $0. Wages for income tax $90,000.

### R14-b: Wages above the wage base and the threshold

- **Inputs:** Single. Wages $210,000.
- **Steps:** Social Security tax = 6.2% × 184,500 (C6-P05) = 11,439. Medicare tax = 1.45% × 210,000 = 3,045. Additional Medicare tax = 0.9% × (210,000 − 200,000) = 90.
- **Expected:** Payroll tax **$14,484**. Additional Medicare tax **$90**. Total **$14,574**.

### R14-c: Married couple, wages and self-employment

- **Inputs:** Married filing jointly. A: wages $150,000. B: wages $90,000, and net self-employment earnings $40,000 (self-employment income 40,000 × 92.35% = 36,940).
- **Steps:**
  1. A: 6.2% × 150,000 = 9,300; 1.45% × 150,000 = 2,175. B: 6.2% × 90,000 = 5,580; 1.45% × 90,000 = 1,305.
  2. Additional Medicare tax on wages: 240,000 is below 250,000, so 0.
  3. Reduced threshold for self-employment income = 250,000 − 240,000 = 10,000. Additional Medicare tax = 0.9% × (36,940 − 10,000) = 242.46.
- **Expected:** Payroll tax A **$11,475**, B **$6,885**. Additional Medicare tax **$242.46**. (B's self-employment tax follows R12.)

### R14-d: Job not covered by Social Security (added December 2, 2026, #47)

- **Inputs:** Single. Wages $80,000 from a state government job that is not covered by Social Security (member of a qualifying public retirement system, no Section 218 agreement). Hired after March 31, 1986.
- **Steps:** Social Security tax = 0 (job not covered; IRS Pub 963). Medicare tax = 1.45% × 80,000 = 1,160 (Medicare is mandatory for public employees hired after March 31, 1986; IRS Pub 963). The wages do not use any of the wage base (C6-P05).
- **Expected:** Payroll tax **$1,160**. Additional Medicare tax $0.

## R15: Designated Roth withdrawals (2026, review 2 P1-01)

- **Inputs, common:** One person; one designated Roth account in a 401(k). Withdrawals in 2026. "Basis" is the designated Roth contributions still in the account.
- **Parameters:** C4-P01, C4-P02, C4-P08.
- **Notes:** A qualified withdrawal needs both the end of the 5-taxable-year period in that plan and age 59½, disability or death. A withdrawal that is not qualified is pro rata from basis and earnings (IRS FAQs on designated Roth accounts; R15-b uses the IRS FAQ numbers). This is not the Roth IRA order (contributions first, R10).

### R15-a: Qualified

- **Inputs:** Age 62. First designated Roth contribution to the plan in 2018. Balance $100,000; basis $60,000. Withdrawal $10,000.
- **Steps:** The period (2018 to 2022) has ended and the person is over 59½, so the withdrawal is qualified.
- **Expected:** Taxable **$0**. Additional tax **$0**. Not in any MAGI.

### R15-b: Not qualified, before 59½

- **Inputs:** Age 52. Left the employer at 50 (no Rule of 55). First contribution in 2015. Balance $10,000; basis $9,400. Withdrawal $5,000.
- **Steps:** Under 59½, so not qualified. Basis part = 5,000 × 9,400 ÷ 10,000 = 4,700. Earnings part = 300. Additional tax = 10% (C4-P01) × 300 = 30.
- **Expected:** Taxable **$300**. Additional tax **$30**. Remaining basis **$4,700**.

### R15-c: Not qualified, period not ended

- **Inputs:** Age 61. First contribution to this plan in 2023. Balance $20,000; basis $18,000. Withdrawal $10,000.
- **Steps:** The period counts 2023, 2024, 2025, 2026 and 2027, so it ends after 2027; a 2026 withdrawal is not qualified. Basis part = 10,000 × 18,000 ÷ 20,000 = 9,000. Earnings part = 1,000. Over 59½, so no additional tax.
- **Expected:** Taxable **$1,000**. Additional tax **$0**. Remaining basis **$9,000**.

## Part 2: household-year cases

Each case is **one calendar year** for the H1 test household from the [competitor walkthroughs](../research/competitor_walkthroughs.md) (or a stated variant). The cases combine the Part 1 rules in one year, as the D11 shared annual layer must do.

### Rules for Part 2

- **Law and values (choice 1A, approved November 29, 2026):** every year uses the 2026 values from the category tables without change. Only end dates already in law apply. So the enhanced senior deduction (C2-P04) is not available after 2028, and the poverty guidelines for 2026 coverage (the 2025 guidelines, C5-P21) and the 2026 premiums (C5-P07, C5-P10) are used for later years. The results are test fixtures, not forecasts.
- **Spending and benefits:** H1 spending ($85,000) and Social Security amounts are used as nominal amounts in each case year, with no inflation and no cost-of-living increase.
- **Balances:** start-of-year balances are given as inputs when a case needs them. No case depends on investment growth.
- **Withdrawals (choice 2C, approved November 29, 2026):** gross withdrawals are fixed inputs. One pass calculates tax, premiums and the cash result. Case HY2-S also solves for the withdrawal that pays spending, tax and premiums.
- **No investment income** (interest, dividends) unless a case states it. Federal income tax only: payroll tax is a given input where wages exist, and no state tax.
- **Health premiums:** the Marketplace plan chosen costs the same as the benchmark plan, and the advance credit equals the final credit. Medicare cases include Part B and the IRMAA amounts, not Part D plan premiums.

**Cash result** = cash in (wages after payroll deductions, Social Security, all withdrawals) − cash out (spending, federal income tax, health premiums after the credit). A positive result is a surplus; a negative result is a shortfall that the D11 loop must fill. A Roth conversion is not cash in.

### Step order (assumption for these cases)

D11 defers ordering and tolerance to the TAD. These cases use this order:

1. Fixed inputs: wages, Social Security, coverage status, withdrawals and conversions.
2. Gross income items: wages, ordinary withdrawals and conversions, realized gains (proceeds × (1 − basis ratio)).
3. Taxable Social Security (R03 rule), with other income = all other income in step 2.
4. Deductions and federal income tax (R01, R02 rules).
5. MAGI and the Marketplace credit for the coverage year (R05 rule); IRMAA from the MAGI two years earlier (R06 rule).
6. Cash result.

H1 taxable account basis ratio: $120,000 ÷ $200,000 = 60%. So a sale with proceeds P realizes a long-term gain of 0.4 × P. The cases assume all gains are long-term.

### Added assumptions and unverified items

| # | Item | What the cases assume | Used in |
|---|---|---|---|
| A8 | Coverage months and claim months | **Closed November 30, 2026 (engine derives; user can override).** The engine derives default benefit and coverage months from the birth date and the chosen start dates (C6-P22, C5-P22), and counts Social Security cash and taxable benefits by the month paid. The user can override the months for a year. HY4–HY6 keep full-year inputs; R09 tests the derivation | HY4, HY5, HY6, R09 |
| A9 | Marketplace credit when one spouse has Medicare | **Verified November 30, 2026.** Family size and household income use the tax family (both spouses on a joint return), whatever their coverage (26 CFR 1.36B-1(d), (e)). The benchmark covers only the coverage family: members enrolled in a Marketplace plan and not eligible for other minimum essential coverage for the full month (26 CFR 1.36B-3(b)(2), (c)(1), (f)). Medicare is minimum essential coverage (26 CFR 1.36B-2(c)(2)). **Engine (approved):** a person's credit months end at their first full month of Medicare eligibility, even if not enrolled, with a warning if they keep the Marketplace plan. **Corrected December 1, 2026 (review 2 P2-01, option A):** 26 CFR 1.36B-2(c)(2)(ii) treats a person who does not enroll as eligible only from the first day of the fourth calendar month after the eligibility event, and a person who would pay a premium for Part A and is not enrolled keeps the credit (HealthCare.gov). PRD F-M3.4 has the corrected rule | HY4 |
| A10 | RMD from a 401(k) | **Verified November 30, 2026.** Plans use the same Uniform Lifetime Table; each plan's RMD must come from that plan (403(b)s and IRAs can be added together within their own type). A plan may let a non-5% owner who still works there wait until retirement; A is retired, so the age rule applies (IRS RMD topics page; IRS RMD comparison chart). **Engine (approved):** no "still working" delay at launch. If a person has wages from a plan employer past the applicable age, the engine warns and lets the user enter the plan's actual RMD as a labelled user-entered distribution (D10). The delay is a Later candidate | HY6 |
| A11 | Roth IRA withdrawals | **Verified November 30, 2026 (26 U.S.C. §408A(d)).** Qualified distributions are not in gross income, so not in AGI or any MAGI. Qualified = age 59½, death, disability or first-home purchase, and after the 5-year period from the first Roth contribution year (C4-P07). Non-qualified: ordering (contributions, then conversions first-in first-out with the taxable part first, then earnings); a conversion withdrawn within its own 5 years gets the additional tax (C4-P01, C4-P06). **Engine (approved):** full ordering with both clocks. HY6 assumes A's 5-year period is met. R10 tests the ordering | HY6, R10 |
| A12 | Age 59½ rule | **Closed November 30, 2026.** The rule is in the parameter tables (C4-P01 to C4-P05); rechecked in IRS Topic 558. The additional tax is 10% of the taxable part of a distribution before 59½. **Engine (approved):** supported exceptions are the Rule of 55 (user confirms the separation year and that the plan belongs to that employer; plans only, not IRAs), governmental 457(b) (amounts rolled in from other plans stay subject to the tax; **changed December 1, 2026:** at launch the engine does not track rolled-in amounts and shows a warning that they may be subject to the tax; separate tracking is a Later feature, PRD F-S16), and Roth contributions and conversions past their own 5 years (A11). For any other exception the user marks the withdrawal "exception applies", shown as user-entered. SEPP is out of launch scope. The Part 2 cases have no withdrawal before 59½. R10 tests the rule | All, R10 |

### Case summary

| ID | Year | Filing | What it tests | Expected federal tax | Expected credit / IRMAA | Expected cash result |
|---|---|---|---|---|---|---|
| HY1 | 2030 | MFJ | Staggered retirement: wages + 401(k) withdrawal | 8,840.00 | Employer coverage | +3,275.00 |
| HY2 | 2032 | MFJ | Pre-Medicare gap year: three account types, 0% gains band, credit for 2 | 467.50 | Credit 19,537 | +1,944.50 |
| HY2-S | 2032 | MFJ | HY2 with a solved IRA withdrawal (D11 loop) | 2,199.00 | Credit 17,009 | 0.00 |
| HY3 | 2032 | MFJ | HY2 + $40,000 Roth conversion | 4,865.00 | Credit 0 (above 400% FPL) | −21,990.00 |
| HY4 | 2033 | MFJ | A on Medicare, B on the Marketplace; IRMAA lookback | 302.50 | Credit 7,537; IRMAA tier 1 for A | −6,473.70 |
| HY5 | 2038 | MFJ | Both on Social Security and Medicare | 1,597.00 | No IRMAA | +4,933.40 |
| HY5-b | 2038 | MFJ | HY5 + $10,000 more 401(k) withdrawal | 3,640.40 | No IRMAA | +12,890.00 |
| HY6 | 2043 | MFJ | A's first RMD | 147.00 | No IRMAA | +24,383.40 |
| HY7 | 2031 | Single | Individual, pre-Medicare, credit for 1 | 2,494.00 | Credit 7,324 | +11,780.00 |

### HY1: staggered retirement year (2030)

- **Inputs:** A (62) stopped work before 2030 and has no wages. B (59) works all year: Form W-2 wages $90,000; payroll tax and other payroll deductions $6,885 (input; it equals B's payroll tax by the R14 rule, 7.65% × 90,000). Family coverage through B's employer: $6,000 employee premium, paid after tax (input). A's 401(k) withdrawal $20,000. No other withdrawals.
- **Steps:**
  1. Ordinary income = 90,000 + 20,000 = 110,000. Both under 65: deduction 32,200.
  2. Taxable income 77,800. Tax = 2,480 + 12% × 53,000 = 8,840.
  3. Cash in = 90,000 − 6,885 + 20,000 = 103,115. Cash out = 85,000 + 8,840 + 6,000 = 99,840.
- **Expected:** Tax $8,840.00. Cash result +$3,275.00.
- **Parameters:** C2-P01, C2-P25.

### HY2: pre-Medicare gap year (2032)

- **Inputs:** Both retired: A 64, B 61. No Social Security. Marketplace coverage for both all year; household of 2; benchmark premium $24,000. Withdrawals: cash $15,000; taxable account sale, proceeds $40,000; B's traditional IRA $36,875 (no basis).
- **Steps:**
  1. Gain = 0.4 × 40,000 = 16,000. Ordinary income = 36,875.
  2. Ordinary taxable = 36,875 − 32,200 = 4,675. Tax = 10% × 4,675 = 467.50. Gains fill taxable income from 4,675 to 20,675: all at 0%.
  3. MAGI = 36,875 + 16,000 = 52,875 = 250% of 21,150. Applicable figure 0.0844. Required contribution = 4,462.65, rounded to 4,463 (A2). Credit = 24,000 − 4,463 = 19,537.
  4. Cash in = 15,000 + 40,000 + 36,875 = 91,875. Cash out = 85,000 + 467.50 + 4,463 (premium after credit) = 89,930.50.
- **Expected:** Tax $467.50. Credit $19,537. Cash result +$1,944.50.
- **Parameters:** C2-P01, C2-P12, C2-P25, C5-P17, C5-P18, C5-P21.
- **Notes:** MAGI is exactly at a band edge (250%). Both bands give 8.44% there, so the engine must give the same result from either side.

### HY2-S: solved withdrawal (2032)

- **Inputs:** As HY2, but no cash withdrawal. The taxable sale ($40,000 proceeds) is fixed. B's IRA withdrawal W is solved so that the cash result is zero. Order assumption: the IRA fills the remaining need.
- **Steps:**
  1. Need: 85,000 + tax(W) + contribution(W) = 40,000 + W.
  2. In the solution range, tax(W) = 10% × (W − 32,200) and MAGI = W + 16,000 is between 300% and 400% FPL, so contribution(W) = 0.0996 × (W + 16,000), rounded to the nearest whole dollar (A2).
  3. Without the rounding: 85,000 − 3,220 + 1,593.60 − 40,000 = W × (1 − 0.10 − 0.0996). W = 43,373.60 ÷ 0.8004 = 54,189.905…
  4. With the rounding, the smallest W to the cent that gives a cash result of zero or more is 54,190.00. Check: MAGI 70,190.00 is 331% FPL (in the flat band); ordinary taxable 21,990.00 is in the 10% bracket. Tax 2,199.00; contribution 6,990.92, rounded to 6,991; credit 17,009. Cash in 94,190.00 = cash out 94,190.00. At W = 54,189.99 the result is −$0.01.
- **Expected:** W = $54,190.00. Tax $2,199.00. Credit $17,009. Cash result $0.00.
- **Fixed-point check** (start W = 45,000; next W = 45,000 + tax + contribution):

  | Iteration | W in | Tax | Contribution | W out |
  |---|---|---|---|---|
  | 1 | 45,000.00 | 1,280.00 | 5,856 | 52,136.00 |
  | 2 | 52,136.00 | 1,993.60 | 6,786 | 53,779.60 |
  | 3 | 53,779.60 | 2,157.96 | 6,950 | 54,107.96 |
  | 4 | 54,107.96 | 2,190.80 | 6,983 | 54,173.80 |
  | 5 | 54,173.80 | 2,197.38 | 6,989 | 54,186.38 |

  The loop reaches 54,190.00 at iteration 8 and stays there. In iteration 1, % FPL is 288 and the applicable figure is 0.0960 (A2). Each pass closes about 80% of the remaining gap. The tolerance and the iteration cap are for the TAD (D11); this table only checks the direction and the end value.
- **Parameters:** as HY2.
- **Notes:** In iteration 1, MAGI is 61,000 (288% FPL, sloped band). From iteration 2 it is in the flat band. An engine that uses the band from the first pass only gives a wrong result.

### HY3: Roth conversion in the gap year (2032)

- **Inputs:** As HY2, plus a $40,000 conversion from B's traditional IRA to a Roth IRA. B has no IRA basis, so the pro rata ratio is 0 and all of the conversion is taxable (R04 rule).
- **Steps:**
  1. Ordinary income = 36,875 + 40,000 = 76,875. Ordinary taxable = 44,675. Tax = 2,480 + 12% × 19,875 = 4,865. Gains: taxable income 60,675 is below 98,900, so 0%.
  2. MAGI = 92,875 = 439% FPL. Above 400%: credit 0. Premium paid = 24,000.
  3. Cash in = 91,875 (the conversion is not cash). Cash out = 85,000 + 4,865 + 24,000 = 113,865.
- **Expected:** Tax $4,865.00. Credit $0. Cash result −$21,990.00.
- **Difference from HY2:** tax +$4,397.50; credit −$19,537; total +$23,934.50 for the year.
- **Parameters:** C2-P01, C2-P12, C2-P23, C2-P25, C5-P17, C5-P18, C5-P19, C5-P21.
- **Notes:** The case shows the cost in the conversion year only. It does not show later-year effects and does not say whether the conversion is a good choice (D15). A later household-projection case (not in this document) is necessary for multi-year effects.

### HY4: one spouse on Medicare (2033)

- **Inputs:** A (65) has Medicare Parts A, B and D for all 12 months (A8). B (62) has Marketplace coverage all year; B's benchmark premium $12,000 (input). Household of 2 for the credit (A9). MAGI for 2031 (input, the year B stopped work): $225,000. Withdrawals: cash $10,000; taxable sale proceeds $40,000; B's IRA $36,875.
- **Steps:**
  1. Deduction = 32,200 + 1,650 (A only is 65+; the enhanced senior deduction ended after 2028) = 33,850.
  2. Ordinary taxable = 36,875 − 33,850 = 3,025. Tax = 302.50. Gain 16,000 at 0%.
  3. MAGI 2033 = 52,875 = 250% FPL. Contribution = 4,462.65, rounded to 4,463 (A2). Credit = 12,000 − 4,463 = 7,537.
  4. IRMAA for A uses 2031 MAGI $225,000: tier 1. A's Part B = 284.10 × 12 = 3,409.20. Part D adjustment = 14.50 × 12 = 174.00.
  5. Cash in = 86,875. Cash out = 85,000 + 302.50 + 4,463 + 3,409.20 + 174.00 = 93,348.70.
- **Expected:** Tax $302.50. Credit $7,537. A's IRMAA: tier 1 ($81.20 Part B + $14.50 Part D a month). Cash result −$6,473.70.
- **Parameters:** C2-P01, C2-P04, C2-P20, C2-P25, C2-P26, C5-P07, C5-P10, C5-P17, C5-P21.
- **Notes:** IRMAA comes from a work year, not from 2033 income. A life-changing-event appeal (work stoppage) can change this. Not modeled.

### HY5: both on Social Security and Medicare (2038)

- **Inputs:** A (70) receives $2,800 a month and B (67) receives $1,900 a month, all 12 months (A8). Total benefits $56,400. Both have Medicare all year. MAGI for 2036 (input): $150,000. Withdrawals: A's 401(k) $30,000; taxable sale proceeds $10,000 (gain 4,000).
- **Steps:**
  1. Other income = 30,000 + 4,000 = 34,000. Provisional income = 34,000 + 28,200 = 62,200. Tier 1 = min(28,200, 15,100) = 15,100. Taxable benefits = min(85% × 18,200 + min(15,100, 6,000), 47,940) = 15,470 + 6,000 = 21,470.
  2. Deduction = 32,200 + 2 × 1,650 = 35,500. Ordinary income = 30,000 + 21,470 = 51,470. Ordinary taxable = 15,970. Tax = 10% × 15,970 = 1,597 (all in the 10% bracket). Gain 4,000 at 0%.
  3. No IRMAA (2036 MAGI below 218,000). Part B = 2 × 202.90 × 12 = 4,869.60.
  4. Cash in = 56,400 + 30,000 + 10,000 = 96,400. Cash out = 85,000 + 1,597 + 4,869.60 = 91,466.60.
- **Expected:** Taxable benefits $21,470. Tax $1,597.00. Cash result +$4,933.40.
- **Parameters:** C2-P01, C2-P12, C2-P17, C2-P25, C2-P26, C2-P27, C5-P07, C5-P10.

### HY5-b: one more withdrawal in the same year (2038)

- **Inputs:** As HY5, but A's 401(k) withdrawal is $40,000.
- **Steps:** Provisional income 72,200. Taxable benefits = 85% × 28,200 + 6,000 = 29,970 (below the 47,940 cap). Ordinary taxable = 40,000 + 29,970 − 35,500 = 34,470. Tax = 2,480 + 12% × 9,670 = 3,640.40.
- **Expected:** Taxable benefits $29,970. Tax $3,640.40. Cash result +$12,890.00.
- **Difference from HY5:** the extra $10,000 withdrawal adds $8,500 of taxable benefits and $2,043.40 of tax (20.43% of the extra withdrawal, in the 10% and 12% brackets).
- **Notes:** This tests that the engine recalculates taxable benefits when a withdrawal changes. The case does not say which withdrawal amount to use (D15).

### HY6: first RMD year (2043)

- **Inputs:** A (75) and B (72): Social Security and Medicare as in HY5. MAGI for 2041 (input): $100,000. A's 401(k) balance on December 31, 2042: $590,400. Planned withdrawals: Roth IRA $34,000 (A11: qualified, because A is over 59½ and A's first Roth contribution year was more than 5 years earlier). B was born in 1971, so B's applicable age is 75 and B has no RMD in 2043. B is 3 years younger than A, so the Uniform Lifetime Table applies (C7-P02).
- **Steps:**
  1. RMD = 590,400 ÷ 24.6 = 24,000 (A10).
  2. Provisional income = 24,000 + 28,200 = 52,200. Tier 1 = min(28,200, 10,100) = 10,100. Taxable benefits = 85% × 8,200 + min(10,100, 6,000) = 6,970 + 6,000 = 12,970.
  3. Ordinary taxable = 24,000 + 12,970 − 35,500 = 1,470. Tax = 147.
  4. Part B = 4,869.60 (no IRMAA).
  5. Cash in = 56,400 + 34,000 + 24,000 = 114,400. Cash out = 85,000 + 147 + 4,869.60 = 90,016.60. The surplus goes to the taxable account (cost basis = amount added).
- **Expected:** RMD $24,000.00. Tax $147.00. Cash result +$24,383.40, added to the taxable account.
- **Difference from the same year without the RMD:** provisional income 28,200 is below 32,000, so taxable benefits would be 0 and tax 0. The RMD adds $12,970 of taxable benefits and $147 of tax.
- **Parameters:** C2-P01, C2-P17, C2-P25, C2-P26, C2-P27, C5-P07, C7-P01, C7-P02, C7-P07.

### HY7: individual, pre-Medicare (2031)

- **Inputs:** Variant H1-S: one adult, born 1968 (63), single filer, retired in 2030. No Social Security. Marketplace coverage all year; household of 1; benchmark premium $12,000 (input). Spending $50,000 (input). Withdrawals: cash $10,000; taxable sale proceeds $20,000 (basis ratio 60%, gain 8,000); 401(k) $38,950.
- **Steps:**
  1. Ordinary taxable = 38,950 − 16,100 = 22,850. Tax = 1,240 + 12% × 10,450 = 2,494. Taxable income 30,850 is below 49,450, so the gain is at 0%.
  2. MAGI = 46,950 = 300% of 15,650. Applicable figure 0.0996. Contribution = 4,676.22, rounded to 4,676 (A2). Credit = 12,000 − 4,676 = 7,324.
  3. Cash in = 10,000 + 20,000 + 38,950 = 68,950. Cash out = 50,000 + 2,494 + 4,676 = 57,170.00.
- **Expected:** Tax $2,494.00. Credit $7,324. Cash result +$11,780.00.
- **Parameters:** C2-P02, C2-P12, C2-P25, C5-P17, C5-P18, C5-P21.

## Sources

Opened for this document (values in the category tables):

- IRS Rev. Proc. 2025-32 (2026 inflation adjustments), §4.01, §4.03, §4.14: https://www.irs.gov/pub/irs-drop/rp-25-32.pdf
- IRS Rev. Proc. 2025-25 (2026 applicable percentage table), §3.01 and §3.02: https://www.irs.gov/pub/irs-drop/rp-25-25.pdf
- HHS ASPE 2025 poverty guidelines: https://aspe.hhs.gov/sites/default/files/documents/dd73d4f00d8a819d10b2fdb70d254f7b/detailed-guidelines-2025.pdf
- 26 CFR 1.36B-1(h), federal poverty line definition (Cornell LII mirror; the eCFR page blocks automated reading; opened November 30, 2026, for A1): https://www.law.cornell.edu/cfr/text/26/1.36B-1
- CMS, Plan Year 2026 Marketplace Plans and Prices fact sheet (open enrollment November 1, 2025 – January 15, 2026; opened November 30, 2026, for A1): https://www.cms.gov/newsroom/fact-sheets/plan-year-2026-marketplace-plans-prices-fact-sheet
- Federal Register, 2025 HHS poverty guidelines, 90 FR 5917 (January 17, 2025; opened November 30, 2026, for A1): https://www.govinfo.gov/content/pkg/FR-2025-01-17/html/2025-01377.htm
- IRS, Instructions for Form 8962 (2025), Worksheet 2 and lines 5, 7, 8a (opened November 30, 2026, for A2): https://www.irs.gov/instructions/i8962
- IRS, draft Form 8962 (2026), lines 5, 7, 8a, 8b (opened November 30, 2026, for A2): https://www.irs.gov/pub/irs-dft/f8962--dft.pdf
- SSA, 20 CFR 418.1010(b)(6), IRMAA MAGI (reviewed August 20, 2026; opened November 30, 2026, for A4): https://www.ssa.gov/OP_Home/cfr20/418/418-1010.htm
- HealthCare.gov, Modified Adjusted Gross Income (MAGI) (opened November 30, 2026, for A4): https://www.healthcare.gov/glossary/modified-adjusted-gross-income-magi/
- IRS, Modified adjusted gross income (updated November 27, 2026; opened November 30, 2026, for A4): https://www.irs.gov/credits-deductions/modified-adjusted-gross-income
- IRS, Retirement topics: Required minimum distributions (updated April 8, 2026; opened November 30, 2026, for A5): https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-required-minimum-distributions-rmds
- IRS, RMD comparison chart: IRAs vs. defined contribution plans (marked historical; updated November 13, 2026; opened November 30, 2026, for A5 and A10): https://www.irs.gov/retirement-plans/rmd-comparison-chart-iras-vs-defined-contribution-plans
- Federal Register, T.D. 9930, updated life expectancy and distribution period tables, 85 FR 72472 (November 12, 2020; opened November 30, 2026, for A6): https://www.govinfo.gov/content/pkg/FR-2020-11-12/html/2020-24723.htm
- IRS, draft 2026 Schedule 1-A (Form 1040), Parts I and V (created June 16, 2026; opened November 30, 2026, for A7): https://www.irs.gov/pub/irs-dft/f1040s1a--dft.pdf
- SSA POMS RS 00615.015, How the day of birth affects benefits (opened November 30, 2026, for A8): https://secure.ssa.gov/POMS.NSF/LNX/0300615015
- SSA, iClaim help: when benefits start (opened November 30, 2026, for A8): https://www.ssa.gov/help/iClaim_startBenefits.html
- SSA blog, Get your Social Security benefit statement (SSA-1099) (January 30, 2025; opened November 30, 2026, for A8): https://www.ssa.gov/blog/en/posts/2025-01-30.html
- Medicare.gov, When does Medicare coverage start? (opened November 30, 2026, for A8): https://www.medicare.gov/basics/get-started-with-medicare/sign-up/when-does-medicare-coverage-start
- 26 CFR 1.36B-2(c)(2) and 1.36B-3(b), (c), (f) (Cornell LII mirror; opened November 30, 2026, for A9): https://www.law.cornell.edu/cfr/text/26/1.36B-2 and https://www.law.cornell.edu/cfr/text/26/1.36B-3
- 26 U.S.C. §408A(d), Roth IRA distribution rules (Cornell LII mirror; opened November 30, 2026, for A11): https://www.law.cornell.edu/uscode/text/26/408A
- IRS Topic 558, Additional tax on early distributions from retirement plans other than IRAs (updated November 9, 2026; opened November 30, 2026, for A12): https://www.irs.gov/taxtopics/tc558
- IRS, Schedule SE (Form 1040) 2026, Part I lines 4a–13 (opened December 1, 2026, for R12): https://www.irs.gov/pub/irs-pdf/f1040sse.pdf
- IRS Topic 751, Topic 560 and Topic 424 (payroll tax rates, Additional Medicare tax, 401(k) deferrals; opened December 1, 2026, for R14): https://www.irs.gov/taxtopics/tc751, https://www.irs.gov/taxtopics/tc560, https://www.irs.gov/taxtopics/tc424
- IRS Pub 963, Federal-State Reference Guide (Social Security and Medicare coverage of state and local government employees; opened December 2, 2026, for R14-d): https://www.irs.gov/pub/irs-pdf/p963.pdf
- SSA, Receiving benefits while working (2026 limits and ratios; opened December 1, 2026, for R13): https://www.ssa.gov/benefits/retirement/planner/whileworking.html
- SSA, Special earnings limit rule (2026 monthly limits; opened December 1, 2026, for R13): https://www.ssa.gov/benefits/retirement/planner/rule.html
- SSA Handbook 1807, Grace year and non-service month (opened December 1, 2026, for R13-d): https://www.ssa.gov/OP_Home/handbook/handbook.18/handbook-1807.html
- IRS, Retirement topics: designated Roth account, and IRS FAQs on designated Roth accounts (opened December 1, 2026, for R15): https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-designated-roth-account and https://www.irs.gov/retirement-plans/retirement-plans-faqs-on-designated-roth-accounts
- HealthCare.gov, Medicare and the Marketplace, and 26 CFR 1.36B-2(c)(2)(ii) with Example 3 (opened December 1, 2026, for the A9 correction): https://www.healthcare.gov/medicare/ and https://www.law.cornell.edu/cfr/text/26/1.36B-2
- IRS, Net Investment Income Tax (updated July 1, 2026) and Questions and Answers on the NIIT (updated September 14, 2026), opened November 30, 2026, for R11: https://www.irs.gov/individuals/net-investment-income-tax and https://www.irs.gov/newsroom/questions-and-answers-on-the-net-investment-income-tax
- CMS 2026 Medicare Parts A & B premiums and deductibles fact sheet: https://www.cms.gov/newsroom/fact-sheets/2026-medicare-parts-b-premiums-deductibles
- 26 U.S.C. §86 (Cornell LII): https://www.law.cornell.edu/uscode/text/26/86
- 26 CFR 1.401(a)(9)-9(c), Uniform Lifetime Table (eCFR): https://www.ecfr.gov/current/title-26/chapter-I/subchapter-A/part-1/subject-group-ECFR6f8c3724b50e44d/section-1.401(a)(9)-9
- IRS Pub 915 (base amounts only; the web page was cut off): https://www.irs.gov/publications/p915

Opened but not usable for the needed text: IRS Pub 590-B web page (the 2025 edition loaded in part only; see A5). Not opened: the IRS RMD worksheet PDF (fetch failed).

Part 2 uses no new sources; the H1 inputs are test data from the competitor walkthroughs.

All arithmetic in this document was checked with a script on November 29, 2026. The premium-tax-credit results were recalculated with the Form 8962 method (A2), and R01-d, R07-d and R08–R11 were added; all were checked with a script on November 30, 2026. R12 was checked with a script on December 1, 2026.
