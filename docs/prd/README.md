# PathCaster PRD

> Product requirements for the first release of PathCaster. Start here. This file is §1 (document control) and the index. Each topic is in one file; open only the file you need.

## 1. Document control

| Item | Value |
|---|---|
| Status | **Approved** by the project owner December 1, 2026 (PR #28 merged to `dev`). Phase 3 may start |
| Date | Drafted and approved December 1, 2026 |
| Dates | All dates in the PRD and the docs are Pacific time (America/Los_Angeles), the owner's time zone. A date is the local date of the event, not the UTC date (review P3-01) |
| Jurisdiction | United States, federal rules only (D7) |
| Owner | Project owner (approves each change of scope, tier or approved rule) |
| Builds on | [Decision log](../foundation/planning/decisions_and_hypotheses.md) D1–D19; [cross-category synthesis](../foundation/planning/cross_category_synthesis.md); [calculation reference cases](../foundation/planning/calculation_reference_cases.md); [competitor walkthroughs](../foundation/research/competitor_walkthroughs.md); the category research files |
| Not in scope | Tax, legal, investment or financial advice. This is product research ([§12](12_advice_boundary.md)) |

### Approval record

The PRD uses these approval names. Each was approved by the project owner, one item at a time, with an options table.

| Name | Date | What it decided | Recorded in |
|---|---|---|---|
| Outline; layout | November 30, 2026; December 1, 2026 | 15 sections + traceability; then split into this file set (layout A: links by ID, no global feature list, no values in the PRD) | This file |
| Scales; 2b | November 30, 2026 | Tier + Reach / Impact / Confidence; all features scored with "Required by"; Effort and RICE rank in Phase 3 | [07_features/README.md](07_features/README.md) |
| A1–A12 | November 30, 2026 | Calculation assumptions closed | [Reference cases](../foundation/planning/calculation_reference_cases.md#assumptions-and-unverified-items) |
| Approval 1 | November 30, 2026 | Launch journeys and quick start | [§5](05_journeys_household.md#5-user-journeys) |
| Approval 2 (2a–2d) | November 30, 2026 | Branch semantics, facts profile | [§6](05_journeys_household.md#64-timeline-tree-and-branch-rules) |
| Approval 3 (3a–3e) | November 30, 2026 | Support matrix | [§8](08_support_matrix.md) |
| Approval 4 (4a–4d) | November 30, 2026 | Stage map; account order; same-year tax; after depletion | [§9](09_calculation_outcomes.md#9-annual-calculation-orchestration) |
| Approval 5 (5a–5b) | November 30, 2026 | Outcome strip; display dollars | [§10](09_calculation_outcomes.md#10-outcome-definitions) |
| Batches 1–9; 7a | November 30 – December 1, 2026 | Feature tiers and scores; 457(b) split | [§7 area files](07_features/README.md#area-files) |
| O-1 to O-9 | December 1, 2026 | Open items found while writing the draft: filing statuses, self-employment tax, pension tax-free part, quick-start groups, fact / plan rule, HSA premiums, blank return, future indexed values, accessibility | [§15.1](14_release_open_items.md#151-items-found-while-writing-this-draft) |
| Item 8b | December 1, 2026 | Return blank + reference panel; inflation pre-filled; COLA follows inflation | [F-W4](07_features/withdrawals_risk.md#f-w4), [§11.3](11_rule_data.md#113-assumption-reference-sources) |
| Review findings 1–19 | December 1, 2026 | PRD review: owner choices for 1–7 (earnings test B; payroll tax A; employer offer A; yield A; health-cost growth as a reference-panel input, no pre-fill; quick-start Roth B; current-employer plan A); fixes 8–19. New features F-I15, F-X17, F-M12, F-M13 | Each feature's Basis; [§11.3 reference-panel input](11_rule_data.md#pattern-reference-panel-input); git commits "Review #n" |
| Review 2 (P1-01 to P3-02) | December 1, 2026 | Owner's second review ([review_report_2026-12-01.md](../archive/review_report_2026-12-01.md)), all 9 findings fixed. Choices: SEP / SIMPLE IRAs as account types (P1-03 A); designated Roth withdrawals calculated (P1-01 A); Medicare status and premium-free Part A end the credit (P2-01 A); in-service flag at all ages (P1-02 B); AMT a Later feature with a launch label (P2-04 A). Dates are Pacific (P3-01). New feature F-X18; cases R04-e, R13-d, R15 | Each feature's text; git commits "Review 2 …" |
| Item 9b | December 1, 2026 | Text calculation trace Launch; flowchart Later; trace record in TDD | [F-P10](07_features/rules_transparency.md#f-p10), [§14](14_release_open_items.md#phase-3-handoff) |
| PRD approval (G-1) | December 1, 2026 | Owner approved the whole PRD; PR #28 merged to `dev`; Phase 2 closed and Phase 3 may start | [§14 G-1](14_release_open_items.md) |

## Where to find a topic

| § | Topic | File |
|---|---|---|
| 1 | Document control, index | This file |
| 2–4 | Problem and promise; target users; goals, non-goals, success measures | [02_product.md](02_product.md) |
| 5–6 | User journeys; household, accounts and the timeline tree (branch rules) | [05_journeys_household.md](05_journeys_household.md) |
| 7 | Features: scales and rules | [07_features/README.md](07_features/README.md) |
| 7 | Features by area (8 files) | See the ID table below |
| 8 | Support matrix: calculated / user-entered / education / later / out | [08_support_matrix.md](08_support_matrix.md) |
| 9–10 | Annual calculation stage map and rules; outcome definitions and display dollars | [09_calculation_outcomes.md](09_calculation_outcomes.md) |
| 11 | Rule data, change risk, inflation and return sources | [11_rule_data.md](11_rule_data.md) |
| 12 | Advice boundary and flagged features | [12_advice_boundary.md](12_advice_boundary.md) |
| 13 | Non-functional requirements (NF-n) | [13_nonfunctional.md](13_nonfunctional.md) |
| 14–15 | Release gates; Phase 3 handoff; open questions (O-n) and deferred items | [14_release_open_items.md](14_release_open_items.md) |

The approved outline had a traceability appendix. Under layout A, each feature holds its own links (decisions, parameters, reference cases, matrix row), so there is no separate appendix to keep in step.

## Feature IDs and files

| ID letter | Area | File |
|---|---|---|
| F-H, F-T | Household, accounts, timelines and scenarios | [07_features/household_timelines.md](07_features/household_timelines.md) |
| F-E | Annual engine, outcomes and display | [07_features/engine_outcomes.md](07_features/engine_outcomes.md) |
| F-I | Work timing and guaranteed income | [07_features/income_work_timing.md](07_features/income_work_timing.md) |
| F-X | Federal tax | [07_features/tax.md](07_features/tax.md) |
| F-M | Healthcare | [07_features/healthcare.md](07_features/healthcare.md) |
| F-S | Accumulation, early access and RMDs | [07_features/accumulation_access.md](07_features/accumulation_access.md) |
| F-W, F-G, F-L | Withdrawals, stress cases, strategy discovery, risk and legacy | [07_features/withdrawals_risk.md](07_features/withdrawals_risk.md) |
| F-P | Rule data, transparency and privacy | [07_features/rules_transparency.md](07_features/rules_transparency.md) |

Other ID types used in the PRD: `Dn` decisions and `Qn` questions ([planning/](../foundation/planning/)); `Cn-Pnn` parameters (category files); `Rnn`, `HYn` reference cases; `An` assumptions; `NF-n` non-functional requirements (§13); `G-n` release gates and `O-n` open items (§14–§15); `F-X3.2` a requirement and `F-X3.AC1` an acceptance criterion of a feature.

## Find a feature with grep

Every feature has **exactly one** row that starts with `| F-` and its ID. Each Launch feature also has one heading that starts with `### F-` and its ID. Run these from the repository root.

```sh
# All features, one line each (file, ID, name, tier, scores, advice)
grep -rn "^| F-" docs/prd/07_features/

# Count them
grep -rh "^| F-" docs/prd/07_features/ | wc -l

# One feature's summary row (the space after the ID stops F-X1 matching F-X10)
grep -rn "^| F-X1 " docs/prd/07_features/

# One feature's requirements and acceptance criteria (Launch features)
grep -rn -A 40 "^### F-X1 " docs/prd/07_features/

# Features by tier
grep -rn "^| F-.*| Launch |" docs/prd/07_features/
grep -rn "^| F-.*| Later |" docs/prd/07_features/
grep -rn "^| F-.*| Out |" docs/prd/07_features/

# Features with an advice flag
grep -rn "^| F-.*| \*\*Yes\*\* |$" docs/prd/07_features/

# Every place in the docs that names a feature, parameter or decision
grep -rnw "F-X1" docs/
grep -rnw "C2-P11" docs/
grep -rnw "D15" docs/prd/
```

To see where an ID is defined and every place that cites it, grouped by layer, run `python3 tools/docs_check.py trace F-X1`. Before a pull request, run `python3 tools/docs_check.py check` (CI runs it too). See [Traceability](../README.md#traceability).

A heading section ends at the next `<a id=` line, so `-A 40` may show part of the next feature. To read one feature in full, open its file at the anchor, for example [07_features/tax.md#f-x1](07_features/tax.md#f-x1).

## Rules for keeping the PRD current

These rules keep each change small, so that documentation changes do not hide the code changes in a pull request.

1. **One home for each fact.** A fact is written in one file. Other files link to it by ID. Decisions stay in the decision log; parameter values stay in the category tables; reference cases stay in their file.
2. **Values are not written in the PRD.** Requirements name parameter IDs. A yearly limit update changes only a category file.
3. **Delivery status is not in the PRD.** "Built", "in progress" and release dates go in GitHub issues or milestones. Building a feature as written changes no PRD file.
4. **A changed feature changes its area file.** If its support level changes, change the one matching row in §8 in the same commit. If its advice flag changes, change the §12 list.
5. **IDs are permanent.** Never renumber or reuse a feature, requirement, criterion, NF or O ID. A dropped feature stays with tier Out and a reason.
6. **Stable anchors.** Feature anchors (`<a id="f-x1"></a>`) do not change when a heading changes. Link to features by anchor.
7. **Git history is the change log.** Do not add dated change notes, except the approval date of a tier or rule change.
8. **Approval.** A change of scope, tier or an approved rule needs the project owner's approval before it is merged. Follow the [feature-change workflow](../workflow.md): the approval is given in the issue, and the Basis names the date and the issue number.

Feature-entry rules in detail: [07_features/README.md](07_features/README.md#rules-for-changing-a-feature). Finance terms: [glossary](../foundation/research/glossary.md).
