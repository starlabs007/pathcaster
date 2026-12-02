# PRD-readiness review (November 21, 2026)

> **Archived November 24, 2026.** These sections were moved from `planning/cross_category_synthesis.md` (findings #15 and #26). They record the assessment before the D1–D19 decisions. The current reference is [`cross_category_synthesis.md`](../foundation/planning/cross_category_synthesis.md), and the canonical decision text is in [`decisions_and_hypotheses.md`](../foundation/planning/decisions_and_hypotheses.md). Section numbers are the original synthesis numbers. This file is history only. Do not update it.

## 1. Executive assessment

The eight category working passes provide broad domain coverage: **76 strategy entries** across accumulation, tax, retirement timing, early access, healthcare, guaranteed income, portfolio withdrawals, and risk / legacy planning. Their repeated boundary sections establish a generally consistent ownership model.

The project is ready to move from category research into **PRD discovery and decision-making**, but it is not yet ready for a finalized PRD or implementation commitment. The remaining work is primarily product integration and scope selection:

1. Define the shared household, person, account, income, expense, and scenario model.
2. Specify the annual projection sequence and resolve tax / healthcare / withdrawal feedback loops.
3. Decide which complete user journeys and calculation slices constitute the first release.
4. Resolve how much couple / survivor capability is required at launch.
5. Define simulation outputs, temporal precision, source governance, and regulatory boundaries.
6. Validate personas, user needs, and competitor positioning beyond the current preliminary documents.

**Readiness judgment:** Domain research is sufficiently mature to begin Phase 2 PRD work. The first-release scope, calculation contracts, platform, simulation method, business model, and legal posture remain open. They must be treated as explicit PRD decisions or recorded deferrals, not silently inferred from category priorities.

**Status update (November 23, 2026):** this assessment is the November 21 record. Items 1–5 and the open areas named in the readiness judgment have since been dispositioned as D1–D17. Item 6 is partly accepted and partly deferred by D17: competitor walkthroughs and product / usability evaluation proceed, and formal interviews are deferred to a later phase. D18 then closed Phase 1 with these items carried forward.

### 1.1 Cross-category findings

- The eight category boundaries are broadly coherent and should be retained.
- Categories are calculation and strategy ownership boundaries, not separate products or independent projection engines.
- The year-stepped, recursively forkable multi-timeline experience remains the foundational P0 requirement.
- A shared household projection engine must coordinate category-owned calculations and maintain one authoritative state per person, account, year, and scenario path.
- Annual display does not remove the need for month/day precision in underlying rules and events.
- Tax, healthcare, account access, guaranteed income, and portfolio withdrawal calculations must have explicit inputs, outputs, provenance, and effective dates.
- Category Priority 1 lists are individually sensible but collectively too broad to become an unfiltered first-release scope.
- The current persona and competitor documents are useful starting hypotheses, not sufficient validation to close Phase 1.

---

## 5. Consolidated candidate release scope (moved part)

### 5.3 Dependency-driven scope decisions

Three scope dependencies need explicit resolution before the candidate becomes a committed release:

- **First-death capability:** Category 8 places a basic first-death scenario in its proposed Priority 1, while Category 6 places automated survivor benefit scenarios in Priority 2. Either promote a narrow, validated survivor calculation into the initial scope or limit the first release to user-entered survivor benefit assumptions and clearly label the result. Do not imply statutory entitlement calculations exist when they do not. *(Deferred by D13: no first-death / survivor projections in the initial release.)*
- **RMD / inherited-account coverage:** define which owner types, account types and beneficiary classes are supported. Category 7's basic RMD scope is not sufficient to imply comprehensive inherited-account distribution logic. Category 8 should provide beneficiary context; Category 2 handles tax. *(Bounded by D10: validated original-owner lifetime cases only; the supported-case matrix remains open, see Q44.)*
- **Tax / healthcare / withdrawal coordination:** an annual projection with withdrawals and income-sensitive healthcare costs is not complete until the feedback loop in [synthesis §3.2](../foundation/planning/cross_category_synthesis.md#32-the-tax--healthcare--withdrawal-feedback-loop) is specified and tested. *(Contract accepted as D11; representative calculation tests remain required.)*

## 6. Simulation and outcome semantics

Settled by **D12**: launch with a deterministic annual projection and a small named library of inspectable stress cases; Monte Carlo, stochastic success probabilities and rolling historical backtests are not launch dependencies. D12 also defines essential- and desired-spending coverage, annual shortfall, after-tax spendable cash, portfolio depletion and ending assets / legacy target as separate measures, with no opaque success score. Any future probability output must disclose its model, assumptions, sample / horizon and success definition. See the decision log for the canonical text.

---

## 7. Personas, market, and competitor research readiness

### 7.1 Existing work

The current persona document identifies six plausible segments: 5–10-year pre-retirees, FIRE planners, late starters / catch-up planners, self-employed / small-business owners, analytical DIY optimizers, and couples with different ages or work plans.

The competitor scan names Boldin, ProjectionLab, MaxiFi, Pralana, Empower, provider calculators such as Fidelity, and FIRECalc. It correctly identifies that visuals and what-if planning alone are unlikely to differentiate the product. A possible strategy-discovery layer is recorded as a hypothesis.

### 7.2 Assessment

These documents are **preliminary, not completion evidence** for the Phase 1 market-research requirements. The persona file says its segments are hypotheses; the competitor table is a compact feature / positioning scan and does not establish validated user demand, comparative workflows, accessibility, trust, onboarding, or willingness to pay.

### 7.3 Recommended validation — status

The November 21 recommendations, with their status under the D-decisions:

- Select two primary personas for first-release design — **done by D1** (conventional pre-retirees and FIRE planners); the others remain secondary test cases.
- Conduct problem / workflow interviews with conventional pre-retirees and FIRE planners, including couples and self-employed / late-start cases — **deferred to a later phase by D17**.
- Test whether users understand, want and trust recursively forked timelines versus conventional scenario comparisons — **accepted under D17** as product / usability evaluation without formal target-user interviews.
- Conduct task-based competitor walkthroughs using a common set of retirement questions and scenarios — **accepted under D17**.
- Recheck competitor features and pricing when the business-model decision is made — **carried forward by D16 and D17**; the current competitor document is a dated snapshot.
- Test the differentiation hypothesis against real user problems — **open**; depends on the deferred interviews.

Phase 1 was closed by **D18** on November 23, 2026, with these validation items carried forward.

---

## 9. PRD readiness: decision register (moved part)

### 9.1 Decisions required during PRD discovery / approval — status

Each decision area from the November 21 register now maps to a recorded decision:

| # | Decision area | Recorded as | Still open |
|---|---|---|---|
| 1 | Target user and launch promise | D1, D2 | Cohort validation (deferred interviews, D17) |
| 2 | Release boundary | D2; per-category limits in D6–D10, D13 | Detailed capability matrix (Q1, Q2) |
| 3 | Household model | D3; survivor scope deferred by D13 | — |
| 4 | Timeline semantics | D4 | Rebase / refresh and conflict UX |
| 5 | Temporal precision | D5 | Event catalog |
| 6 | Annual calculation orchestration | D11 | Solver parameters (TAD / TDD) |
| 7 | Account model | D6, D10 | Supported account / plan matrix; RMD case matrix |
| 8 | Tax scope | D7 | — |
| 9 | Healthcare scope | D8 | Benchmark data maintenance; source governance |
| 10 | Guaranteed-income scope | D9; survivor benefits deferred by D13 | Advanced household benefit cases (Q18) |
| 11 | Simulation and outcomes | D12 | — |
| 12 | Data strategy | D6, D14 | Technical controls, retention periods, vendors |
| 13 | Platform and UX | D14 | Progressive disclosure and timeline UX balance (Q6) |
| 14 | Business model and advice posture | D16, D15 | Business model choice (legal review timing set by D19) |
| 15 | Validation plan | D17, D19 | Deferred interviews; legal review before public launch (D19) |

## 10. Recommended next steps

Superseded. The current next step is maintained in `docs/session_handoff.md`.

## 11. Source documents reviewed (as of November 21, 2026)

- `project/product_vision.md`
- `project/personas_and_market_observations.md`
- `research/strategy_catalog_index.md`
- `research/competitor_landscape.md`
- `research/initial_sources.md` (since redistributed into the documents that cite its sources)
- `research/regulatory_considerations.md`
- `research/categories/category_01_accumulation.md` through `category_08_risk_protection_legacy.md`
- `planning/decisions_and_hypotheses.md`
- `planning/implementation_priorities.md`
- `planning/open_questions.md`
- `session_handoff.md`
