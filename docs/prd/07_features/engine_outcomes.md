# §7 Features: annual engine, outcomes and display (F-E)

> Part of the [PathCaster PRD](../README.md). Scales and entry rules: [07_features/README.md](README.md). Stage map and outcome rules in full: [§9–§10](../09_calculation_outcomes.md).

## Summary

| ID | Feature | Tier | R | I | C | Required by | Advice |
|---|---|---|---|---|---|---|---|
| F-E1 | Shared annual projection: D11 stages 1–8. Tax and withdrawals repeat until they are stable. Tax is a cost in the same year (4c) | Launch | 1.0 | 3 | 80% | D11, Approvals 4a, 4c | No |
| F-E2 | Non-convergence status: the year is marked and explained, with a provisional or conservative result and no "plan succeeds" claim | Launch | 0.1 | 2 | 80% | D11 | No |
| F-E3 | Year detail: wages, other income, spending, health costs, tax, withdrawals, contributions and balances, each shown separately, with gross, taxable and net amounts | Launch | 1.0 | 3 | 80% | Synthesis §5.1 #3, Approval 1 | No |
| F-E4 | Outcome strip: essential coverage, desired coverage, first shortfall and depletion year, ending assets against an optional target. Shown for each timeline and in compares | Launch | 1.0 | 3 | 80% | D12, Approval 5a | No |
| F-E5 | After depletion: the projection continues to the end of the horizon, shortfall is shown (essential first), and there is no borrowing | Launch | 0.5 | 2 | 80% | Approval 4d | No |
| F-E6 | Today's or future dollars, with a toggle and a label on each amount | Launch | 1.0 | 1 | 80% | Approval 5b | No |
| F-E7 | Timeline charts: balances, and income against spending, by year | Launch | 1.0 | 1 | 80% | Vision §1, pillar 1 (visuals first) | No |
| F-E8 | Next-year tax settlement: year N tax is paid in year N+1 | Later | 1.0 | 0.5 | 50% | n/a | No |
| F-E9 | A single success score or "probability of success" | Out | 1.0 | 0.5 | 50% | n/a | No |

## Launch features

<a id="f-e1"></a>
### F-E1 Shared annual projection

**Basis:** all results come from this projection.
**Links:** D11; Approvals 4a, 4c ([§9](../09_calculation_outcomes.md#9-annual-calculation-orchestration)); synthesis §3.1; cases HY1–HY7, HY2-S (solved withdrawal).

**Requirements**
- F-E1.1 One shared projection layer calculates every timeline-year in the 8 D11 stages, in the order of the [§9 stage map](../09_calculation_outcomes.md#91-stage-map). No category feature runs its own loop.
- F-E1.2 Stages 5 and 6 (tax and withdrawals) repeat until the result is stable or the iteration limit is reached (stage 7).
- F-E1.3 Year N tax is a cash cost in year N (4c).
- F-E1.4 Each result keeps its calculation status and the input set that produced it (D11), and its rule version (F-P2).
- F-E1.5 Each calculation step writes a trace record (item 9b; see F-P10 and [§14 Phase 3 handoff](../14_release_open_items.md#phase-3-handoff)).
- F-E1.6 The engine is deterministic: the same inputs and rule version give the same result.

**Acceptance criteria**
- F-E1.AC1 Cases HY1–HY7 and HY2-S give their expected results.
- F-E1.AC2 Running the same timeline twice gives identical results and traces.

<a id="f-e2"></a>
### F-E2 Non-convergence status

**Basis:** few years will not converge, but those results would be wrong without this. Reach is a guess; credit-cliff years may raise it; TDD tests will show the real rate.
**Links:** D11.

**Requirements**
- F-E2.1 A year that does not reach the stability tolerance is marked and explained in that year.
- F-E2.2 The app does not label the result exact and does not silently use the last iteration. It shows a labeled provisional range or a conservative shortfall, or asks the user to simplify the assumptions (D11).
- F-E2.3 A timeline with a non-converged year cannot show any "plan succeeds" statement.
- F-E2.4 Solver, tolerance and iteration cap are set in the TDD (D11).

**Acceptance criteria**
- F-E2.AC1 A test timeline built to cross the credit income ceiling (C5-P18) back and forth shows the non-converged mark and explanation in that year (fixture defined in the TDD).

<a id="f-e3"></a>
### F-E3 Year detail

**Basis:** journey A is "done" when the user sees the year-by-year baseline.
**Links:** synthesis §5.1 #3; Approval 1; D12 (gross, taxable and after-tax kept apart); F-P3.

**Requirements**
- F-E3.1 For each timeline-year, the year detail shows wages, other income, spending (essential and desired), health costs, income tax, payroll and self-employment tax, withdrawals, contributions and balances as separate lines.
- F-E3.2 Each income and withdrawal line shows gross, taxable and net amounts where they differ.
- F-E3.3 Required distributions are shown apart from spending withdrawals (D10).
- F-E3.4 The tax line is labeled "tax for this year, paid by next April" (4c).
- F-E3.5 The year detail opens in future dollars (5b).
- F-E3.6 Each amount links to "Why this number" (F-P3).

**Acceptance criteria**
- F-E3.AC1 The year detail for case HY2 shows each line of the case with the same amounts.

<a id="f-e4"></a>
### F-E4 Outcome strip

**Basis:** journey C is "done" when the user sees coverage, shortfall and depletion.
**Links:** D12; Approval 5a ([§10](../09_calculation_outcomes.md#10-outcome-definitions)); F-T5; F-P5.

**Requirements**
- F-E4.1 Each timeline shows a fixed strip of 4 measures: (1) essential coverage: years at 100% out of all years; (2) desired coverage: the same; (3) first shortfall year and depletion year, or "none"; (4) ending assets against the optional user target.
- F-E4.2 Every compare view shows the same strip, with deltas (F-T5).
- F-E4.3 Each measure links to the years that it counts.
- F-E4.4 The strip shows only after essential spending and a return (F-W4.6) are entered (F-P5.2).
- F-E4.5 There is no single score (D12, F-E9).

**Acceptance criteria**
- F-E4.AC1 For a timeline with a shortfall in 2 of 30 years, measure 1 shows "28 of 30 years" and links to the 2 years.

<a id="f-e5"></a>
### F-E5 After depletion

**Basis:** only plans that deplete use it. Without it, the later years would be wrong or missing.
**Links:** Approval 4d; D12 (portfolio depletion, annual shortfall).

**Requirements**
- F-E5.1 After the depletion year, the projection continues to the end of the horizon.
- F-E5.2 Guaranteed income continues. Spending that is not funded is shortfall: essential first, then discretionary.
- F-E5.3 Balances stay at $0. There is no borrowing and no negative balance.
- F-E5.4 The depletion year is marked on the timeline.

**Acceptance criteria**
- F-E5.AC1 A timeline that depletes in year N shows every year to the horizon end, with $0 balances and the shortfall split into essential and discretionary.

<a id="f-e6"></a>
### F-E6 Display dollars

**Basis:** makes amounts across decades easy to compare.
**Links:** Approval 5b ([§10.3](../09_calculation_outcomes.md#103-display-dollars)).

**Requirements**
- F-E6.1 The engine calculates in future (nominal) dollars in all cases.
- F-E6.2 Charts, the outcome strip and compare views show today's dollars by default. A toggle changes them to future dollars.
- F-E6.3 The year detail and the tax view open in future dollars.
- F-E6.4 Every amount has a label that tells which dollars it is.
- F-E6.5 The conversion uses the timeline's inflation assumption.

**Acceptance criteria**
- F-E6.AC1 With 2.0% inflation, a $10,000 amount 10 years from now shows as about $8,203 in today's dollars, with the label, and as $10,000 after the toggle.

<a id="f-e7"></a>
### F-E7 Timeline charts

**Basis:** shows the position and the choices visually (pillar 1).
**Links:** vision §1 (pillar 1); Phase 4 design.

**Requirements**
- F-E7.1 Each timeline has a chart of balances by year and a chart of income against spending by year.
- F-E7.2 Shortfall years and the depletion year are visible on the charts.
- F-E7.3 Charts follow F-E6 for dollars.

**Acceptance criteria**
- F-E7.AC1 The chart values for a year equal the year-detail values for that year (after dollar conversion).

## Later and Out features

| Feature | At launch in its place | What the user sees | Reconsider when |
|---|---|---|---|
| [F-E8](#summary) Next-year tax settlement | Same-year tax (4c) | Tax label "tax for this year, paid by next April" | Users or tests show that the cash timing misleads (ProjectionLab settles next year: [ProjectionLab help, "Why is tax withheld different from tax owed?"](https://projectionlab.com/help/tax-withheld-vs-tax-owed), opened December 2, 2026) |
| [F-E9](#summary) Single success score | The 4-measure strip (F-E4) | No score | Never in this form (D12). A future probability must disclose its model (D12, F-W6) |

Notes: the fast what-if loop (pillar 3) is a non-functional requirement in [§13](../13_nonfunctional.md). Monte Carlo is F-W6; export is F-P8 and F-P9.
