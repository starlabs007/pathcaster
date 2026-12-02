# §7 Features: work timing and guaranteed income (F-I)

> Part of the [PathCaster PRD](../README.md). Scales and entry rules: [07_features/README.md](README.md).

## Summary

| ID | Feature | Tier | R | I | C | Required by | Advice |
|---|---|---|---|---|---|---|---|
| F-I1 | Work-exit year for each adult; compare work-exit choices | Launch | 1.0 | 3 | 80% | D2 (A), D3 | No |
| F-I2 | Phased, part-time or consulting income by year | Launch | 0.5 | 2 | 80% | D2 (A) | No |
| F-I3 | Months in the transition year come from dates, with an override | Launch | 0.75 | 2 | 80% | A8 | No |
| F-I4 | One-time income or expense events by year (for example severance, a car, a home sale) | Launch | 0.5 | 1 | 80% | n/a | No |
| F-I5 | Social Security worker benefit from SSA statement amounts at a chosen claim age, with month rules and the earnings test (withholding before FRA) | Launch | 1.0 | 3 | 80% | D9, A8, Approval 1 | No |
| F-I6 | Claim-age comparison, only with dated SSA amounts; never shows a "best" age | Launch | 0.75 | 1 | 80% | D9, D15 | **Yes** |
| F-I7 | Social Security COLA assumption, entered by the user | Launch | 1.0 | 1 | 80% | Support matrix §8 | No |
| F-I8 | Spousal benefit: the user enters the amount and start month; a warning shows when the benefit is likely | Launch | 0.25 | 2 | 80% | Approval 3d | No |
| F-I9 | Spousal benefit calculation | Later | 0.25 | 1 | 50% | n/a | No |
| F-I10 | Pensions and annuities as income streams, from administrator quotes | Launch | 0.25 | 2 | 80% | D9, D6 | No |
| F-I11 | Survivor and divorced-spouse benefits; PIA formula from the earnings record | Out | 0.5 | 1 | 50% | n/a | No |
| F-I12 | Live annuity quotes and product ranking | Out | 0.1 | 0.5 | 50% | n/a | **Yes** |
| F-I13 | Interpretation of employer plans or severance terms | Out | 0.25 | 0.5 | 50% | n/a | No |
| F-I14 | Tax-free part of a pension or annuity calculated by the Simplified Method or the General Rule | Later | 0.1 | 1 | 50% | n/a | No |
| F-I15 | Benefit increase at FRA for months withheld under the earnings test, calculated | Later | 0.25 | 0.5 | 50% | n/a | No |

Batch approved November 30, 2026 (F-I4 Reach changed to 0.5). F-I14 added by O-3 (option B, December 1, 2026). Earnings test (F-I5.5–F-I5.10) and F-I15 added by review finding 1 (option B, December 1, 2026).

## Launch features

<a id="f-i1"></a>
### F-I1 Work-exit year and work-exit compare

**Basis:** journey A is "done" when the user compares 2 or more exit choices.
**Links:** D2 (A); D3; synthesis §4 ("Work exit" seam); case HY1; matrix [Category 3](../08_support_matrix.md#category-3-timing).

**Requirements**
- F-I1.1 Each adult has their own work-exit date (F-H1).
- F-I1.2 Wages stop at the exit date. Contributions from wages stop with them (F-S1).
- F-I1.3 The user compares work-exit choices by making a fork for each choice and comparing them (F-T2, F-T5).

**Acceptance criteria**
- F-I1.AC1 Two forks that differ only in one adult's exit year show the change in wages, tax and outcomes from that year (journey A).

<a id="f-i2"></a>
### F-I2 Phased, part-time or consulting income

**Basis:** many FIRE and pre-retiree users plan some work after they leave a full-time job.
**Links:** D2 (A); synthesis §5.2 (Category 3).

**Requirements**
- F-I2.1 For each adult, the user can enter earned income by year after the full-time exit.
- F-I2.2 The user marks each amount as wages or as self-employment income. For self-employment, the user enters net earnings: income after business costs (O-2, option C, approved December 1, 2026).
- F-I2.3 For each adult and year, the engine calculates self-employment tax as Schedule SE does: net earnings × C2-P30; no tax if that result is below C2-P31; the Social Security part (C2-P29) applies only up to the wage base (C6-P05) minus that adult's Social Security wages in the same year (wages from jobs covered by Social Security, F-X17.6); the Medicare part (C2-P29) applies to all of it.
- F-I2.4 Self-employment tax is a cash cost in its year and shows as its own line in the year detail (F-E3). Half of it is an adjustment that reduces AGI (C2-P32), so every MAGI measure (F-X5) uses the lower AGI.
- F-I2.5 Not modeled at launch (F-P6 warning; F-X16, Later): the QBI deduction, the self-employed health insurance deduction, SEP and solo 401(k) contributions, and net business losses. The Additional Medicare tax on self-employment income is calculated with the wages (F-X17.4). The engine does not recalculate the Social Security benefit amounts from extra earnings; they come from SSA statements (F-I5). Earnings before full retirement age can cause benefits to be withheld (earnings test, F-I5.5).

**Acceptance criteria**
- F-I2.AC1 Part-time wages of $20,000 in a year raise that year's AGI by $20,000.
- F-I2.AC2 Cases R12-a (self-employment only), R12-b (wages and self-employment in the same year) and R12-c (below the minimum) give their expected results.

<a id="f-i3"></a>
### F-I3 Transition-year months from dates

**Basis:** without it, wages and coverage in the exit year are wrong.
**Links:** A8; C5-P22; C6-P22; case R09; D5.

**Requirements**
- F-I3.1 In a year with a date event (work exit, coverage change, benefit start, Medicare start), the engine derives the months from the dates: wage months, coverage months, benefit months.
- F-I3.2 The user can override the derived months, and the override is labeled.

**Acceptance criteria**
- F-I3.AC1 Cases R09-a and R09-b give their expected month counts.

<a id="f-i4"></a>
### F-I4 One-time income or expense events

**Basis:** synthesis §5.2 (transition-year cash flows); event catalog §4.1.
**Links:** synthesis §4.1, §5.2.

**Requirements**
- F-I4.1 The user can add a one-time income or expense in a year, with a name, an amount and a tax type (for example wages for severance, none for a car purchase).
- F-I4.2 Tax types offered are only those the engine supports. A home sale is a cash event only; gain exclusion is not modeled and the input says so (F-P6).

**Acceptance criteria**
- F-I4.AC1 A $30,000 severance event marked as wages raises that year's wages and tax; a $30,000 car event raises only that year's spending.

<a id="f-i5"></a>
### F-I5 Social Security worker benefit

**Basis:** almost all users get Social Security. Journey C needs the income.
**Links:** D9; A8; Approval 1; C6-P01, C6-P02, C6-P03, C6-P06, C6-P07, C6-P22, C6-P23; cases R03 (taxation, F-X4), R13 (earnings test); matrix [Category 6](../08_support_matrix.md#category-6-guaranteed-income); [SSA, Receiving benefits while working](https://www.ssa.gov/benefits/retirement/planner/whileworking.html) and [Special earnings limit rule](https://www.ssa.gov/benefits/retirement/planner/rule.html) (opened December 1, 2026).

**Requirements**
- F-I5.1 The user enters the monthly amount from an SSA statement or official estimator for a chosen claim age, with the estimate date and the future-earnings assumption (D9).
- F-I5.2 The engine applies the month rules in C6-P22: the age is attained the day before the birthday, and each benefit is paid the month after it is due.
- F-I5.3 The engine does not calculate the benefit from the earnings record (D9; F-I11).
- F-I5.4 Benefit amounts grow each year by the COLA assumption (F-I7).
- F-I5.5 Earnings test (review finding 1, option B, approved December 1, 2026). In a year in which a person gets retirement benefits for a month before their full retirement age (FRA, C6-P02) and has earnings, the engine withholds benefits: if under FRA all year, by the ratio and above the limit in C6-P06; in the year FRA is reached, by the ratio and above the limit in C6-P07, counting only earnings in the months before the FRA month. From the FRA month, nothing is withheld.
- F-I5.6 Earnings for the test are wages (F-I1, F-I2) and net self-employment earnings (F-I2.2) of that person, for the whole calendar year, also before the benefit starts. Pensions, annuities, account withdrawals and investment income do not count.
- F-I5.7 Grace-year monthly rule (C6-P23; review 2 P2-02). A non-service month is a month in which the person's earnings are at or below the monthly limit and the person does no substantial services in self-employment. The grace year is the first year with benefits that has at least one non-service month before the FRA month ([SSA Handbook 1807](https://www.ssa.gov/OP_Home/handbook/handbook.18/handbook-1807.html), opened December 1, 2026). It can be later than the first year with benefits, for example when the person claims while still working and retires in a later year. In the grace year, a full benefit is paid for each non-service month; withholding by F-I5.5 applies only to the other months of that year, up to their benefits. Months come from the dates (F-I3): a year's wages are spread evenly over its wage months. A month with self-employment earnings counts as substantial services unless the user marks it otherwise (labeled "user-entered"). A second grace year (after a break in entitlement or a change of benefit type, Handbook 1807.3) is not modeled.
- F-I5.8 The engine withholds an annual dollar amount in the same year, not up to the benefit paid in that year. (SSA holds back whole monthly payments, so the real timing can differ by a few months; the year detail says so.) Withheld benefits are not cash and are not benefits received for tax (F-X4) or credit MAGI (F-X5). The year detail shows "withheld under the earnings test" as its own line.
- F-I5.9 The engine does not calculate the increase at FRA for withheld months (F-I15, Later). In each year from the FRA month after a year with withholding, a warning says that SSA raises the benefit at FRA for the months withheld, and that the user can enter the new amount from SSA. An entered amount replaces the old one from that month and is labeled "user-entered".
- F-I5.10 The same test applies to a spousal benefit (F-I8) for the spouse's own earnings. Other effects of earnings on a spousal benefit are not modeled; a warning shows when the worker has withholding and a spousal benefit is entered (F-P6).

**Acceptance criteria**
- F-I5.AC1 A claim in the month of the 67th birthday gives the first payment in the month after, and the first-year total equals the number of paid months times the amount.
- F-I5.AC2 Cases R13-a (under FRA all year), R13-b (year FRA is reached), R13-c (grace year = first year with benefits) and R13-d (grace year later than the first year with benefits) give their expected withholding and benefits paid.
- F-I5.AC3 The year after a year with withholding, once the person reaches FRA, shows the F-I5.9 warning until the user enters a new amount or dismisses it.

<a id="f-i6"></a>
### F-I6 Claim-age comparison

**Basis:** users often ask "when should I claim". The app compares and does not tell the user what to do.
**Links:** D9; D15; [§12](../12_advice_boundary.md); walkthrough advice flags ("best time to claim").

**Requirements**
- F-I6.1 The comparison is offered only when the user has entered dated SSA amounts for each claim age compared (D9).
- F-I6.2 Each claim age is a fork (F-T2); the compare view shows the deltas (F-T5).
- F-I6.3 The app never labels a claim age "best", "optimal" or "recommended" (D15).

**Acceptance criteria**
- F-I6.AC1 With amounts for ages 62 and 70 only, the app offers to compare 62 and 70, and does not offer 67.
- F-I6.AC2 No screen text in the comparison contains "best", "optimal" or "recommended" for a claim age.

<a id="f-i7"></a>
### F-I7 Social Security COLA assumption

**Basis:** changes income in later years. Starting value rule set by item 8b.
**Links:** support matrix §8; item 8b (F-W4); C6-P04 (recent actual COLA, for reference).

**Requirements**
- F-I7.1 The COLA rate is a timeline assumption.
- F-I7.2 It follows the timeline's inflation value unless the user changes it (item 8b).
- F-I7.3 A COLA different from inflation is labeled "user-entered".

**Acceptance criteria**
- F-I7.AC1 With inflation 2.4% and no COLA edit, the benefit grows 2.4% each year; after a COLA edit to 2.0%, it grows 2.0% and the label shows.

<a id="f-i8"></a>
### F-I8 Spousal benefit, user-entered

**Basis:** couples where one spouse has low earnings.
**Links:** Approval 3d; D9; C6-P10; Q18.

**Requirements**
- F-I8.1 The user can enter a spousal benefit amount and start month for the current spouse.
- F-I8.2 The engine applies the month rules (F-I5.2) and the earnings test (F-I5.10), and taxes it like other benefits (F-X4).
- F-I8.3 A warning shows when one spouse's own full-retirement-age (FRA) amount is less than half of the other spouse's FRA amount, because a spousal benefit is then likely (C6-P10). The spousal benefit is up to half of the worker's FRA amount ([SSA, Family benefits](https://www.ssa.gov/family/amount), opened December 1, 2026), so the test uses FRA amounts from the SSA statements, not the amount at the claim age the user picked. If an FRA amount is not entered for both spouses, the year shows "spousal check not done: FRA amount not entered" (F-P5).
- F-I8.4 The engine does not calculate the spousal amount (F-I9).

**Acceptance criteria**
- F-I8.AC1 Spouse A FRA amount $3,000, spouse B FRA amount $1,200: the warning shows. With B's FRA amount at $1,600, it does not show.
- F-I8.AC2 B entered only an age-62 amount: no warning, and the year shows "spousal check not done: FRA amount not entered".

<a id="f-i10"></a>
### F-I10 Pensions and annuities as income streams

**Basis:** few private-sector workers have a pension; more public workers do. In March 2026, 14% of private industry workers and 86% of state and local government workers had access to a defined benefit plan ([BLS, Employee Benefits in the United States, March 2026](https://www.bls.gov/news.release/archives/ebs2_09252026.htm), released September 25, 2026, opened December 2, 2026). Reach for PathCaster users is a guess.
**Links:** D9; D6.

**Requirements**
- F-I10.1 The user enters each pension or annuity from the administrator quote: start date, gross payment, survivor form and percentage, COLA assumption and quote date (D9).
- F-I10.2 The engine treats it as an income stream, not a balance (D6). The survivor form is stored but not projected (D13).
- F-I10.3 The engine does not calculate pension amounts from a formula (D9).
- F-I10.4 Tax-free part (O-3, option B, approved December 1, 2026): the user can enter the tax-free dollar amount of each monthly payment (from the payer or an earlier tax return) and the after-tax cost that is not yet recovered. With no entry, the whole payment is taxable and labeled "fully taxable: no cost entered".
- F-I10.5 The tax-free amount stays the same when the payment changes, so a COLA increase is fully taxable. The engine stops the tax-free part when the total excluded reaches the cost entered ([IRS Topic 411](https://www.irs.gov/taxtopics/tc411)).
- F-I10.6 Not modeled at launch: the calculation of the tax-free amount (F-I14, Later), and the deduction for cost not recovered at the annuitant's death (survivor scope, D13).

**Acceptance criteria**
- F-I10.AC1 A pension of $2,000 a month from July adds $12,000 gross in its first year.
- F-I10.AC2 The same pension with a tax-free amount of $100 a month and $900 of cost not recovered: year 1 taxable $11,400 (cost left $300); year 2, with a COLA that raises the payment to $2,040, taxable $24,180 ($300 tax-free); year 3 fully taxable.

## Later and Out features

| Feature | At launch in its place | What the user sees | Reconsider when |
|---|---|---|---|
| [F-I9](#summary) Spousal benefit calculation | User-entered amount and warning (F-I8) | Amount labeled "user-entered" | Current SSA spousal rules (own benefit plus excess; deemed filing, C6-P11) are verified from opened sources |
| [F-I11](#summary) Survivor and divorced-spouse benefits; PIA formula | User-entered amounts (F-I5) | Education text; no survivor projection | D13 is revisited; D9 scope decision |
| [F-I12](#summary) Live annuity quotes and product ranking | User-entered quote (F-I10) | No quotes, no ranking | Never without D19 legal review (D15: no product recommendations) |
| [F-I13](#summary) Interpretation of employer plans or severance | User enters the result (F-I4) | Note: "the app does not read plan documents" | A later scope decision (synthesis §5.2) |
| [F-I14](#summary) Tax-free part of a pension or annuity, calculated | User-entered tax-free amount and cost (F-I10.4) | Label "fully taxable: no cost entered" when empty | Pension users are a large share in research, and the Simplified Method tables (IRS Pub 575) and General Rule tables (IRS Pub 939) are verified from opened sources |
| [F-I15](#summary) Benefit increase at FRA for months withheld | Warning and a user-entered new amount (F-I5.9) | "SSA raises the benefit at FRA for months withheld: enter the new amount" | The benefit formula is in scope (D9), or tests show the user-entered amount is often missing |
