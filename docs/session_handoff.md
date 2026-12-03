# Session handoff

**Project:** PathCaster
**Last updated:** December 1, 2026
**Current phase:** Phase 3 — tech stack decision (in progress; TD-001 architecture accepted December 2, 2026, see `docs/tdd/README.md`), then TAD / TDD. Phase 2 closed: the PRD was approved and merged to `dev` on December 1, 2026 (PR #28). Phase 1 closed by D18
**Working scope:** United States retirement and tax system

## Current status

- Categories 1–8 have completed working passes. The broad catalog contains 76 strategy entries. Detailed research remains in `docs/foundation/research/categories/`.
- `docs/foundation/planning/cross_category_synthesis.md` is the cross-category integration reference: category ownership, calculation dependencies, the annual projection flow, data contracts, candidate first-release scope, release sequencing and scope rules. Its November 21 PRD-readiness history is in `docs/archive/prd_readiness_review_2026-11-21.md`. The former priority register is archived at `docs/archive/implementation_priorities.md`. All category priorities remain provisional, not approved release scope or engineering estimates.
- The PRD discovery / decision pass is archived at `docs/archive/prd_discovery_decision_pass.md` (history and rationale only). The project owner dispositioned all of D1–D17 on November 23, 2026: D1–D12 and D14–D16 accepted (D16 as a deferral of the business-model choice), D17 accepted with modifications (formal target-user interviews and specialist legal reviews deferred to a later phase), and D13 (survivor / care scope) deferred to a later release. Two follow-up decisions were added the same day: D18 closes Phase 1, and D19 sets when specialist legal review is required. The canonical decision text is in `docs/foundation/planning/decisions_and_hypotheses.md`; do not restate it here.
- `docs/foundation/planning/open_questions.md` holds questions 1–53. It groups them into open / partly open and closed; status tags name the closing decisions.
- Domain category research is sufficiently complete for Phase 2 PRD discovery. Persona / market validation and deeper competitor workflow research remain incomplete. D18 closes Phase 1 and carries these items forward: competitor walkthroughs continue under D17, and formal interviews stay deferred.
- The launch journeys are accepted (D2). The candidate first-release capability scope (synthesis §5.2, moved there from the archived PRD pass §5) is still a working baseline, not an approved decision.
- **PRD (approved and merged to `dev` December 1, 2026, PR #28):** `docs/prd/`. Start at `docs/prd/README.md` (index, grep commands, rules for keeping it current; the approval record is `docs/prd/approvals.md`). It holds the five D17 approvals (journeys, branch semantics, support matrix, orchestration, outcomes), assumptions A1–A12 (closed, in the reference cases), and 119 features (78 Launch, 24 Later, 17 Out) with tier, Reach / Impact / Confidence and advice flags. Effort and the full RICE rank are Phase 3 work. New parameters C7-P08 (inflation pre-fill, SSA 2026 Trustees Report) and C7-P09 to C7-P11 (return reference panel) are in Category 7. Open items O-1 to O-9 were closed on December 1, 2026, one at a time (PRD §15.1 has each decision). They added parameters C2-P29 to C2-P32 (self-employment tax, 2026 Schedule SE) and reference case R12. A PRD review on December 1, 2026 found 19 items; all were fixed before the merge (commits "Review #n"; the PRD approval record lists the owner choices). The fixes added the Social Security earnings test (C6-P23, case R13), payroll tax on wages (F-X17, C2-P33 to C2-P35, case R14), the employer-coverage-offer question for the premium tax credit (F-M3.7), a yield input for interest and dividends (F-W4.7, F-X2.4), and a health-cost growth assumption (F-M13, research references C5-P23 and C5-P24). The owner also named the **reference-panel input** pattern (PRD §11.3): future-assumption inputs start blank, with a panel of dated sources, nothing pre-selected and no "use this" button; the inflation pre-fill is the one approved exception.
- The November 24, 2026 docs cleanup review is complete (November 25, 2026). New reference tables: key ages, trigger types and the category file template in `docs/foundation/research/strategy_catalog_index.md`; the working event catalog in `docs/foundation/planning/cross_category_synthesis.md` §4.1; and `docs/foundation/research/glossary.md`.

## Context to preserve

- P0 experience and the three pillars: `docs/foundation/product_vision.md` §1 and §1.1. Category priorities are working recommendations, not approved release scope.
- Category ownership and handoffs: `docs/foundation/planning/cross_category_synthesis.md` §2 and §4. Check them before you assign a calculation to a category.
- Annual calculation coordination: D11. Date precision behind the annual timeline: D5.
- Advice boundary, including Medicaid, legal and beneficiary limits: D15 and the Category 8 "Modeling boundaries and safety controls" section.
- Preserve the distinction between verified facts, product recommendations, open hypotheses, and deferred decisions. Keep dated source URLs in category documents. Tax, benefit, insurance, Medicaid, and state-law assumptions require re-verification before user-facing calculations.

## Recommended files for the next session

Follow the reading order in `docs/README.md` ("Start here"). For the D17 validation work, the most relevant are the decision log, open questions and the cross-category synthesis. Use `docs/foundation/research/glossary.md` for finance terms. Use `docs/archive/` only when source-preservation or historical context is needed.

## Next step

**Resume point (December 1, 2026):** branch `dev`. PR #28 (`docs/prd-draft` → `dev`) is merged (merge commit cf2aad1), so Phase 2 is closed. The owner's second PRD review (`docs/prd/review_report_2026-12-01.md`, 9 findings) is fixed on branch `docs/prd-review-2` (PR into `dev`); after it merges the PRD has 119 features (78 / 24 / 17) and cases R01–R15. All dates in the docs are Pacific time.

1. Phase 3, step 1: tech stack decision.
2. Phase 3, step 2: TAD / TDD, starting from the Phase 3 handoff list in PRD §14 (Effort and the full RICE rank, calculation trace record, solver, data model, rule data store, stress-case paths, performance budget, privacy and security design, test suite). Proposal: the TDD mirrors the 8 feature areas of PRD §7.
3. Later D17 gates stay open: usability evaluation, regression tests and fixtures, privacy / security controls (PRD §14).

Specialist legal review timing: D19. Record only explicitly accepted decisions in `docs/foundation/planning/decisions_and_hypotheses.md`; keep unresolved questions in `docs/foundation/planning/open_questions.md`. Do not begin detailed implementation planning or treat provisional category priorities as committed scope.
