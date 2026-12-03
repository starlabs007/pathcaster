# §7 Features: rule data, transparency and privacy (F-P)

> Part of the [PathCaster PRD](../README.md). Scales and entry rules: [07_features/README.md](README.md). Rule-data governance: [§11](../11_rule_data.md). Privacy and other non-functional rules: [§13](../13_nonfunctional.md).

## Summary

| ID | Feature | Tier | R | I | C | Required by | Advice |
|---|---|---|---|---|---|---|---|
| F-P1 | Rules with dates and sources: each rule has a parameter ID, the year it applies, a source and a change risk | Launch | 1.0 | 2 | 80% | Synthesis §5.1 #6, D17 | No |
| F-P2 | Yearly rule update: the timeline shows its rule version; a new rule set recalculates with a notice | Launch | 1.0 | 1 | 80% | D17, synthesis §8 | No |
| F-P3 | "Why this number": the year detail links each amount to its inputs, rules and sources | Launch | 0.75 | 1 | 80% | Synthesis §5.1 #5 | No |
| F-P4 | Value labels: user-entered, administrator quote, rule-derived or app-estimated, with a valuation date | Launch | 1.0 | 1 | 80% | D6, D14 | No |
| F-P5 | Completeness: missing inputs show next to every result; no outcome strip until essential spending and a return are entered | Launch | 1.0 | 2 | 80% | Approval 1, walkthroughs | No |
| F-P6 | Unsupported cases: a clear warning when an input is outside the supported scope (for example, rental income and NIIT) | Launch | 0.5 | 2 | 80% | D17 | No |
| F-P7 | Notices on results and strategy cards: "hypothetical, for education, not advice" | Launch | 1.0 | 0.5 | 80% | D15 | **Yes** |
| F-P8 | Privacy controls: data export, data deletion, retention, encryption | Launch | 1.0 | 0.5 | 80% | D14, D17 | No |
| F-P9 | Printable or PDF plan report | Later | 0.5 | 1 | 50% | n/a | No |
| F-P10 | Calculation trace (text): for one timeline-year, every engine step in stage order, with rule / parameter ID, source, labeled inputs and output; every pass of the stage 7 loop; export as Markdown or CSV. "Why this number" opens it | Launch | 0.5 | 1 | 80% | Item 9b | No |
| F-P11 | Calculation trace flowchart: graph of values for one year, from one result back to what feeds it; stages fold; the tax loop shows as one "repeated N times" box | Later | 0.25 | 0.5 | 50% | n/a | No |
| F-P12 | Projected index for each indexed rule value (chained CPI, wage index, Medicare cost growth) from dated published projections, in place of the timeline inflation | Later | 1.0 | 0.5 | 50% | n/a | No |

Batch 9 approved December 1, 2026 (F-P9 Impact changed to 1). F-P10 and F-P11 added by item 9b (December 1, 2026, option A). F-P12 added by O-8 (December 1, 2026, option B).

## Launch features

<a id="f-p1"></a>
### F-P1 Rules with dates and sources

**Basis:** without dated rules, later years use wrong thresholds (for example, the senior deduction sunset).
**Links:** synthesis §5.1 #6, §8; D7; D11; D17; [§11](../11_rule_data.md).

**Requirements**
- F-P1.1 Every rule value the engine uses is rule data, not a constant in code. Each value has: parameter ID, value, tax / coverage / plan year it applies to, effective dates, jurisdiction, source link, source date, last-verified date and change risk ([§11.1](../11_rule_data.md#111-what-every-rule-value-stores)).
- F-P1.2 The parameter IDs are the `Cn-Pnn` IDs of the category tables. A new rule gets a new ID there first.
- F-P1.3 Rules with an end date in law (for example "Sunset 2028") stop on that date in projections.
- F-P1.4 For years after the newest published value, the engine uses the rule for future years set in [§11.4](../11_rule_data.md#114-values-for-future-years), and labels it.

**Acceptance criteria**
- F-P1.AC1 Every amount in a trace (F-P10) names at least one parameter ID or an input.
- F-P1.AC2 A projection to 2040 shows no enhanced senior deduction after 2028.

<a id="f-p2"></a>
### F-P2 Yearly rule update

**Basis:** limits change every year (many parameters are "Annual").
**Links:** D17 (regression tests for annual changes); synthesis §8; [§11.5](../11_rule_data.md#115-rule-updates).

**Requirements**
- F-P2.1 Each timeline result shows the rule version it used.
- F-P2.2 When a new rule set is published in the app, timelines recalculate and a notice lists the changed values and the timelines affected.
- F-P2.3 A rule set is used only after it passes the reference-case regression suite ([§11.5](../11_rule_data.md#115-rule-updates)).

**Acceptance criteria**
- F-P2.AC1 After a rule update, each timeline shows the new version and the notice; the user can see the old and new value of each changed parameter.

<a id="f-p3"></a>
### F-P3 "Why this number"

**Basis:** pillar 2 (approachable, not shallow). Walkthrough finding 4.
**Links:** synthesis §5.1 #5; F-E3; F-P10.

**Requirements**
- F-P3.1 Each amount in the year detail opens a short explanation: the inputs, the rule (with parameter ID and source) and the formula in words.
- F-P3.2 The explanation links to the full calculation trace for that year (F-P10).

**Acceptance criteria**
- F-P3.AC1 For case HY2, "why" on the credit amount names C5-P17 and C5-P21, the credit MAGI, the benchmark premium and the result.

<a id="f-p4"></a>
### F-P4 Value labels

**Basis:** the user sees which numbers come from the app.
**Links:** D6; D14; synthesis §3.3.

**Requirements**
- F-P4.1 Every input value has a provenance label: user-entered, statement or administrator quote, government-rule-derived, or app-estimated (D14).
- F-P4.2 Balances and quotes show their valuation or quote date.
- F-P4.3 A value that the user overrode (for example derived months, F-I3) shows "user override".

**Acceptance criteria**
- F-P4.AC1 Each value in the year detail of case HY2 shows one of the labels.

<a id="f-p5"></a>
### F-P5 Completeness

**Basis:** Boldin showed "99%" on default data. A result without key inputs is misleading.
**Links:** Approval 1; walkthroughs (§4.3); D8 (disclose incomplete inputs).

**Requirements**
- F-P5.1 Each result shows the missing inputs that affect it, next to the result.
- F-P5.2 The outcome strip (F-E4) is not shown until essential spending and a return (F-W4.6) are entered.
- F-P5.3 The app does not fill a missing input with a hidden default. The only pre-filled assumptions are inflation (item 8b) and the strictest rules for quick-start balance groups (F-H2.5, O-4). The only blank-input rules that change a result are a blank yield (counts as 0, F-W4.7) and a blank health-cost growth (grows with inflation, F-M13.3). All of these are labeled.

**Acceptance criteria**
- F-P5.AC1 A household with no essential spending sees year rows but no outcome strip, and a prompt to enter essential spending.

<a id="f-p6"></a>
### F-P6 Unsupported cases

**Basis:** stops a silently wrong answer.
**Links:** D17 (explicit handling of unsupported cases); D6; support matrix ([§8](../08_support_matrix.md)).

**Requirements**
- F-P6.1 When an input or situation is outside the supported scope (any matrix row at level L or O, or a case named "unsupported" in a feature), the app shows a clear warning on the affected years and results.
- F-P6.2 The warning says what is not modeled and what the user can do (for example, enter a value as user-entered).
- F-P6.3 The engine never invents a treatment for an unsupported input (D6).

**Acceptance criteria**
- F-P6.AC1 Entering rental income shows the NIIT unsupported warning in every year with rental income.

<a id="f-p7"></a>
### F-P7 Notices on results and strategy cards

**Basis:** needed, but D15 says notices alone do not settle the advice question.
**Links:** D15; D19; [§12](../12_advice_boundary.md).

**Requirements**
- F-P7.1 Results and strategy cards show a short notice: results are hypothetical, for education, and not advice.
- F-P7.2 The final wording needs the D19 legal review before public launch.

**Acceptance criteria**
- F-P7.AC1 The notice shows on the outcome strip, compare views and every strategy card.

<a id="f-p8"></a>
### F-P8 Privacy controls

**Basis:** a gate before real household data is used. F-P8.2 and F-P8.AC1 changed for the local-first architecture with no user accounts, approved December 2, 2026 (#53).
**Links:** D14; D17; Q50; [§13](../13_nonfunctional.md).

**Requirements**
- F-P8.1 The user can export all their data in an open format.
- F-P8.2 The user can delete all their PathCaster data on the device in one step.
- F-P8.3 Data has a stated retention period, and is encrypted in transit and at rest.
- F-P8.4 The app does not collect account credentials, full account numbers, beneficiary tax IDs, or diagnoses and health records (D14).
- F-P8.5 These controls must pass tests before any real household data is used, including in a beta (D14, D19).

**Acceptance criteria**
- F-P8.AC1 Export then delete: the export holds all households, timelines and inputs; after delete, the app shows no saved data on that device, and its stored data is gone, except what the stated retention rule keeps.

<a id="f-p10"></a>
### F-P10 Calculation trace (text)

**Basis:** analytical DIY users (D1); pillar 2; Pralana "Metric MRIs" (walkthroughs). Same line format as the reference cases, so it also helps check accuracy.
**Links:** item 9b; D11; F-E1.5; F-P3; [§14 Phase 3 handoff](../14_release_open_items.md#phase-3-handoff).

**Requirements**
- F-P10.1 For one timeline-year, the trace lists every engine step in stage order (D11 stages 1–8).
- F-P10.2 Each step shows: stage, rule or parameter ID, source, labeled inputs, and output.
- F-P10.3 Each pass of the stage 7 loop is listed.
- F-P10.4 The trace uses the same line format as the reference cases.
- F-P10.5 The user can export the trace as Markdown or CSV.
- F-P10.6 "Why this number" (F-P3) opens the trace at the step that made the amount.
- F-P10.7 The trace can be made on demand by re-running the year; storing traces for all years is not required (9b).

**Acceptance criteria**
- F-P10.AC1 The trace for case HY2-S lists each loop pass, and its final values equal the case's expected results.
- F-P10.AC2 The CSV export opens in a spreadsheet with one row for each step.

## Later and Out features

| Feature | At launch in its place | What the user sees | Reconsider when |
|---|---|---|---|
| [F-P9](#summary) Printable or PDF plan report | Data export (F-P8) and trace export (F-P10) | No report | Users ask for it (MaxiFi and others offer PDF and Excel export, per the walkthroughs) |
| [F-P11](#summary) Calculation trace flowchart | Text trace (F-P10) | Text trace only | Phase 4 design work is done for it (item 9b) |
| [F-P12](#summary) Own projected index for each indexed rule value | Indexed values grow with the timeline inflation (§11.4) | Label "projected with this timeline's inflation" | The gap between the chained CPI and the inflation pre-fill (C7-P08) is measured from an opened source and is material over a typical horizon, or the wage index or Part B premium growth differs materially |

Notes: accessibility, what-if speed, sign-in and storage are [§13](../13_nonfunctional.md) items or Phase 3 tech decisions.
