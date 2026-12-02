# PRD approval record

> Part of the [PathCaster PRD](README.md). This file defines the approval names that PRD files cite (for example "Approval 4", "Review 2 P1-03") and lists the batch and release-level approvals. A single feature change records its approval in its GitHub issue and in the feature's Basis ([feature-change workflow](../workflow.md#steps)).

The PRD uses these approval names. Each was approved by the project owner, one item at a time, with an options table.

| Name | Date | What it decided | Recorded in |
|---|---|---|---|
| Outline; layout | November 30, 2026; December 1, 2026 | 15 sections + traceability; then split into this file set (layout A: links by ID, no global feature list, no values in the PRD) | [README.md](README.md) |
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
