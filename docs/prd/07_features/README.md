# §7 Features: scales, rules and area files

> Part of the [PathCaster PRD](../README.md). This file has the scoring scales and the rules for feature entries. The features are in the 8 area files below.

## Area files

| ID letter | Area | File | Rows |
|---|---|---|---|
| H, T | Household, accounts, timelines and scenarios | [household_timelines.md](household_timelines.md) | 17 |
| E | Annual engine, outcomes and display | [engine_outcomes.md](engine_outcomes.md) | 9 |
| I | Work timing and guaranteed income | [income_work_timing.md](income_work_timing.md) | 15 |
| X | Federal tax | [tax.md](tax.md) | 18 |
| M | Healthcare | [healthcare.md](healthcare.md) | 13 |
| S | Accumulation, early access and RMDs | [accumulation_access.md](accumulation_access.md) | 16 |
| W, G, L | Withdrawals, stress cases, strategy discovery, risk and legacy | [withdrawals_risk.md](withdrawals_risk.md) | 19 |
| P | Rule data, transparency and privacy | [rules_transparency.md](rules_transparency.md) | 12 |

Totals on December 1, 2026: 119 features (78 Launch, 24 Later, 17 Out). To count them again, use the commands in the [PRD README](../README.md#find-a-feature-with-grep).

## Scales (approved November 30, 2026)

- **Tier:** **Launch** (first release) / **Later** (planned, not first release) / **Out** (excluded by a decision, for example D13 or D15).
- **Reach (R):** share of target households (both D1 cohorts) that use the feature in their first planning quarter: 1.0 / 0.75 / 0.5 / 0.25 / 0.1. Basis: persona logic, stated for each feature.
- **Impact (I):** measured against the D2 journeys. 3 = a journey cannot finish without it. 2 = without it, the answer is materially wrong. 1 = clearly better accuracy or understanding. 0.5 = convenience. 0.25 = minimal.
- **Confidence (C):** 100% = accepted decision + opened primary source + reference case + user evidence. 80% = accepted decision or walkthrough evidence. 50% = hypothesis only. Below 50% = not scored, tier Later. The maximum now is 80%, because there are no user interviews yet (D17).
- **Required by:** the decision or approval that makes a feature Launch, whatever its score. "n/a" means the score alone sets the tier.
- **Advice:** **Yes** = the feature is near the D15 advice boundary. Each flagged feature is listed with its controls in [§12](../12_advice_boundary.md).
- For Out rows, R and I show the value if the feature were built.
- Effort and the full RICE rank are added in Phase 3, after the TDD (approval of November 30, 2026, option A). See [§14](../14_release_open_items.md#phase-3-handoff).

Method source: Intercom, [RICE: Simple prioritization for product managers](https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/) (Sean McBride, 2018). The scales above are adapted for a product with no users and no tech stack yet.

## How an area file is organized

1. A one-line header with a link back to the PRD index.
2. **Summary table.** One row for each feature in the area. Each row starts with `| F-` and the ID. **Only these rows start with `| F-`**, so a grep for `^| F-` finds each feature exactly once.
3. **Launch features.** One section for each feature, in ID order. Each section has a stable anchor (`<a id="f-x3"></a>`) and a heading that starts with `### F-X3`. The section has:
   - **Basis:** why the feature has its tier and scores.
   - **Links:** decisions, approvals, parameter IDs (`Cn-Pnn`), reference cases (`Rnn`, `HYn`) and the support-matrix row.
   - **Requirements:** numbered `F-X3.1`, `F-X3.2` and so on.
   - **Acceptance criteria:** numbered `F-X3.AC1`, `F-X3.AC2` and so on. A criterion that names a reference case means: the engine gives the expected result of that case.
4. **Later and Out features.** One table. It gives, for each feature, what the user gets at launch in its place, what the user sees as the limit, and when to reconsider it. This is the scoped-deferral rule in [open questions, process rules](../../foundation/planning/open_questions.md#process-rules).

## Rules for changing a feature

- **IDs are permanent.** Never reuse or renumber an ID. A dropped feature stays in its file with tier Out and the reason.
- **A new feature** gets the next free number in its area letter, a summary row and its section, in the same file. No other PRD file changes, unless it has an advice flag (add its ID to the §12 list).
- **A tier change** needs the project owner's approval. Change the row and the Basis, and give the approval date in the Basis. If the support level changes, change the one matching row in [§8](../08_support_matrix.md).
- **A delayed feature** (Launch → Later) keeps its section, anchor and IDs, with a `**Tier: Later.**` line under its heading, and gets a row in the Later and Out table. A Later or Out feature with a section must have this tier line ([format](../../workflow.md#delayed-feature-format)).
- **Steps for every feature change** (issue, impact, approval, pull request) and the checklist for the other layers: [feature-change workflow](../../workflow.md).
- **Values are not written in the PRD.** A requirement names the parameter ID (for example C2-P11). Values, years and sources are in the category `## Parameters (United States)` tables. A yearly value update changes only the category file.
- **Delivery status is not in the PRD.** "Built", "in progress" and release dates go in GitHub issues or milestones. The PRD changes only when a requirement changes.
- **Git history is the change log.** Do not add dated change notes to the text, except an approval date in the Basis.
- Feature IDs in the draft (H1, S5) get the `F-` prefix in the PRD (F-H1, F-S5), so that they are not confused with test household H1 or reference case IDs (decision of December 1, 2026).
