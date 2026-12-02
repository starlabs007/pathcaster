# §8 Support matrix

> Part of the [PathCaster PRD](README.md). This file shows, for each planning item, whether the launch engine calculates it, takes it as a user entry, explains it only, or leaves it for later or out. D17 approval 3 (November 30, 2026), with flagged rows 3a–3e. Requirements are in the features named in the last column ([§7](07_features/README.md)).

Base: synthesis §5.2; decisions D3, D6–D10, D13, D15; the A1–A12 closures (November 30, 2026); follow-up 7a (December 1, 2026).

## Support levels

| Code | Meaning |
|---|---|
| **C** | Calculated by the engine from inputs and effective-dated rules |
| **U** | User-entered value; the engine uses it and labels it "user-entered" |
| **U → C** | The user enters rates or amounts; the engine projects them |
| **E** | Education only: explained, with sources; not calculated |
| **L** | Later: not in the first release; a scored Later feature in §7 |
| **O** | Out: excluded by a decision (D13, D15) or not planned |

Every L and O row gets the unsupported-case warning when the user's facts touch it ([F-P6](07_features/rules_transparency.md#f-p6)).

**How to change this file:** change one row when a feature's support level changes, in the same commit as the feature change. Do not add requirements here.

## Household and accounts

| Item | Level | Notes / source | Feature |
|---|---|---|---|
| Individual or 2 adults; birth dates; work-exit dates | C | D3 | F-H1 |
| Dependents | U | Only for tax-family size and household income (D3; A9) | F-H5 |
| Facts profile shared by all timelines | C | Approval 2b | F-H3 |
| Cash; taxable brokerage with aggregate basis | C | D6. Can be joint | F-H4, F-X2 |
| Traditional IRA; SEP IRA; SIMPLE IRA; Roth IRA | C | SEP and SIMPLE IRAs follow the Traditional IRA rules (review 2 P1-03, option A, December 1, 2026); contributions to them not modeled (F-X16); SIMPLE 2-year rule: warning only. D6. One owner only: an IRA is "for the exclusive benefit of an individual or his beneficiaries" (26 U.S.C. §408(a)) | F-H4 |
| 401(k) / 403(b) and governmental 457(b), pre-tax and designated Roth | C | D6. One owner. Designated Roth withdrawals: qualified test and pro rata (review 2 P1-01, option A, December 1, 2026; R15); rollover to a Roth IRA not modeled | F-H4, F-S8 |
| Governmental 457(b) | C | D6; A12. Rolled-in amounts: not tracked at launch, warning shown; separate tracking is L (7a) | F-H4, F-S7, F-S16 |
| HSA, kept apart from general spending | C | D6; 3c | F-H4, F-M9 |
| Pensions and annuities as income streams from administrator quotes | U | D9 | F-I10 |
| Account aggregation, holdings, credentials | O | D6, D14 | F-H6 |

## Category 1: Accumulation

| Item | Level | Notes / source | Feature |
|---|---|---|---|
| Contributions and employer match by year | U → C | User enters rates; engine projects | F-S1 |
| Traditional vs Roth contribution scenario | C | As a user-made scenario, no "best" (D15) | F-S2 |
| Contribution limit check (warning) | C | Uses C1 parameters | F-S3 |
| Backdoor / mega-backdoor workflows | L | Synthesis §5.2 exclusion | F-S4 |

## Category 2: Tax (federal only)

| Item | Level | Notes / source | Feature |
|---|---|---|---|
| Ordinary brackets, long-term gains 0/15/20 stacking | C | R01, R02 | F-X1 |
| Realized gains from aggregate basis | C | D6 | F-X2 |
| Interest and qualified dividends from user-entered yields; cash return is interest | C | Review finding 4, option A (December 1, 2026); blank yield = 0, labeled | F-W4, F-X2 |
| Tax-exempt interest | U | Yearly amount; used in MAGIs (A4) | F-X2, F-X5 |
| Standard deduction, 65+ addition, enhanced senior deduction with phaseout | C | R01-b, R01-d; C2-P28 | F-X3 |
| Taxable Social Security | C | R03 | F-X4 |
| AGI, taxable income and four MAGI measures (credit, IRMAA, senior deduction, NIIT) | C | A4, A7, 3a; R08 | F-X5 |
| Roth conversions with pro rata rule | C | R04 | F-X6 |
| Net investment income tax | C | 3a: NII = interest + dividends + realized gains; rental and passive income out (warning); R11 | F-X7 |
| Payroll tax on wages: Social Security, Medicare and Additional Medicare tax | C | Review finding 2, option A (December 1, 2026); C2-P33 to C2-P35; R14. Job covered by Social Security: user input, default yes (#47, December 2, 2026) | F-X17 |
| Alternative Minimum Tax (AMT) | L | Review 2 P2-04, option A (December 1, 2026); launch label "AMT is not calculated" (F-X1.3) | F-X18 |
| Itemized deductions | U | 3b: one Schedule A total per year; engine takes the larger. Full Schedule A is L | F-X8, F-X10 |
| State income tax | U | Cash-flow amount only (D7) | F-X9, F-X11 |
| Qualified charitable distributions | L | | F-X12 |
| Tax return preparation, tax opinions | O | D7, D15 | F-X13 |

## Category 3: Timing

| Item | Level | Notes / source | Feature |
|---|---|---|---|
| Work-exit year per adult; phased / part-time income | U → C | D2 journey A | F-I1, F-I2 |
| Transition-year months derived from dates, with override | C | A8; R09 | F-I3 |
| One-time income and expense events | U | Synthesis §5.2 | F-I4 |
| Employer plan or severance interpretation | O | Synthesis §5.2 | F-I13 |

## Category 4: Early access

| Item | Level | Notes / source | Feature |
|---|---|---|---|
| Additional tax before 59½ | C | A12; R10 | F-S5 |
| Rule of 55 (user confirms separation and plan) | C | A12 | F-S6 |
| Governmental 457(b) exception | C | A12. Rolled-in amounts not tracked at launch (warning); tracking is L (7a) | F-S7, F-S16 |
| Roth ordering and both 5-year clocks | C | A11; R10 | F-S8 |
| Other exceptions | U | User marks "exception applies" | F-S9 |
| Rollover warnings | C | D6 | F-S10 |
| Plan of a current employer, at any age: not available unless the user marks "allows in-service withdrawals" | C | Review finding 7, option A (December 1, 2026); review 2 P1-02, option B (December 1, 2026): also from 59½; hardship withdrawals and loans not modeled | F-W3, F-H4 |
| SEPP / 72(t) | L | A12; synthesis §5.2 | F-S11 |

## Category 5: Healthcare

| Item | Level | Notes / source | Feature |
|---|---|---|---|
| Coverage timeline per person (employer, COBRA, Marketplace, Medicare) | C | D8 | F-M1 |
| Premiums and cost sharing | U | D8 | F-M2 |
| Health-cost growth (premiums, cost sharing, future Part B and IRMAA amounts) | U | Review finding 5 (December 1, 2026): reference-panel input, C5-P23, C5-P24; blank = inflation, labeled | F-M13 |
| Premium tax credit (Form 8962 method) | C | Only with all inputs (D8); A1, A2, A4, A9 | F-M3 |
| Benchmark premium (SLCSP) | U | A3; CMS data source is L | F-M4, F-M5 |
| Offer of affordable, minimum-value employer coverage (credit eligibility) | U | Review finding 3, option A (December 1, 2026): yes / no / unknown; affordability calculation is L | F-M3, F-M12 |
| Credit months end by Medicare status: enrolled; premium-free Part A and not enrolled (fourth-month rule); no premium-free Part A and not enrolled (no cutoff), with warning | C | A9; review 2 P2-01, option A (December 1, 2026) | F-M3, F-M6 |
| Medicare before 65 (disability, ESRD) | E | Review 2 P2-01: user enters the coverage; eligibility dates and enrollment rules not calculated; F-P6 warning | F-M6 |
| Medicare start months | C | A8; C5-P22 | F-M6 |
| Part B premium and IRMAA (2-year lookback) | C | R06, HY4 | F-M7 |
| Part D / Medigap / Medicare Advantage premiums | U | D8 | F-M2 |
| Deadline warnings | C | D8 | F-M8 |
| HSA withdrawals for medical costs | U | 3c: user sets the yearly qualified draw (tax-free); non-qualified draw separate; premium rules as E | F-M9 |
| Plan selection, enrollment, Medicaid / state programs | O | D8, D15 | F-M10, F-M11 |

## Category 6: Guaranteed income

| Item | Level | Notes / source | Feature |
|---|---|---|---|
| Worker benefit from SSA statement amounts at chosen claim ages | U → C | D9; month rules A8 | F-I5 |
| Claim-age comparison (only with dated SSA amounts) | C | D9; no "best" (D15) | F-I6 |
| COLA assumption | U | Follows inflation unless changed (8b) | F-I7 |
| Earnings test withholding before FRA, with the grace-year monthly rule | C | Review finding 1, option B (December 1, 2026); grace year per review 2 P2-02; C6-P06, C6-P07, C6-P23; R13. A second grace year is not modeled | F-I5 |
| Benefit increase at FRA for months withheld | U | User enters the new SSA amount; warning shown; calculation is L | F-I5, F-I15 |
| Spousal benefit (current spouse) | U | 3d: user-entered amount and start month; warning when likely; calculation is L | F-I8, F-I9 |
| Survivor, divorced-spouse benefits; PIA formula | O | D9, D13 | F-I11 |
| Live annuity quotes, product ranking | O | D9, D15 | F-I12 |

## Category 7: Withdrawals and portfolio

| Item | Level | Notes / source | Feature |
|---|---|---|---|
| Essential and desired spending | U → C | D12 | F-W1 |
| Fixed-real and %-of-balance withdrawal methods | C | D10 | F-W2 |
| User-selected account order | C | D10; no auto-optimization | F-W3, F-W8 |
| RMDs, original owner, IRAs aggregated, plans per plan | C | R07, A10 | F-S12 |
| First RMD delay option | C | A5; R07-d | F-S13 |
| 401(k) "still working" RMD delay | L | A10; user-entered RMD meanwhile | F-S14 |
| Inherited accounts | O | D10 | F-S15 |
| Return, inflation and fee assumptions, broad asset classes | U | D15; starting values by item 8b | F-W4, F-W10 |
| Named stress cases (deterministic) | C | D12 | F-W5 |
| Monte Carlo, historical backtest, guardrails | L | D12; Q29 | F-W6, F-W7 |
| Personal allocation, security selection | O | D15 | F-W9 |

## Category 8: Risk and legacy

| Item | Level | Notes / source | Feature |
|---|---|---|---|
| Readiness / beneficiary checklist | L | 3e | F-L1 |
| Survivor, longevity and care scenarios | O | D13 | F-L2, F-L3 |
| Estate tax, legal documents, insurance products | O | D15 | F-L4 |

## Test data fix (approved with this matrix)

Test household H1 listed a "joint" Roth IRA ($80,000). Fixed: A's Roth IRA $40,000 and B's Roth IRA $40,000. No case result changes (commit fd2816e).
