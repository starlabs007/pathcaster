# PathCaster — Project Knowledge Base

This repository contains the working product definition, U.S. retirement-domain research, cross-category planning decisions, and session continuity notes for PathCaster, a personal retirement-planning application serving conventional pre-retirees and FIRE planners.

## Start here

1. [`session_handoff.md`](session_handoff.md) — current status and next work item.
2. [`foundation/product_vision.md`](foundation/product_vision.md) — product vision, P0 UX, project sequence, and initial product hypotheses.
3. [`foundation/research/strategy_catalog_index.md`](foundation/research/strategy_catalog_index.md) — eight-category taxonomy and detailed category navigation.
4. [`foundation/planning/cross_category_synthesis.md`](foundation/planning/cross_category_synthesis.md) — cross-category integration reference: category ownership, data dependencies, candidate release scope and release sequence.
5. [`foundation/planning/decisions_and_hypotheses.md`](foundation/planning/decisions_and_hypotheses.md) — canonical text of all accepted and deferred decisions, plus remaining hypotheses.
6. [`foundation/planning/open_questions.md`](foundation/planning/open_questions.md) — unresolved product and integration questions.
   Also in `foundation/planning/`: [`calculation_reference_cases.md`](foundation/planning/calculation_reference_cases.md) — hand-checked D17 calculation reference cases (2026 values): rule cases and household-year cases.
7. [`prd/README.md`](prd/README.md) — the PRD (approved December 1, 2026): index, approval record, feature grep commands and the rules for keeping it current.
8. [`foundation/research/personas_and_market_observations.md`](foundation/research/personas_and_market_observations.md), [`foundation/research/competitor_landscape.md`](foundation/research/competitor_landscape.md) and [`foundation/research/regulatory_considerations.md`](foundation/research/regulatory_considerations.md) — validation and boundary context.
9. [`foundation/research/glossary.md`](foundation/research/glossary.md) — short definitions of the finance and project terms, with owner categories and sources.

## Repository map

```text
foundation/              Inputs to the PRD: they change only when facts or decisions change
  product_vision.md      Product vision
  research/              Domain research, market research, category index and glossary
    categories/          One detailed file per strategy category
  planning/              Integration reference, decisions, open questions, calculation reference cases
prd/                     PRD: index, product, journeys, support matrix, calculation, rules, advice, gates
  07_features/           Features by area (one file per area; one grep-able row per feature)
archive/                 History: original handoff, PRD discovery pass, PRD-readiness review, implementation priorities
session_handoff.md       Compact continuity document
```

## Research and planning status

| Area | Status |
|---|---|
| Phase 1 — Domain research | Closed by D18 (November 23, 2026); persona and competitor validation carried forward |
| Phase 2 — App refinement and PRD | Closed December 1, 2026: PRD approved and merged to `dev` (PR #28) in [`prd/`](prd/README.md); product decisions are in the [decision log](foundation/planning/decisions_and_hypotheses.md) |
| Phase 3 — Tech stack and TAD / TDD | Not started; starts with the tech stack decision, then the Phase 3 handoff list in [PRD §14](prd/14_release_open_items.md) |
| Category 1 — Accumulation and savings optimization | Working pass complete |
| Category 2 — Tax optimization | Working pass complete |
| Category 3 — Retirement timing and transition | Working pass complete |
| Category 4 — Early retirement and bridge funding | Working pass complete |
| Category 5 — Healthcare planning | Working pass complete |
| Category 6 — Social Security and guaranteed income | Working pass complete |
| Category 7 — Withdrawal and portfolio strategies | Working pass complete |
| Category 8 — Risk, protection, and legacy | Working pass complete |
| Cross-category synthesis | Added November 21, 2026; reorganized as the integration reference November 24, 2026 |
| Persona / market validation | Preliminary hypotheses; formal target-user interviews deferred to a later phase by D17 |
| Competitor landscape | Initial scan complete; D17 walkthroughs (desk review of 8 products, 3 hands-on runs) in `foundation/research/competitor_walkthroughs.md` (November 29, 2026) |
| PRD discovery / decision pass | Archived November 24, 2026; drafted November 21, 2026. Decision status is in the [decision log](foundation/planning/decisions_and_hypotheses.md); accepted validation work pending |
| PRD | Approved December 1, 2026 (PR #28 merged to `dev`): D17 approvals 1–5, 119 scored features, open items O-1 to O-9 and review findings 1–19 closed. Effort and RICE rank are done in Phase 3 |

The eight category catalogs contain **76 strategy entries**. Catalog inclusion does not imply first-release calculation support.

## Documentation and research rules

- **Facts vs. conclusions:** category research should distinguish verified rules, product implications, recommendations, and open questions.
- **Time-sensitive rules:** tax limits, thresholds, and benefit rules are historical snapshots with verification dates. Recheck primary sources before product implementation or user-facing calculations.
- **Dates:** all dates are Pacific time (America/Los_Angeles), the owner's time zone, not UTC. Convert a UTC timestamp before writing it as a date.
- **No implied approval:** a proposed priority or hypothesis is not a confirmed product decision unless recorded as such.
- **Cross-category ownership:** use the strategy index, category boundary sections, and cross-category synthesis to avoid duplicated calculations or conflicting ownership.
- **Shared calculation contracts:** use explicit person, account, scenario, effective-period, gross/taxable/net, provenance, and rule-version context for cross-category values.
- **Cite a source for every factual claim:** Prefer primary sources (IRS, SSA, Medicare.gov, CMS, peer-reviewed research) over blogs.
- Keep CONCEPTS (how a strategy works, its trade-offs) separate from PARAMETERS (dollar limits, tax brackets, ages, percentages). Give every parameter its value, the year it applies to, and its source.
- Say when the experts disagree (e.g., safe withdrawal rates) instead of choosing one answer.
- Mark anything likely to change soon (pending legislation, annual adjustments).

## Scope and disclaimer

The research assumes the U.S. retirement and tax system. It is product research, not tax, legal, investment, or financial advice. Regulatory boundaries require qualified legal review.
