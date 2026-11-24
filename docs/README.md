# PathCaster — Project Knowledge Base

This repository contains the working product definition, U.S. retirement-domain research, cross-category planning decisions, and session continuity notes for PathCaster, a personal retirement-planning application serving conventional pre-retirees and FIRE planners.

## Start here

1. [`session_handoff.md`](session_handoff.md) — current status and next work item.
2. [`project/product_vision.md`](project/product_vision.md) — product vision, P0 UX, project sequence, and initial product hypotheses.
3. [`research/strategy_catalog_index.md`](research/strategy_catalog_index.md) — eight-category taxonomy and detailed category navigation.
4. [`planning/cross_category_synthesis.md`](planning/cross_category_synthesis.md) — consolidated category ownership, data dependencies, candidate release scope, and PRD-readiness assessment.
5. [`planning/prd_discovery_decision_pass.md`](planning/prd_discovery_decision_pass.md) — rationale for decisions D1–D17, launch journeys, scope boundaries, and validation gates (dispositioned November 23, 2026).
6. [`planning/decisions_and_hypotheses.md`](planning/decisions_and_hypotheses.md) — canonical text of accepted and deferred decisions (D1–D17), plus remaining hypotheses.
7. [`planning/open_questions.md`](planning/open_questions.md) — unresolved product and integration questions.
8. [`planning/implementation_priorities.md`](planning/implementation_priorities.md) — consolidated candidate priorities (provisional).
9. [`project/personas_and_market_observations.md`](project/personas_and_market_observations.md), [`research/competitor_landscape.md`](research/competitor_landscape.md) and [`research/regulatory_considerations.md`](research/regulatory_considerations.md) — validation and boundary context.

## Repository map

```text
project/                 Product vision and persona context
research/                Domain research and category index
  categories/            One detailed file per strategy category
planning/                Synthesis, decisions, open questions, priorities
archive/                 Original handoff preserved unchanged
session_handoff.md       Compact continuity document
```

## Research and planning status

| Area | Status |
|---|---|
| Phase 1 — Domain research | Closed by D18 (November 23, 2026); persona and competitor validation carried forward |
| Category 1 — Accumulation and savings optimization | Working pass complete |
| Category 2 — Tax optimization | Working pass complete |
| Category 3 — Retirement timing and transition | Working pass complete |
| Category 4 — Early retirement and bridge funding | Working pass complete |
| Category 5 — Healthcare planning | Working pass complete |
| Category 6 — Social Security and guaranteed income | Working pass complete |
| Category 7 — Withdrawal and portfolio strategies | Working pass complete |
| Category 8 — Risk, protection, and legacy | Working pass complete |
| Cross-category synthesis | Working synthesis added November 21, 2026 |
| Persona / market validation | Preliminary hypotheses; formal target-user interviews deferred to a later phase by D17 |
| Competitor landscape | Initial scan complete; deeper workflow and pricing validation needed |
| PRD discovery / decision pass | Drafted November 21, 2026; D1–D17 dispositioned November 23, 2026 (D13 deferred; D17 accepted with modifications); accepted validation work pending |
| PRD | Not yet approved or implementation-ready |

The eight category catalogs contain **76 strategy entries**. Catalog inclusion does not imply first-release calculation support.

## Documentation and research rules

- **Facts vs. conclusions:** category research should distinguish verified rules, product implications, recommendations, and open questions.
- **Time-sensitive rules:** tax limits, thresholds, and benefit rules are historical snapshots with verification dates. Recheck primary sources before product implementation or user-facing calculations.
- **No implied approval:** a proposed priority or hypothesis is not a confirmed product decision unless recorded as such.
- **Cross-category ownership:** use the strategy index, category boundary sections, and cross-category synthesis to avoid duplicated calculations or conflicting ownership.
- **Shared calculation contracts:** use explicit person, account, scenario, effective-period, gross/taxable/net, provenance, and rule-version context for cross-category values.
- **Cite a source for every factual claim:** Prefer primary sources (IRS, SSA, Medicare.gov, CMS, peer-reviewed research) over blogs.
- Keep CONCEPTS (how a strategy works, its trade-offs) separate from PARAMETERS (dollar limits, tax brackets, ages, percentages). Give every parameter its value, the year it applies to, and its source.
- Say when the experts disagree (e.g., safe withdrawal rates) instead of choosing one answer.
- Mark anything likely to change soon (pending legislation, annual adjustments).

## Scope and disclaimer

The research assumes the U.S. retirement and tax system. It is product research, not tax, legal, investment, or financial advice. Regulatory boundaries require qualified legal review.
