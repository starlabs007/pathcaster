# §7 Features: federal tax (F-X)

> Part of the [PathCaster PRD](../README.md). Scales and entry rules: [07_features/README.md](README.md). Tax runs in stage 5 of the [§9 stage map](../09_calculation_outcomes.md#91-stage-map).

## Summary

| ID | Feature | Tier | R | I | C | Required by | Advice |
|---|---|---|---|---|---|---|---|
| F-X1 | Ordinary brackets, plus stacking of long-term gains and qualified dividends at 0/15/20% | Launch | 1.0 | 2 | 80% | D7, D2 (C) | No |
| F-X2 | Realized gains on taxable withdrawals, from the aggregate basis | Launch | 0.75 | 2 | 80% | D6, D7 | No |
| F-X3 | Standard deduction, the 65+ addition, and the enhanced senior deduction with its phaseout | Launch | 1.0 | 2 | 80% | D7 | No |
| F-X4 | Taxable Social Security | Launch | 1.0 | 2 | 80% | D7 | No |
| F-X5 | AGI, taxable income and separate MAGI measures (credit, IRMAA, senior deduction, NIIT) | Launch | 1.0 | 2 | 80% | D7, A4, A7 | No |
| F-X6 | Roth conversions as a scenario action, with the pro rata rule | Launch | 0.5 | 2 | 80% | n/a | **Yes** |
| F-X7 | Net investment income tax (simple: interest, dividends, gains) | Launch | 0.25 | 1 | 80% | Approval 3a | No |
| F-X8 | Itemized deductions: one total for each year, entered by the user | Launch | 0.25 | 1 | 80% | Approval 3b | No |
| F-X9 | State income tax: a cash-flow amount entered by the user, with a "not modeled" note | Launch | 0.75 | 2 | 80% | D7 | No |
| F-X10 | Full Schedule A | Later | 0.25 | 0.5 | 50% | n/a | No |
| F-X11 | State income tax calculation for each state | Later | 0.75 | 1 | 50% | n/a | No |
| F-X12 | Qualified charitable distributions | Later | 0.1 | 0.5 | 50% | n/a | No |
| F-X13 | Tax-return preparation and tax opinions | Out | 0.5 | 0.5 | 50% | n/a | **Yes** |
| F-X14 | Head of household filing status (brackets, standard deduction and thresholds for each year) | Later | 0.1 | 1 | 50% | n/a | No |
| F-X15 | Married filing separately | Out | 0.1 | 0.5 | 50% | n/a | No |
| F-X16 | Self-employment deductions and plans: QBI deduction, self-employed health insurance deduction, SEP and solo 401(k) contributions | Later | 0.25 | 1 | 50% | n/a | No |
| F-X17 | Payroll tax on wages: Social Security and Medicare tax for each person, and the Additional Medicare tax on wages and self-employment income | Launch | 0.75 | 2 | 80% | Review finding 2 | No |
| F-X18 | Alternative Minimum Tax (AMT), calculated | Later | 0.1 | 1 | 50% | Review 2 P2-04 | No |

Batch approved December 1, 2026. F-X14 and F-X15 added by O-1 (option A, December 1, 2026). F-X16 added by O-2 (option C, December 1, 2026). F-X17 added by review finding 2 (option A, December 1, 2026). F-X18 added by review 2 P2-04 (option A, December 1, 2026).

**Common rule for all tax features:** tax estimates are not tax-return preparation, filing advice or a tax opinion (D7). Each rule uses the parameter version for its tax year (F-P1). Senior deduction parameters C2-P04, C2-P05 and C2-P28 are "Sunset 2028" and must have end dates ([§11](../11_rule_data.md#112-rules-with-high-change-risk)).

## Launch features

<a id="f-x1"></a>
### F-X1 Ordinary brackets and gains stacking

**Basis:** without tax, net cash is materially wrong.
**Links:** D7; D2 (C); C2-P25, C2-P12; cases R01, R02; matrix [Category 2](../08_support_matrix.md#category-2-tax-federal-only).

**Requirements**
- F-X1.1 Ordinary taxable income is taxed by the brackets for the filing status (C2-P25).
- F-X1.2 Long-term gains and qualified dividends stack on top of ordinary income and are taxed at the preferential bands (C2-P12).
- F-X1.3 The tax view and each year detail say "Regular income tax only. The Alternative Minimum Tax (AMT) is not calculated" (F-X18, Later). AMT is a separate tax that is added to the regular tax when it applies ([Instructions for Form 6251](https://www.irs.gov/instructions/i6251), opened December 1, 2026). The app never presents the regular tax plus NIIT and payroll tax as the complete federal tax for every household (review 2 P2-04, option A, approved December 1, 2026).

**Acceptance criteria**
- F-X1.AC1 Cases R01-a, R01-b, R01-c, R02-a and R02-b give their expected tax.
- F-X1.AC2 Every year detail with federal income tax shows the F-X1.3 label.

<a id="f-x2"></a>
### F-X2 Realized gains from the aggregate basis

**Basis:** most users have a taxable account. Without it, the gains tax is wrong.
**Links:** D6; D7; F-H4.4; F-W4.7; Part 2 step order in the reference cases (gain = proceeds × (1 − basis ratio)); case HY2.

**Requirements**
- F-X2.1 A sale from a taxable account realizes a gain of proceeds × (1 − basis ÷ balance), using the account's aggregate basis.
- F-X2.2 The basis falls in the same proportion as the balance. Money added to the account adds the same amount to basis.
- F-X2.3 All gains are long-term at launch. Short-term gains and losses are not modeled; a note says so (F-P6).
- F-X2.4 Interest and dividends (review finding 4, option A, approved December 1, 2026). Each year, the yield (F-W4.7) on each asset class's start-of-year balance in a taxable account, and the whole return of a cash account, are income in that year, even when they stay in the account. Bond yield and cash return are taxable interest (ordinary income, F-X1.1). Stock yield is qualified dividends (preferential bands, F-X1.2); non-qualified dividends are not modeled (note, F-P6). Both are net investment income (F-X7.1) and are in AGI and every MAGI (F-X5). Reinvested amounts add the same amount to basis (F-X2.2).
- F-X2.5 Tax-exempt interest (for example, municipal bonds) is a user-entered yearly amount. It is not in taxable income but is in the MAGI measures that add it (F-X5.2, F-X5.3).

**Acceptance criteria**
- F-X2.AC1 H1 taxable account (basis ratio 60%): proceeds $40,000 realize a $16,000 gain, as in case HY2.
- F-X2.AC2 $2,000 of qualified dividends from F-W4.AC3, reinvested, add $2,000 to taxable income at the preferential rates, to NIIT net investment income and to each MAGI, and add $2,000 to the account's basis.

<a id="f-x3"></a>
### F-X3 Standard deduction, 65+ addition, enhanced senior deduction

**Basis:** cases R01-b, R01-d. The senior deduction ends after 2028 (C2-P04), so rules must have dates.
**Links:** D7; C2-P01–P05, C2-P26, C2-P28; cases R01-b, R01-d; A7.

**Requirements**
- F-X3.1 The engine applies the standard deduction for the filing status (C2-P01, C2-P02) plus the 65+ addition for each eligible person (C2-P26).
- F-X3.2 The enhanced senior deduction applies only in its years (C2-P04), per eligible person, reduced by the phaseout rate on the senior-deduction MAGI above the start (C2-P05, C2-P28), not below $0.
- F-X3.3 The engine uses the larger of the standard deduction and the itemized total (F-X8).

**Acceptance criteria**
- F-X3.AC1 Cases R01-b and R01-d give their expected tax.
- F-X3.AC2 A year after 2028 has no enhanced senior deduction (end date of C2-P04).

<a id="f-x4"></a>
### F-X4 Taxable Social Security

**Basis:** case R03.
**Links:** D7; C2-P17, C2-P27; case R03.

**Requirements**
- F-X4.1 The taxable part of Social Security benefits uses the provisional-income test (C2-P27), up to the maximum share (C2-P17).
- F-X4.2 Benefits are counted by the month paid (A8).

**Acceptance criteria**
- F-X4.AC1 Case R03 gives its expected taxable amount.

<a id="f-x5"></a>
### F-X5 AGI, taxable income and the four MAGI measures

**Basis:** each program uses a different income measure.
**Links:** D7; A4, A7; approval 3a (NIIT MAGI); case R08.

**Requirements**
- F-X5.1 The engine keeps AGI, taxable income and four MAGI measures apart: premium tax credit MAGI, IRMAA MAGI, senior-deduction MAGI, NIIT MAGI.
- F-X5.2 Credit MAGI = AGI + tax-exempt interest + non-taxable Social Security + excluded foreign earned income (A4).
- F-X5.3 IRMAA MAGI = AGI + tax-exempt interest + the other items in 20 CFR 418.1010(b)(6); not non-taxable Social Security (A4).
- F-X5.4 Senior-deduction MAGI = AGI + excluded foreign and possession income; not tax-exempt interest (A7).
- F-X5.5 NIIT MAGI = AGI + foreign earned income exclusion adjustments (3a).
- F-X5.6 The IRMAA MAGI of year N is stored for use in year N+2 (F-M7).
- F-X5.7 Foreign, U.S. territory and savings-bond tuition items, and dependents who must file, are not supported and show a warning (A4, F-P6).

**Acceptance criteria**
- F-X5.AC1 Case R08 gives both expected MAGI values and the expected credit.

<a id="f-x6"></a>
### F-X6 Roth conversion scenario with the pro rata rule

**Basis:** users with large pre-tax balances test this often. Without pro rata, tax is wrong. The user enters the amount; a "bracket room" suggestion is F-G4 (Later) under D15.
**Links:** C2-P23, C4-P06; case R04, HY3; [§12](../12_advice_boundary.md); PR #24 (pro rata rule research); F-S12; [IRS Pub 590-A](https://www.irs.gov/publications/p590a), "Required distributions" under conversions (opened December 1, 2026).

**Requirements**
- F-X6.1 A Roth conversion is a scenario action (F-T9) with a year, a source account and an amount that the user enters.
- F-X6.2 The taxable part uses the pro rata rule: nontaxable share = IRA basis ÷ (December 31 value of all the person's traditional, SEP and SIMPLE IRAs + distributions + conversions in the year) (C2-P23). Remaining basis carries to the next year.
- F-X6.3 Each conversion starts its own 5-year clock (C4-P06, used by F-S8).
- F-X6.4 The app shows the conversion's effect on tax, credit, IRMAA and outcomes. It never says a conversion amount is "best" or suggests an amount (D15; F-G4).
- F-X6.5 In a year with an RMD from the source account (F-S12), the RMD is never part of the conversion: "You can't convert amounts that must be distributed" under the RMD rules (IRS Pub 590-A). The engine pays the RMD as a distribution and adds the conversion on top of it. The year detail shows the RMD and the conversion as separate lines, with a note that the RMD cannot be converted.

- F-X6.6 The same pool rule applies to every distribution from a traditional IRA, not only to a conversion (Form 8606, lines 6 to 10). In a year with both, one nontaxable share applies to the distributions and the conversions together. The basis is the person's Traditional IRA basis (F-H4.10) (review 2 P1-03).

**Acceptance criteria**
- F-X6.AC1 Cases R04-a, R04-b, R04-e and HY3 give their expected results.
- F-X6.AC2 An owner with a $20,000 IRA RMD enters a $50,000 conversion in the same year: the year shows a $20,000 RMD (cash), a $50,000 conversion, $70,000 of taxable income from the IRA, and the note.

<a id="f-x7"></a>
### F-X7 Net investment income tax (simple)

**Basis:** only high-MAGI years (C2-P11; thresholds not indexed, so more households reach them over time).
**Links:** Approval 3a; C2-P10, C2-P11; case R11.

**Requirements**
- F-X7.1 Net investment income = interest + dividends + realized gains. No expense allocation.
- F-X7.2 NIIT = rate (C2-P10) × the lesser of net investment income and NIIT MAGI above the threshold (C2-P11).
- F-X7.3 Rental and passive income are out of scope and show a warning (F-P6).

**Acceptance criteria**
- F-X7.AC1 Case R11 gives its expected NIIT.

<a id="f-x8"></a>
### F-X8 Itemized deductions, user-entered total

**Basis:** most users take the standard deduction: for tax year 2022, 88.6% of returns claimed a standard deduction and 9.5% itemized ([IRS SOI, Individual Income Tax Returns, Preliminary Data, Tax Year 2022](https://www.irs.gov/pub/irs-soi/soi-a-inpre-id2401.pdf), opened December 2, 2026; preliminary data). Reach for PathCaster users is a guess.
**Links:** Approval 3b; IRS Topic 501 (opened November 30, 2026).

**Requirements**
- F-X8.1 The user can enter one itemized-deduction total (Schedule A total) for each year.
- F-X8.2 The engine uses the larger of that total and the standard deduction (F-X3.3).
- F-X8.3 The total does not change with income. A note says so (for example, the medical floor is not recalculated).

**Acceptance criteria**
- F-X8.AC1 An itemized total above the standard deduction lowers taxable income by the difference.

<a id="f-x9"></a>
### F-X9 State income tax as a user-entered amount

**Basis:** most states tax income: in 2026, 41 states tax wage and salary income ([Tax Foundation, State Individual Income Tax Rates and Brackets, 2026](https://taxfoundation.org/data/all/state/state-income-tax-rates-2026/), rates as of February 11, 2026, opened December 2, 2026; a secondary source that compiles state laws). A tax of zero would make spending too low.
**Links:** D7.

**Requirements**
- F-X9.1 The user can enter a state-tax cash amount for each year.
- F-X9.2 The app shows "state income tax is not modeled" wherever tax is shown (D7).
- F-X9.3 If the user enters nothing, the year shows "state tax not entered", not $0 without a note (F-P5).

**Acceptance criteria**
- F-X9.AC1 A $3,000 state-tax entry raises that year's cash out by $3,000 and does not change federal tax.

<a id="f-x17"></a>
### F-X17 Payroll tax on wages

**Basis:** most users work for some years of the horizon. Without payroll tax, cash in work years is too high (review finding 2, option A, approved December 1, 2026). Social Security coverage input F-X17.6 approved December 2, 2026 (#47).
**Links:** C2-P33, C2-P34, C2-P35, C6-P05, C2-P30; F-I1, F-I2, F-S1; cases R14-a, R14-b, R14-c, R14-d, HY1; [IRS Pub 963](https://www.irs.gov/pub/irs-pdf/p963.pdf) and [SSA, State and Local Government Employers FAQ](https://www.ssa.gov/slge/faqs.htm) (F-X17.6; opened December 2, 2026); [IRS Topic 751](https://www.irs.gov/taxtopics/tc751), [Topic 560](https://www.irs.gov/taxtopics/tc560) and [Topic 424](https://www.irs.gov/taxtopics/tc424) (opened December 1, 2026).

**Requirements**
- F-X17.1 For each person and year, Social Security tax = C2-P33 × wages up to the wage base (C6-P05), and Medicare tax = C2-P34 × all wages.
- F-X17.2 Wages for payroll tax are the wages before pre-tax plan deferrals: a pre-tax 401(k), 403(b) or 457(b) deferral lowers wages for income tax (F-S1.3) but not for payroll tax. Sources: 401(k), [IRS Topic 424](https://www.irs.gov/taxtopics/tc424); 403(b), [IRS Pub 571](https://www.irs.gov/publications/p571) ("Generally, employees must pay social security tax and Medicare tax on their contributions to a 403(b) plan, including those made under a salary reduction agreement", opened December 2, 2026). 457(b): not yet verified from an opened source (the IRS 457(b) page does not say; check 26 U.S.C. §3121(v) at gate G-2). Pre-tax health premiums through an employer are not modeled; a note says so.
- F-X17.3 The engine applies the wage base once for each person, as if all of that person's wages came from one employer.
- F-X17.4 Additional Medicare tax for the return (C2-P35): the rate × the household's Medicare wages above the threshold for the filing status; then the rate × self-employment income (net earnings × C2-P30, F-I2.3) above the threshold less the Medicare wages (not below zero).
- F-X17.5 Payroll tax is a cash cost in its year (4c) and shows in the year detail (F-E3) as its own line, apart from income tax and self-employment tax. Employer withholding of the Additional Medicare tax is a payment, not a second cost (D12).
- F-X17.6 Social Security coverage of a job (#47). Each job with wages (F-I1, F-I2) has the input "covered by Social Security: yes / no". The default is "yes", labeled "assumed". Some state and local government jobs are not covered: from July 2, 1991, these employees are covered "unless they are (1) members of a qualifying public retirement system, or (2) covered under a Section 218 Agreement" (IRS Pub 963). With "no", that job's wages have no Social Security tax and do not count toward the wage base (F-X17.3) or the self-employment wage base (F-I2.3). Medicare tax (C2-P34) still applies: "Medicare is mandatory for public employees hired or rehired after March 31, 1986" (IRS Pub 963). A person hired before April 1, 1986 who may also be exempt from Medicare is not modeled; an F-P6 warning shows when the user marks "no". The input does not change Social Security benefits, which come from SSA statements (F-I5), or the earnings test (F-I5.6).

**Acceptance criteria**
- F-X17.AC1 Cases R14-a, R14-b and R14-c give their expected payroll tax and Additional Medicare tax.
- F-X17.AC2 In case HY1, the calculated payroll tax of B equals the input payroll deduction of the case.
- F-X17.AC3 Case R14-d (a job not covered by Social Security) gives its expected payroll tax.

## Later and Out features

| Feature | At launch in its place | What the user sees | Reconsider when |
|---|---|---|---|
| [F-X10](#summary) Full Schedule A | User-entered total (F-X8) | Note: total does not change with income | Itemizers are a large share in research, or medical-floor years matter in tests |
| [F-X11](#summary) State income tax for each state | User-entered amount (F-X9) | "State income tax is not modeled" | Validation justifies state scope (D7, Q47) |
| [F-X12](#summary) Qualified charitable distributions | None (age C2-P13 applies to few users) | Education text | Users 70½+ who give are a large share in research |
| [F-X13](#summary) Tax-return preparation and tax opinions | Estimates only | "Estimate, not tax preparation or advice" (D7) | Never at launch (D7, D15) |
| [F-X14](#summary) Head of household | Single and married filing jointly only (F-H1.5) | Unsupported-case warning (F-P6) | Single parents or caregivers who support a parent are a large share in research. Needs head-of-household rule data (brackets are not in C2-P25 yet) and a filing status for each year, because the status can end when a dependent leaves |
| [F-X15](#summary) Married filing separately | Married filing jointly only | Unsupported-case warning (F-P6) | Research shows a user need. IRS: "You will generally pay more combined tax on separate returns than you would on a joint return"; many special rules apply ([IRS Pub 501](https://www.irs.gov/publications/p501), Married Filing Separately, opened December 2, 2026) |
| [F-X16](#summary) Self-employment deductions and plans | Self-employment tax and the half deduction (F-I2.3, F-I2.4) | Warning: these deductions and plans are not modeled, so tax can be too high | Self-employed users are a large share in research. The health insurance deduction interacts with the premium tax credit (F-M) |
| [F-X18](#summary) Alternative Minimum Tax | Regular tax only | "Regular income tax only. AMT is not calculated" (F-X1.3) | Research or tests show users with AMT items (for example incentive stock options, private activity bond interest) or income near the AMT exemption phase-out (Form 6251) |
