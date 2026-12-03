# §7 Features: accumulation, early access and RMDs (F-S)

> Part of the [PathCaster PRD](../README.md). Scales and entry rules: [07_features/README.md](README.md). Access rules and RMDs run in stage 4 of the [§9 stage map](../09_calculation_outcomes.md#91-stage-map).

## Summary

| ID | Feature | Tier | R | I | C | Required by | Advice |
|---|---|---|---|---|---|---|---|
| F-S1 | Contributions and employer match by year: the user enters rates, and the engine projects them | Launch | 0.75 | 2 | 80% | Support matrix §8 | No |
| F-S2 | Traditional or Roth contribution, as a scenario the user makes; never shows a "best" choice | Launch | 0.5 | 2 | 80% | Support matrix §8, D15 | **Yes** |
| F-S3 | Contribution limit check (a warning) | Launch | 0.75 | 1 | 80% | Support matrix §8 | No |
| F-S4 | Backdoor and mega-backdoor Roth workflows | Later | 0.25 | 2 | 50% | n/a | No |
| F-S5 | Additional tax on withdrawals before 59½ | Launch | 0.5 | 2 | 80% | A12, Approval 4b | No |
| F-S6 | Rule of 55: the user confirms the separation year and the plan | Launch | 0.25 | 2 | 80% | A12 | No |
| F-S7 | Governmental 457(b) exception: no additional tax before 59½; a warning that rolled-in amounts may have the tax | Launch | 0.1 | 2 | 80% | A12 | No |
| F-S8 | Roth ordering rules, both 5-year clocks, and the contribution and conversion basis; designated Roth withdrawals (pro rata) | Launch | 0.5 | 2 | 80% | A11, D6 | No |
| F-S9 | Other additional-tax exceptions: the user marks "exception applies" | Launch | 0.1 | 1 | 80% | Support matrix §8 | No |
| F-S10 | Rollover warnings, for example "this rollover can remove the Rule of 55 or 457(b) access" | Launch | 0.25 | 1 | 80% | D6 | No |
| F-S11 | SEPP / 72(t) payments | Later | 0.1 | 1 | 50% | n/a | No |
| F-S12 | RMDs: original owner, IRAs added together, plans one by one | Launch | 1.0 | 2 | 80% | D10, A10 | No |
| F-S13 | Option to delay the first RMD | Launch | 0.25 | 1 | 80% | A5 | No |
| F-S14 | 401(k) "still working" RMD delay | Later | 0.1 | 1 | 50% | n/a | No |
| F-S15 | Inherited accounts | Out | 0.1 | 1 | 50% | n/a | No |
| F-S16 | Separate tracking of amounts rolled into a governmental 457(b) from other plans | Later | 0.1 | 1 | 50% | n/a | No |

Batch approved December 1, 2026 (F-S2 and F-S4 Impact changed to 2; F-S7 split by follow-up 7a: basic rule Launch, rolled-in tracking F-S16 Later).

## Launch features

<a id="f-s1"></a>
### F-S1 Contributions and employer match

**Basis:** most users still work. Without contributions, the balances at exit are wrong.
**Links:** support matrix §8 (Category 1); synthesis §4 ("Contributions → retirement assets" seam); matrix [Category 1](../08_support_matrix.md#category-1-accumulation).

**Requirements**
- F-S1.1 For each workplace plan and IRA, the user enters a contribution rate or amount by year, and the employer match rule as a rate.
- F-S1.2 The engine adds contributions and match to the same account balances that later withdrawals use.
- F-S1.3 Pre-tax contributions lower wages subject to income tax; Roth contributions do not.
- F-S1.4 Contributions from wages stop at the work-exit date (F-I1).

**Acceptance criteria**
- F-S1.AC1 Wages $100,000, 10% pre-tax deferral and 5% match: the 401(k) gets $15,000 and taxable wages fall by $10,000.

<a id="f-s2"></a>
### F-S2 Traditional or Roth contribution scenario

**Basis:** a common question. The app compares and does not decide.
**Links:** support matrix §8; D15; [§12](../12_advice_boundary.md).

**Requirements**
- F-S2.1 The user can fork a timeline and change contributions from pre-tax to Roth (or back).
- F-S2.2 The compare view shows the effect on tax now, tax later, balances and outcomes (F-T5).
- F-S2.3 The app never calls one choice "best" (D15).

**Acceptance criteria**
- F-S2.AC1 A fork with Roth contributions shows higher tax in work years and no taxable withdrawal from that Roth money later.

<a id="f-s3"></a>
### F-S3 Contribution limit check

**Basis:** stops a projection that uses contributions the law does not allow.
**Links:** C1-P01–C1-P09.

**Requirements**
- F-S3.1 The engine checks each year's contributions against the limits for that year and person (C1-P01 to C1-P07, C1-P09), including catch-up limits by age.
- F-S3.2 Above a limit, the year shows a warning. The engine does not change the user's amount.
- F-S3.3 The Roth catch-up wage rule (C1-P08) shows as a warning when it may apply.

**Acceptance criteria**
- F-S3.AC1 A 2026 deferral above C1-P01 + C1-P02 for a person aged 52 shows the warning in 2026.

<a id="f-s5"></a>
### F-S5 Additional tax before 59½

**Basis:** FIRE users and early retirees.
**Links:** A12; Approval 4b; C4-P01, C4-P02; case R10.

**Requirements**
- F-S5.1 A withdrawal before age 59½ from a Traditional, SEP or SIMPLE IRA or a workplace plan gets the additional tax on its taxable part (C4-P01), unless a supported exception applies (F-S6, F-S7, F-S8, F-S9).
- F-S5.2 When the user's account order (F-W3) reaches an account with this cost, the engine uses it, adds the cost to the gap, and marks the year: "Additional tax $X: <account> used before 59½" (4b).
- F-S5.3 The engine never skips an account to avoid the tax (4b; D10, D15).

**Acceptance criteria**
- F-S5.AC1 Case R10 gives its expected income tax and additional tax.

<a id="f-s6"></a>
### F-S6 Rule of 55

**Basis:** users who leave work at 55 or later and draw from that plan.
**Links:** A12; C4-P03, C4-P04.

**Requirements**
- F-S6.1 The exception applies only to the plan of the employer the person left, in or after the calendar year they reach 55 (C4-P03), when the user confirms the separation year and the plan.
- F-S6.2 It never applies to an IRA.
- F-S6.3 The public-safety threshold (C4-P04) applies only when the user marks the plan as a qualifying public-safety plan.

**Acceptance criteria**
- F-S6.AC1 Separation at 56, confirmed plan: withdrawals at 57 from that 401(k) have no additional tax; withdrawals from an IRA at 57 have it.

<a id="f-s7"></a>
### F-S7 Governmental 457(b) exception

**Basis:** public employees with a 457(b) only. Split by follow-up 7a (December 1, 2026).
**Links:** A12; follow-up 7a; F-S16.

**Requirements**
- F-S7.1 Withdrawals from a governmental 457(b) before 59½ have no additional tax.
- F-S7.2 The account shows a warning: amounts rolled in from other plans or IRAs may have the additional tax; the app does not track them at launch.

**Acceptance criteria**
- F-S7.AC1 A withdrawal at 52 from a governmental 457(b), after the owner left that job, has no additional tax and shows the rolled-in warning.

<a id="f-s8"></a>
### F-S8 Roth ordering and the two 5-year clocks

**Basis:** early retirees who use Roth money before 59½.
**Links:** A11; D6; C4-P06, C4-P07; cases R10, HY6.

**Requirements**
- F-S8.1 Inputs for each Roth IRA owner: first Roth contribution year, total contributions, and each conversion (year, amount, taxable part).
- F-S8.2 A qualified distribution (age 59½ and the 5-year period from the first contribution year, C4-P07) is not in gross income or any MAGI.
- F-S8.3 A non-qualified distribution follows the ordering rule: contributions first, then conversions oldest first (taxable part first), then earnings.
- F-S8.4 A conversion withdrawn within its own 5 years (C4-P06) before 59½ gets the additional tax on its taxable part. Earnings withdrawn early are taxable and get the additional tax.
- F-S8.5 Designated Roth accounts in a 401(k), 403(b) or governmental 457(b) are kept apart from Roth IRAs (D6) and follow their own rules, not the Roth IRA order of F-S8.3 (review 2 P1-01, option A, approved December 1, 2026; [IRS, Retirement topics: designated Roth account](https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-designated-roth-account) and [IRS FAQs on designated Roth accounts](https://www.irs.gov/retirement-plans/retirement-plans-faqs-on-designated-roth-accounts), opened December 1, 2026). Inputs for each account: the first year of designated Roth contributions to that plan, and the contribution basis. Designated Roth contributions in the projection (F-S1) add to the basis.
- F-S8.6 A withdrawal is qualified when the 5-taxable-year period of participation in that plan has ended (C4-P08) and the owner is 59½ or older, disabled, or has died. A qualified withdrawal is not in gross income or any MAGI. (The Roth IRA first-home reason does not apply.)
- F-S8.7 A withdrawal that is not qualified comes pro rata from basis and earnings: basis part = withdrawal × basis ÷ account balance before the withdrawal. The earnings part is taxable. Before 59½ it also gets the additional tax (C4-P01), unless a supported exception applies (F-S6, F-S7, F-S9). The basis goes down by the basis part.
- F-S8.8 A rollover from a designated Roth account to a Roth IRA is not modeled (F-P6 warning): the plan's period of participation does not carry over to the Roth IRA.

**Acceptance criteria**
- F-S8.AC1 Case R10 gives its expected result.
- F-S8.AC2 Cases R15-a (qualified), R15-b (not qualified, before 59½) and R15-c (not qualified, period not ended) give their expected results.

<a id="f-s9"></a>
### F-S9 Other exceptions, user-marked

**Basis:** the app does not decide if an exception applies (synthesis §5.2).
**Links:** A12; support matrix §8.

**Requirements**
- F-S9.1 The user can mark a withdrawal "exception applies". The engine then removes the additional tax and labels the year "user-entered exception".
- F-S9.2 The app explains the exceptions with a source link and does not judge whether one applies.

**Acceptance criteria**
- F-S9.AC1 A marked withdrawal at 50 from an IRA has income tax but no additional tax, and shows the label.

<a id="f-s10"></a>
### F-S10 Rollover warnings

**Basis:** synthesis §5.2 (Category 4).
**Links:** D6; C4-P03.

**Requirements**
- F-S10.1 When the user models a rollover from a workplace plan to an IRA, a warning shows if that can remove access under the Rule of 55 or the governmental 457(b) rule.
- F-S10.2 When the user models a rollover into a governmental 457(b), the F-S7 rolled-in warning shows.

**Acceptance criteria**
- F-S10.AC1 A rollover of a 401(k) with a confirmed Rule of 55 to an IRA shows the warning before the user applies it.

<a id="f-s12"></a>
### F-S12 Required minimum distributions

**Basis:** all users with pre-tax money reach RMD age in the horizon.
**Links:** D10; A6, A10; C7-P01, C7-P07; cases R07, HY6. C7-P01 is Pending ([§11.2](../11_rule_data.md#112-rules-with-high-change-risk)).

**Requirements**
- F-S12.1 RMDs are calculated only for original owners of supported account types (D10), from the applicable age by birth year (C7-P01). Only pre-tax balances count. Roth IRAs and designated Roth accounts in a 401(k) or 403(b) have no RMD while the owner is alive ([IRS RMD topics](https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-required-minimum-distributions-rmds), opened December 1, 2026). A designated Roth account in a governmental 457(b) has no RMD while the owner is alive too: the lifetime RMD rule (§401(a)(9)(A)) does not apply to any designated Roth account ([26 U.S.C. §402A(d)(5)](https://www.law.cornell.edu/uscode/text/26/402A)), and designated Roth accounts include those in a 457(b) plan of a State or local government ([§402A(f)(1)(C)](https://www.law.cornell.edu/uscode/text/26/402A); [§457(e)(1)(A)](https://www.law.cornell.edu/uscode/text/26/457); all opened December 2, 2026). The IRS RMD page names only 401(k) and 403(b) plans for this rule (PRD source review L1, approved December 2, 2026).
- F-S12.2 RMD = prior December 31 balance ÷ the Uniform Lifetime Table period (C7-P07). The engine stores the table version with each result (A6).
- F-S12.3 Traditional, SEP and SIMPLE IRAs of one owner are added together; the RMD can come from any of them. Each workplace plan has its own RMD from that plan (A10).
- F-S12.4 The RMD is a gross required distribution, kept apart from the spending need and from the taxable amount (D10). An RMD above the spending need goes to cash or taxable (as in case HY6).
- F-S12.5 If a person has wages from a plan employer past the applicable age, a warning shows and the user can enter the plan's RMD as a labeled user-entered amount (A10; F-S14).
- F-S12.6 The spouse-beneficiary table condition (C7-P02) is not modeled; a warning shows when it may apply.

**Acceptance criteria**
- F-S12.AC1 Cases R07 and HY6 give their expected RMDs.
- F-S12.AC2 A 401(k) with a $400,000 pre-tax account and a $100,000 designated Roth account: the RMD uses only the $400,000. A Roth IRA has no RMD.

<a id="f-s13"></a>
### F-S13 Delay of the first RMD

**Basis:** case R07-d. The app shows both results and does not recommend one.
**Links:** A5; case R07-d.

**Requirements**
- F-S13.1 By default, the first RMD is paid in its own year.
- F-S13.2 The user can choose to delay it to April 1 of the next year. That year then has two RMDs, each taxed in that year.
- F-S13.3 The user can compare both choices with a fork. The app does not say which is better (D15).

**Acceptance criteria**
- F-S13.AC1 Case R07-d gives its expected two RMDs in the second year.

## Later and Out features

| Feature | At launch in its place | What the user sees | Reconsider when |
|---|---|---|---|
| [F-S4](#summary) Backdoor and mega-backdoor Roth workflows | User models the IRA contribution and conversion; pro rata applies (F-X6) | No guided workflow | Users ask for it; C2-P24 is Pending (a proposal to stop it was not enacted) |
| [F-S11](#summary) SEPP / 72(t) | None (C4-P05 education) | Education text; SEPP not modeled | Early-retiree research shows demand (A12, synthesis §5.2) |
| [F-S14](#summary) 401(k) "still working" RMD delay | Warning and user-entered RMD (F-S12.5) | RMD labeled "user-entered" | Users with late work at a plan employer are a large share (A10) |
| [F-S15](#summary) Inherited accounts | None | "Inherited accounts are not supported" | A supported-case matrix and regression suite exist (D10, Q44) |
| [F-S16](#summary) Tracking of rolled-in 457(b) amounts | Warning on the account (F-S7.2) | "Rolled-in amounts may have the additional tax" | Public-employee users with rolled-in amounts are found in research (follow-up 7a) |
