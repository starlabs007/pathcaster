# §5–§6 User journeys, household and the timeline tree

> Part of the [PathCaster PRD](README.md). This file has the launch journeys (D17 approval 1) and the household, account and branch rules (D17 approval 2). The features that build them are in [§7](07_features/README.md).

## 5. User journeys

D2 sets three connected journeys for the first release. Approval 1 (November 30, 2026) adds the launch flow and the point at which each journey is "done". D2 text is in the [decision log](../foundation/planning/decisions_and_hypotheses.md); it is not repeated here.

| Journey | User question | Launch flow | Done when the user can… | Main features |
|---|---|---|---|---|
| **A. Readiness** | "Can I retire, and when?" | Quick-start baseline → first projection → change one or two work-exit years → compare | See the year-by-year baseline, and compare 2 or more work-exit choices for each adult | F-H2, F-T1, F-E3, F-I1, F-T5 |
| **B. Scenario** | "What changes if I take a different path?" | Fork at a year → change assumptions or apply a supported strategy → compare with the parent → keep, change or undo | See the divergence year, what changed, and the yearly and whole-horizon deltas | F-T2, F-T5, F-T6, F-T9, F-G2 |
| **C. Sustainability** | "Can the plan fund my spending in bad times?" | Open a timeline → see essential and desired coverage → run a named stress case → inspect the changed years | See coverage, shortfall and depletion (D12) under the base and stress cases | F-E4, F-E5, F-W1, F-W5 |

### 5.1 Quick-start baseline (approval 1, option A)

The first projection needs only about 12 fields. The user adds detail later. A missing field shows "not entered". The field list is in [F-H2](07_features/household_timelines.md#f-h2).

**Why:** walkthrough finding 8 shows 3 to 250+ inputs across products. ProjectionLab accepts round totals; Boldin's paid tier lists 250+ inputs. A quick start gives a fast first result (pillar 3). The cost is that early results are rough, so the app must show missing inputs clearly ([F-P5](07_features/rules_transparency.md#f-p5)).

**Rejected:** option B, full setup first (all D6 account details before the first result).

### 5.2 Rules for all journeys

- Each step a user takes is reversible (D4, F-T9).
- No journey step tells the user what to choose (D15). Journeys end when the user can **see** the answer, not when the app gives a recommendation.
- Return and inflation are user assumptions (D15). The return field starts blank; inflation is pre-filled from one dated official source (item 8b, [F-W4](07_features/withdrawals_risk.md#f-w4)).

## 6. Household, accounts and the timeline tree

### 6.1 Household

D3 sets the household structure. In short: 1 or 2 adults, each with their own dates, income, coverage, accounts and horizon. Dependents only for tax-family size. Features: [F-H1](07_features/household_timelines.md#f-h1), [F-H5](07_features/household_timelines.md#f-h5). Survivor and first-death cases are deferred (D13).

### 6.2 Accounts

D6 sets the account model. The supported types, the one-owner rule and the stored fields are in [F-H4](07_features/household_timelines.md#f-h4). The support level of each account type is in [§8](08_support_matrix.md#household-and-accounts).

### 6.3 Facts and plan choices

Approval 2b (November 30, 2026, option A) splits inputs into two classes:

| Class | Examples | Where it lives | What an edit does |
|---|---|---|---|
| **Facts** about today | Birth dates; current balances with valuation date; SSA statement amounts; account owner and type | One household profile, shared by all timelines | Updates all timelines, with a notice that lists them ([F-H3](07_features/household_timelines.md#f-h3)) |
| **Plan choices** | Work-exit year; spending; claim age; conversions; return and inflation | Each timeline | Follows the branch rules in §6.4 |

A timeline can test a different value for a fact ("what if my balance were 20% lower") only as an explicit local override.

**Classification rule** (O-5, option A, approved December 1, 2026). The TDD data model applies this rule to every field and keeps the full list. The PRD changes only if the rule changes.

1. **Fact:** a value about today or the past that a document can confirm (a statement, tax return, quote or birth record).
2. **Plan choice:** a value about the future that the user selects or assumes.
3. If the class is not clear, the input is a plan choice, because a plan choice never changes other timelines (D4).

Hard cases:

| Input | Class |
|---|---|
| Current wage | Fact. Future raises and the work-exit year are plan choices |
| SSA statement amounts; pension or annuity quote amount | Fact. Claim age and pension start date are plan choices |
| Pension tax-free amount and cost (F-I10.4); IRA, Roth and taxable basis | Fact |
| Married or not, and filing status (F-H1.5); state; dependents | Fact |
| Future self-employment earnings (F-I2), contribution rates, spending | Plan choice |
| Coverage today | Fact. Coverage and premiums in future years are plan choices |
| Planning horizon, return, inflation, COLA, withdrawal order | Plan choice |

**Rejected:** B, every input per timeline (a typo fix needs a refresh in each child); C, every input shared (breaks D4).

### 6.4 Timeline tree and branch rules

D4 sets the core semantics:
  - a primary timeline
  - recursive forks by calendar year
  - each fork records its parent, fork year and an inherited snapshot
  - parent edits never silently rewrite children
  - local overrides are visible
  - scenario actions are named and reversible.

Approval 2 (November 30, 2026) closes the open parts of Q42:

| Item | Rule (approved option) | Feature |
|---|---|---|
| **2a** Parent edited after a fork | Child keeps its snapshot. It shows a "parent changed" badge with the list of changes. "Refresh from parent" re-applies the child's own changes on the new parent. If both changed the same input, the user picks (option A) | [F-T7](07_features/household_timelines.md#f-t7) |
| **2b** Facts and plan choices | Facts shared; plan choices per timeline (§6.3) (option A) | [F-H3](07_features/household_timelines.md#f-h3) |
| **2c** Delete a timeline with children | Archive with undo. The user picks: archive with all children, or move children up to the parent (the archived timeline's changes join each child's changes; divergence years are set again by 2d). The primary timeline cannot be archived (option A) | [F-T8](07_features/household_timelines.md#f-t8) |
| **2d** Child edit that takes effect before its fork year | Allowed. The divergence year moves back to the first affected year, with a notice. Rule: **divergence year = the earliest year with a local change** (option A) | [F-T6](07_features/household_timelines.md#f-t6) |

**Example (2d).** Beta forks from Baseline at 2033. The user changes beta's retirement to age 62, which takes effect in 2030. Beta's divergence year moves to 2030, with the notice "Beta now differs from Baseline from 2030." Beta keeps its other changes. Its children are checked by the same rule.

**Later:** automatic rebase (parent edits flow into children with no refresh) is [F-T10](07_features/household_timelines.md#later-and-out-features), until research shows users need it (D4).

### 6.5 Shared entities

The PRD needs a consistent identity, time, ownership, provenance and scenario model, not one full schema (synthesis §3.4). The entities are listed in synthesis §3.4; the minimum data contract for every shared value is synthesis §3.3. The TDD defines the schemas ([§14 Phase 3 handoff](14_release_open_items.md#phase-3-handoff)).
