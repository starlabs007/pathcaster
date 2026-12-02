# §7 Features: withdrawals, stress cases, strategy discovery, risk and legacy (F-W, F-G, F-L)

> Part of the [PathCaster PRD](../README.md). Scales and entry rules: [07_features/README.md](README.md). Withdrawals run in stage 6 of the [§9 stage map](../09_calculation_outcomes.md#91-stage-map). Advice controls: [§12](../12_advice_boundary.md).

## Summary

| ID | Feature | Tier | R | I | C | Required by | Advice |
|---|---|---|---|---|---|---|---|
| F-W1 | Essential and desired spending by year | Launch | 1.0 | 3 | 80% | D12, Approval 1 | No |
| F-W2 | Withdrawal methods: fixed real amount, or % of the balance | Launch | 1.0 | 3 | 80% | D10 | No |
| F-W3 | Account order chosen by the user and followed strictly; an extra cost is added and the year is marked | Launch | 1.0 | 2 | 80% | D10, Approval 4b | **Yes** |
| F-W4 | Return, inflation and fee assumptions for broad asset classes, chosen by the user | Launch | 1.0 | 3 | 80% | D15, Item 8b | **Yes** |
| F-W5 | Named stress cases (fixed, not random): a bad early return sequence, an inflation shock. The changed years are shown | Launch | 0.75 | 3 | 80% | D12, D2 (C) | No |
| F-W6 | Monte Carlo and historical backtests | Later | 0.5 | 1 | 50% | n/a | No |
| F-W7 | Guardrail (dynamic) withdrawal rules | Later | 0.25 | 1 | 50% | n/a | No |
| F-W8 | Automatic account-order optimization, tax-lot optimizer | Out | 0.75 | 1 | 50% | n/a | **Yes** |
| F-W9 | Personal asset allocation, security selection, holdings | Out | 0.5 | 0.5 | 50% | n/a | **Yes** |
| F-W10 | Return reference panel: published long-term assumptions from several named sources, with dates; nothing is pre-selected | Launch | 0.75 | 1 | 50% | Item 8b | **Yes** |
| F-G1 | Strategy surfacing from the user's facts: why it shows, eligibility (met / not met / unknown), missing facts, risks, timing, sources. Only for strategies the engine supports | Launch | 0.75 | 2 | 50% | n/a | **Yes** |
| F-G2 | Apply a strategy as a new fork or scenario action, with visible deltas; never applied automatically | Launch | 0.5 | 1 | 80% | D15, D4, vision §1.1 | **Yes** |
| F-G3 | Education in context: plain-language explanations, glossary, links to primary sources | Launch | 1.0 | 1 | 80% | Vision §1 (goals), D15 | No |
| F-G4 | Suggested amounts, for example "convert $X to fill the 22% bracket" or "stay under the credit cliff" | Later | 0.5 | 1 | 50% | n/a | **Yes** |
| F-G5 | "Best strategy" ranking, or automatic apply | Out | 0.75 | 1 | 50% | n/a | **Yes** |
| F-L1 | Readiness and beneficiary checklist (education) | Later | 0.5 | 0.5 | 50% | n/a | No |
| F-L2 | Survivor and first-death scenarios | Out | 0.5 | 2 | 50% | n/a | No |
| F-L3 | Longevity and long-term-care cost shocks | Out | 0.5 | 1 | 50% | n/a | No |
| F-L4 | Estate tax, legal documents, insurance product recommendations | Out | 0.25 | 0.5 | 50% | n/a | **Yes** |

Batch 8 approved December 1, 2026 (F-G1 Impact changed to 2). F-W10 approved in batch 9, December 1, 2026.

## Launch features

<a id="f-w1"></a>
### F-W1 Essential and desired spending

**Basis:** coverage outcomes cannot exist without it.
**Links:** D12; Approval 1; F-E4; matrix [Category 7](../08_support_matrix.md#category-7-withdrawals-and-portfolio).

**Requirements**
- F-W1.1 The user enters essential spending and desired (full) spending for each year, or as amounts that grow with inflation from a start year.
- F-W1.2 Discretionary spending = desired − essential.
- F-W1.3 Health costs (F-M2, F-M7) and tax are separate lines, not part of these amounts.

**Acceptance criteria**
- F-W1.AC1 Essential $60,000 and desired $85,000 give discretionary $25,000 in the year detail.

<a id="f-w2"></a>
### F-W2 Withdrawal methods

**Basis:** journey C needs withdrawals.
**Links:** D10; case HY2-S.

**Requirements**
- F-W2.1 The user picks one method for each timeline: (a) fixed real: withdraw what pays the spending gap, with spending that grows with inflation; or (b) a percentage of the current balance each year.
- F-W2.2 For method (a), the gross withdrawal includes the tax and costs it causes, solved in the stage 7 loop (D11).
- F-W2.3 The app does not say one method is better (D10).
- F-W2.4 For method (b), the gross withdrawal is fixed by the percentage; tax on it is paid from it. If the cash after tax is less than spending, the gap is shortfall (essential first, as in 4d, F-E5.2). If it is more, the surplus goes to the taxable account, with basis equal to the amount added (§9.1 stage 8).

**Acceptance criteria**
- F-W2.AC1 Case HY2-S gives its expected solved withdrawal.
- F-W2.AC2 With method (b) at 4% and a $1,000,000 balance, the gross withdrawal is $40,000 whatever the spending.
- F-W2.AC3 With method (b), when cash after tax is $5,000 less than spending, the year shows a $5,000 shortfall split into essential and discretionary; when it is $5,000 more, the taxable account and its basis grow by $5,000.

<a id="f-w3"></a>
### F-W3 Account order chosen by the user

**Basis:** sets which taxes and penalties apply.
**Links:** D10; Approval 4b ([§9.2](../09_calculation_outcomes.md#92-orchestration-rules)); F-S5.

**Requirements**
- F-W3.1 The user sets the order in which account types pay the gap.
- F-W3.2 The engine follows the order strictly. If the next account has an extra cost (for example the additional tax before 59½), it uses the account, adds the cost to the gap, and marks the year.
- F-W3.3 The engine never skips an account or changes the order (D10, D15). A strategy note (F-G1) may say that other accounts exist; only the user changes the order.
- F-W3.4 The note that other accounts exist is an F-G1 strategy card and follows all F-G1 controls: no amount, no saving, no "should", the F-P7 notice and the banned-words check ([§12](../12_advice_boundary.md)). Advice flag approved December 1, 2026 (review finding 10).
- F-W3.5 Plan of a current employer (review finding 7, option A, approved December 1, 2026). A workplace plan can limit withdrawals while the person still works for the employer that sponsors it; each plan decides which events it allows ([IRS, When can a retirement plan distribute benefits?](https://www.irs.gov/retirement-plans/plan-participant-employee/when-can-a-retirement-plan-distribute-benefits) (opened December 1, 2026)). At any age, a 401(k), 403(b) or 457(b) whose employer the owner still works for (before that job's exit date, F-I1) is not available, unless the user marks the plan "allows in-service withdrawals" (labeled "user-entered"). Reaching 59½ does not change this: a plan may allow a withdrawal at 59½ but does not have to (review 2 P1-02, option B, approved December 1, 2026). The engine then goes to the next account in the user's order and marks the year "<plan> not available while working". After the exit date, the plan is available. A required minimum distribution (F-S12) is paid whatever the flag. Hardship withdrawals and plan loans are not modeled (F-P6).

**Acceptance criteria**
- F-W3.AC1 Order "taxable → Traditional IRA → Roth", age 56, taxable empty: the IRA pays, the additional tax is added to the gap, and the year shows the mark.
- F-W3.AC2 Order "current employer's 401(k) → Traditional IRA", age 55, still working there: the IRA pays and the year shows "401(k) not available while working". With the plan marked "allows in-service withdrawals", the 401(k) pays. In the year after the exit date, the 401(k) pays without a mark.
- F-W3.AC3 Same order, age 61, still working there, plan not marked: the IRA pays and the year shows "401(k) not available while working". With the plan marked, the 401(k) pays.

<a id="f-w4"></a>
### F-W4 Return, inflation and fee assumptions

**Basis:** no projection without them. Item 8b: return starts blank; inflation pre-filled from one dated official source; COLA follows inflation unless changed.
**Links:** D15; item 8b; C7-P08 (inflation pre-fill); F-W10; F-I7; [§12](../12_advice_boundary.md); Q5, Q26.

**Requirements**
- F-W4.1 The user sets an expected return and a fee for each broad asset class used (D15), and a timeline inflation rate.
- F-W4.2 The return field starts blank. Next to it, the reference panel (F-W10) shows published values. Nothing is pre-selected.
- F-W4.3 Inflation starts pre-filled with one named official long-run value, with its value, year and source shown (C7-P08). The user can change it.
- F-W4.4 COLA (F-I7) follows inflation unless the user changes it.
- F-W4.5 The app never selects securities or a personal allocation (D15; F-W9).
- F-W4.6 While the return field is blank (O-7, option B, approved December 1, 2026), the engine runs stages 1–5 ([§9.1](../09_calculation_outcomes.md#91-stage-map)) for every year without withdrawals. Each year shows a cash-flow view: income, spending, health costs, tax on that income, and the "gap to fund from savings". Withdrawals, balances, RMDs and the outcome strip (F-E4) are not shown. The app never uses a return that the user did not enter.
- F-W4.7 Yield (review finding 4, option A, approved December 1, 2026). The whole return of a cash account is taxable interest each year. For each asset class in a taxable account, the user enters a yield: the part of the return paid each year as interest (bonds) or dividends (stocks). The yield is part of the return, not added to it; a yield above the return shows a warning. A blank yield counts as 0 and shows "yield not entered: yearly tax may be too low" (F-P5). The app never supplies a yield value (D15). Use in tax: F-X2.4.

**Acceptance criteria**
- F-W4.AC1 A new household shows a blank return field, the panel, and inflation filled with the C7-P08 value and its source.
- F-W4.AC2 While the return field is blank, every year shows the cash-flow view with "return not entered" (F-P5), and no balances or outcome strip. When the user enters a return, the full projection runs without other changes.
- F-W4.AC3 A taxable account with $100,000 of stocks at the start of the year, return 6% and yield 2%, gives $2,000 of qualified dividends that year; a cash account of $50,000 with return 3% gives $1,500 of taxable interest. With the stock yield blank, the dividends are $0 and the label shows.

<a id="f-w5"></a>
### F-W5 Named stress cases

**Basis:** journey C is "done" only with a stress case.
**Links:** D12; D2 (C); vision §3.2 (sequence risk at chosen ages).

**Requirements**
- F-W5.1 The app offers a small named library of deterministic stress cases. At launch: (1) a bad return sequence in the first years of retirement; (2) an inflation shock.
- F-W5.2 Applying a stress case creates a fork (F-T2) and shows which years and assumptions changed (D12).
- F-W5.3 The user can set the start year of a stress case.
- F-W5.4 The exact return and inflation paths of each stress case are defined with their source in the TDD, and shown to the user.

**Acceptance criteria**
- F-W5.AC1 Applying the bad-sequence case at the retirement year creates a fork whose compare view lists the changed years and their return values.

<a id="f-w10"></a>
### F-W10 Return reference panel

**Basis:** helps users who have no return value in mind. Panel not designed yet.
**Links:** item 8b; C7-P09, C7-P10, C7-P11; [§11.3](../11_rule_data.md#113-assumption-reference-sources); [§12](../12_advice_boundary.md).

**Requirements**
- F-W10.1 The panel shows published long-term return assumptions from several named sources. Each entry shows source, asset class, horizon, value or range, and publication date.
- F-W10.2 Nothing is pre-selected. The user types their own value; the panel has no "use this" button that fills the field (8b, D15).
- F-W10.3 The panel says that the sources disagree and that the values are not forecasts by the app.
- F-W10.4 The source list and values are rule data (F-P1), updated when the sources publish.
- F-W10.5 The return input and this panel follow the reference-panel input pattern ([§11.3](../11_rule_data.md#pattern-reference-panel-input)).

**Acceptance criteria**
- F-W10.AC1 The panel shows at least 3 sources with dates. The return field stays blank after the panel is opened.

<a id="f-g1"></a>
### F-G1 Strategy surfacing

**Basis:** D15 allows it. Vision §1.1: "exact behavior remains to be designed". Highest advice risk.
**Links:** D15; vision §1.1; walkthrough finding 5; [§12](../12_advice_boundary.md); strategy catalog.

**Requirements**
- F-G1.1 The app may show a strategy card when the user's facts make a supported strategy possibly relevant.
- F-G1.2 Each card shows why it surfaced, each eligibility condition as met / not met / unknown, missing facts, risks, trade-offs, timing and sources (D15).
- F-G1.3 Only strategies that the engine can apply and calculate are surfaced.
- F-G1.4 A card never says "best", "should", "recommended" or a promised saving, and never shows a dollar gain before the user applies it (D15; walkthrough advice flags).
- F-G1.5 Each card has the notice from F-P7.
- F-G1.6 The trigger rules and wording of each card need review before public launch (D19).

**Acceptance criteria**
- F-G1.AC1 For a user aged 60 with a Traditional IRA and low income years, a Roth conversion card shows its conditions as met / not met / unknown and no suggested amount.
- F-G1.AC2 A word check of all card text finds none of the banned words.

<a id="f-g2"></a>
### F-G2 Apply a strategy as a fork or action

**Basis:** connects discovery to journey B.
**Links:** D15; D4; vision §1.1; F-T9.

**Requirements**
- F-G2.1 The user applies a strategy only by an explicit action. The app creates a new fork, or a named scenario action on a timeline the user picks (F-T9).
- F-G2.2 The user enters the strategy amounts (for example the conversion amount).
- F-G2.3 After apply, the compare view shows the deltas (F-T5). Undo is available.
- F-G2.4 Nothing is applied automatically (D15).

**Acceptance criteria**
- F-G2.AC1 Applying a conversion card creates a fork named after the strategy, and undo removes it.

<a id="f-g3"></a>
### F-G3 Education in context

**Basis:** a core product goal.
**Links:** vision §1 (goals); D15; research glossary.

**Requirements**
- F-G3.1 Each input, result and rule has a plain-language explanation available where it is shown.
- F-G3.2 Terms link to the glossary. Explanations link to primary sources where possible.
- F-G3.3 Education text explains rules in general and does not tell the user what to do.

**Acceptance criteria**
- F-G3.AC1 Each term in the research glossary used on a screen has a link to its explanation.

## Later and Out features

| Feature | At launch in its place | What the user sees | Reconsider when |
|---|---|---|---|
| [F-W6](#summary) Monte Carlo and historical backtests | Named stress cases (F-W5) | No probability | Research shows need (Q29, Q52); it must disclose its model and success definition (D12) |
| [F-W7](#summary) Guardrail withdrawal rules | Fixed-real or % methods (F-W2) | Education text on guardrails | Q29 is answered |
| [F-W8](#summary) Automatic account-order optimization, tax-lot optimizer | User order (F-W3) | No optimizer | Never at launch (D10, D15) |
| [F-W9](#summary) Personal asset allocation, security selection, holdings | Broad asset-class assumptions (F-W4) | No allocation advice | Never without D19 legal review (D15) |
| [F-G4](#summary) Suggested amounts | User-entered amounts (F-G2.2) | No suggested amount | After D19 legal review |
| [F-G5](#summary) "Best strategy" ranking or auto-apply | Cards with conditions (F-G1) | No ranking | Never (D15) |
| [F-L1](#summary) Readiness and beneficiary checklist | None | None | Validated as lightweight education (D13, approval 3e) |
| [F-L2](#summary) Survivor and first-death scenarios | None | "Survivor scenarios are not modeled" | D13 is revisited |
| [F-L3](#summary) Longevity and long-term-care cost shocks | User can extend the horizon and add spending (F-W1) | "Care costs are not modeled" | D13 is revisited |
| [F-L4](#summary) Estate tax, legal documents, insurance product recommendations | Ending assets vs target (F-E4), not an estate estimate (D12) | No estate tax or documents | Never at launch (D15) |
