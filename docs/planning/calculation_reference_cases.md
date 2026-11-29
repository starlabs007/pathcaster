# Calculation reference cases

Status: **Part 1 of 2: single-rule cases.** Part 2 (household-year cases, built from these cases and the H1 test household) follows in a separate change.
Last updated: November 29, 2026.

## Purpose

D17 needs hand-checked reference cases before the PRD. Each case here tests **one rule** with fixed inputs and an expected result. Engineering can use the cases as unit-test fixtures. Reviewers can check each case by hand from the cited parameters.

Rules for this document:

- Tax year **2026** for all cases. The 2027 values are for the later regression gate (D17), not for these cases.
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

These items are in the cases but are not verified from an opened primary source. Each one is a gate item before the PRD treats the case as final.

| # | Item | What the cases assume | Used in |
|---|---|---|---|
| A1 | Poverty guideline year for the 2026 premium tax credit | The 2025 guidelines (published in the year before the coverage year) | R05 |
| A2 | Rounding of the applicable percentage and the required contribution | No rounding until the final cent | R05 |
| A3 | Benchmark (second-lowest-cost silver) premium | A fixed input of $24,000 a year. Real values depend on the rating area and ages | R05 |
| A4 | MAGI definition for IRMAA and for the premium tax credit | Given directly as an input. The cases do not build MAGI from AGI | R05, R06 |
| A5 | First RMD deadline (required beginning date) | The first RMD is for the year the owner reaches the applicable age. The April 1 deadline of the next year changes the payment date, not the RMD year. Not verified from the current Pub 590-B | R07 |
| A6 | Uniform Lifetime Table applicability | The current eCFR table applies to 2026 and later distribution years | R07 |
| A7 | Enhanced senior deduction phaseout rate | Not used. R01-b keeps MAGI below the phaseout start (C2-P05) | R01 |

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

- **Parameters:** C1-P04 (the 7,500 contribution limit), C2-P23, C2-P24.
- **Notes:**
  - R04-b: the person also has a Roth IRA, a 401(k) and a spouse with a traditional IRA. None of these change the result. The engine must keep the pool per person.
  - R04-c: assumes the plan accepts the roll-in and the 7,500 had no earnings before the conversion. Only pre-tax amounts can roll into the plan.
  - R04-d: the December 31 value is used, not the value on the conversion date. A rollover in after the conversion still changes the ratio.
  - A case that shows these variants side by side shows the tax effect. It must not say which action the user should take (D15).

## R05: Premium tax credit (2026)

Household of 2. Poverty line $21,150 (C5-P21, see A1). Benchmark premium $24,000 a year (A3). MAGI is an input (A4).

Steps: % FPL = MAGI ÷ 21,150. Applicable % = initial % + (final % − initial %) × (position in the band). Required contribution = applicable % × MAGI. Credit = benchmark premium − required contribution, not less than zero.

| ID | MAGI | % FPL | Applicable % | Required contribution | Expected credit |
|---|---|---|---|---|---|
| R05-a | 58,162.50 | 275% | 8.44 + (9.96 − 8.44) × 0.5 = 9.20% | 5,350.95 | **$18,649.05** |
| R05-b | 84,600.00 | 400% | 9.96% | 8,426.16 | **$15,573.84** |
| R05-c | 84,601.00 | above 400% | Not eligible | — | **$0** |

- **Parameters:** C5-P17, C5-P18, C5-P19, C5-P21.
- **Notes:**
  - R05-b and R05-c show the cliff: $1 more MAGI removes $15,573.84 of credit. The engine must show this effect. It must not suggest a way to reduce MAGI (D15).
  - With no repayment cap (C5-P19), the full advance credit is repaid if final MAGI is above 400%.
  - See A2 for rounding.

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

## Sources

Opened for this document (values in the category tables):

- IRS Rev. Proc. 2025-32 (2026 inflation adjustments), §4.01, §4.03, §4.14: https://www.irs.gov/pub/irs-drop/rp-25-32.pdf
- IRS Rev. Proc. 2025-25 (2026 applicable percentage table), §3.01 and §3.02: https://www.irs.gov/pub/irs-drop/rp-25-25.pdf
- HHS ASPE 2025 poverty guidelines: https://aspe.hhs.gov/sites/default/files/documents/dd73d4f00d8a819d10b2fdb70d254f7b/detailed-guidelines-2025.pdf
- CMS 2026 Medicare Parts A & B premiums and deductibles fact sheet: https://www.cms.gov/newsroom/fact-sheets/2026-medicare-parts-b-premiums-deductibles
- 26 U.S.C. §86 (Cornell LII): https://www.law.cornell.edu/uscode/text/26/86
- 26 CFR 1.401(a)(9)-9(c), Uniform Lifetime Table (eCFR): https://www.ecfr.gov/current/title-26/chapter-I/subchapter-A/part-1/subject-group-ECFR6f8c3724b50e44d/section-1.401(a)(9)-9
- IRS Pub 915 (base amounts only; the web page was cut off): https://www.irs.gov/publications/p915

Opened but not usable for the needed text: IRS Pub 590-B web page (the 2025 edition loaded in part only; see A5). Not opened: the IRS RMD worksheet PDF (fetch failed).

All arithmetic in this document was checked with a script on November 29, 2026.
