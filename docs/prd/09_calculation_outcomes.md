# §9–§10 Annual calculation and outcome definitions

> Part of the [PathCaster PRD](README.md). This file has the annual stage map and its rules (D17 approval 4) and the outcome definitions and display rules (D17 approval 5). The engine features are in [engine_outcomes.md](07_features/engine_outcomes.md).

## 9. Annual calculation orchestration

D11 sets one shared projection layer with 8 stages in a fixed order, a repeat loop for tax and withdrawals, and visible non-convergence. Solver, tolerance, iteration cap, rounding and payment ordering are for the TAD / TDD (D11). D11 text is in the [decision log](../foundation/planning/decisions_and_hypotheses.md).

### 9.1 Stage map

Approval 4a (November 30, 2026) places each launch rule in a D11 stage.

| Stage (D11) | What runs there | Features |
|---|---|---|
| 1. Resolve state | Facts profile (2b) + timeline changes (2a, 2d); rule versions; months derived from dates (A8): benefit months, Medicare eligibility, coverage months | F-H3, F-T6, F-T7, F-P2, F-I3, F-M6 |
| 2. Income and contributions | Wages; interest and dividends from yields on start-of-year balances (F-W4.7, F-X2.4); contributions with limit check; Social Security (paid the month after it is due; earnings-test withholding before FRA); spousal amount (3d); pensions; annuities | F-X2, F-I1, F-I2, F-I4, F-I5, F-I8, F-I10, F-S1, F-S3 |
| 3. Coverage and health costs | Coverage per person per month; premiums (user); Part B + IRMAA from the MAGI two years earlier (first two projection years: user enters past MAGI); credit months end by Medicare status (A9, F-M3.4); HSA draw (3c) | F-M1, F-M2, F-M7, F-M9 |
| 4. Access and required withdrawals | Age 59½ status, plans of a current employer (F-W3.5), Rule of 55, 457(b), Roth clocks (A11, A12); RMDs: IRAs together, plans one by one, first-RMD delay option (A5, A10) | F-S5–F-S10, F-S12, F-S13 |
| 5. Tax and income measures | AGI, taxable Social Security, standard / 65+ / senior deduction or itemized total (3b), ordinary + gains tax, NIIT (3a), additional tax before 59½, payroll tax and Additional Medicare tax; four MAGIs (credit, IRMAA, senior deduction, NIIT); credit by the Form 8962 method (A2); store IRMAA MAGI for year + 2 | F-X1–F-X9, F-X17, F-M3 |
| 6. Withdrawals | Gross withdrawals by the user's withdrawal method and account order; Roth ordering | F-W2, F-W3, F-S8 |
| 7. Loop | Repeat 5–6 until stable or the limit is reached; D11 non-convergence rules | F-E1, F-E2 |
| 8. Post | Balances, returns, fees, outcomes (D12), calculation status. A cash surplus goes to the taxable account, with basis equal to the amount added (as in case HY6) | F-E4, F-E5, F-W4 |

Under D13, the custodial-care-shock part of stage 3 is inactive at launch. The stage stays in the contract so that a later release can turn it on without changing the stage order (D11 note).

### 9.2 Orchestration rules

Approved November 30, 2026 (option A in each item).

- **4b. Account order.** Follow the user's account order strictly. If the next account has an extra cost (for example the additional tax before 59½), use it, add the cost to the gap (the loop grosses it up), and mark the year: "Additional tax $X: <account> used before 59½". A strategy note in the D15 format may say that other accounts exist. The engine never skips accounts on its own to avoid a cost. The only accounts it passes over are accounts that cannot pay: a workplace plan of an employer that the owner still works for, at any age, unless the user marks it "allows in-service withdrawals" (review finding 7; review 2 P1-02, option B; [F-W3.5](07_features/withdrawals_risk.md#f-w3)). Features: [F-W3](07_features/withdrawals_risk.md#f-w3), [F-S5](07_features/accumulation_access.md#f-s5).
  Rejected: B, skip accounts with an extra cost (the app picks the source, against D10 and D15); C, stop and ask (breaks the fast what-if loop).
- **4c. Tax year.** Year N tax is a cash cost in year N. The premium tax credit in the cash flow is the projected final credit. Advance payments and the Form 8962 reconciliation are not modeled; a warning names the repayment risk as a real-world caveat, not a calculated amount (C5-P19, [F-M3.5](07_features/healthcare.md#f-m3)). The year view labels the amount "tax for this year, paid by next April". Features: [F-E1](07_features/engine_outcomes.md#f-e1), [F-E3](07_features/engine_outcomes.md#f-e3), [F-M3](07_features/healthcare.md#f-m3).
  Rejected for launch: B, settle next year. ProjectionLab settles the tax not withheld in the next year: "The difference shows up the following year as a Tax Refund or a Tax Return Payment" ([ProjectionLab help, "Why is tax withheld different from tax owed?"](https://projectionlab.com/help/tax-withheld-vs-tax-owed), opened December 2, 2026). Next-year settlement is [F-E8](07_features/engine_outcomes.md#later-and-out-features) (Later).
- **4d. After depletion.** Keep projecting to the end of the horizon. Guaranteed income continues; spending that is not funded is shortfall (essential first, then discretionary); balances stay at $0 (no borrowing); the depletion year is marked. Feature: [F-E5](07_features/engine_outcomes.md#f-e5).
  Rejected: B, stop at the depletion year; C, negative balances (implies borrowing that does not exist).

### 9.3 Calculation trace

Each calculation step writes a trace record (item 9b, December 1, 2026). The user-facing trace is [F-P10](07_features/rules_transparency.md#f-p10). The TDD requirement is in [§14 Phase 3 handoff](14_release_open_items.md#phase-3-handoff).

### 9.4 Reference cases

The hand-checked cases R01–R15 (one rule each) and HY1–HY7 with HY2-S and HY5-b (one household year each) are in [calculation_reference_cases.md](../foundation/planning/calculation_reference_cases.md). They are the acceptance fixtures for the engine features. Their Part 2 step order is a test assumption, not the TDD order.

## 10. Outcome definitions

### 10.1 Outcomes

Approval 5a requires the D12 outcome text unchanged. The text below is copied word for word from D12 (decision log, November 23, 2026). If D12 changes, change this copy in the same commit.

> Keep outcomes distinct: essential-spending coverage is modeled after-tax cash available for essential expenses divided by essential expenses, with the dollar gap shown below 100%; desired-spending coverage is modeled after-tax cash available for the full user-defined spending target divided by that target, with discretionary shortfall shown separately where possible; annual shortfall is the spending requirement not funded by after-tax cash and supported, available withdrawal resources, separating essential and discretionary gaps; after-tax spendable cash is cash after modeled taxes and required household costs, treating withholding as payment against tax liability rather than a second tax expense and showing gross distributions / taxable amounts separately; portfolio depletion is the first year the supported investable portfolio modeled for withdrawals is exhausted, without implying home equity or unmodeled assets are available; ending assets / legacy target compares assets remaining under selected assumptions with an optional user-entered target and is not a legal inheritance or after-tax estate estimate. Do not collapse outcomes into an opaque success score. Any future probability must disclose its model, assumptions, sample / horizon and success definition.

Added by approval 4 (same-day rules that change how outcomes are counted):

- **4c:** tax is a same-year cash cost, so each year's after-tax cash uses that year's tax.
- **4d:** after depletion, unfunded spending is shortfall (essential first), balances are $0, and the depletion year is marked.

### 10.2 Outcome strip

Approval 5a, option A.

Each timeline shows a fixed strip of 4 measures:

1. **Essential coverage:** years at 100% out of all years.
2. **Desired coverage:** years at 100% out of all years.
3. **First shortfall year and depletion year** (or "none").
4. **Ending assets against the optional user target.**

Every compare view shows the same strip, with deltas. There is no single success score (D12). Feature: [F-E4](07_features/engine_outcomes.md#f-e4).

**Why:** walkthrough finding 6 shows that headline measures differ (chance of success at Boldin; lifetime discretionary spending at MaxiFi), so the choice is a product decision.
Rejected: B, one lead measure (can hide large discretionary cuts or a low ending balance); C, user picks the lead measure (comparisons differ between users).

### 10.3 Display dollars

Approval 5b, option A.

- The engine calculates in future (nominal) dollars in all cases.
- Charts, the outcome strip and compare views show today's dollars by default. A toggle changes to future dollars.
- The year detail and tax view open in future dollars, so that values agree with tax forms and IRS thresholds.
- Every amount has a label that shows which dollars it is.
- The conversion uses the timeline's inflation assumption.

Feature: [F-E6](07_features/engine_outcomes.md#f-e6).
Rejected: B, future dollars only (a large future balance looks safer than it is); C, today's dollars only (tax values do not agree with forms).
