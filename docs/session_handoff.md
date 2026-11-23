# Session handoff

**Project:** Retirement Planning App  
**Last updated:** November 23, 2026  
**Current phase:** Phase 2 — PRD discovery and product decisions (not yet PRD approval)  
**Working scope:** United States retirement and tax system

## Current status

- Categories 1–8 have completed working passes. The broad catalog contains 76 strategy entries. Detailed research remains in `docs/research/categories/`.
- A cross-category synthesis and PRD-readiness review has been added at `docs/planning/cross_category_synthesis.md`. It consolidates category ownership, calculation dependencies, the proposed annual projection flow, shared data-contract requirements, a candidate first-release slice, market-research status and PRD decision gates.
- The consolidated priority register is `docs/planning/implementation_priorities.md`. All category priorities remain provisional, not approved release scope or engineering estimates.
- A PRD discovery / decision pass is maintained at `docs/planning/prd_discovery_decision_pass.md`. **D1 (target users and product promise), D2 (three connected first-release journeys), D3 (household model), D4 (timeline / scenario semantics), D5 (time precision), D6 (data entry / account model), D7 (tax / jurisdiction), D8 (healthcare), and D9 (guaranteed income) were accepted as written by the project owner on November 23, 2026** and recorded in the decision log. D10–D17 remain pending owner review.
- Open questions 1–40 remain unresolved unless separately recorded; cross-category PRD questions 41–52 were added in `docs/planning/open_questions.md`.
- Domain category research is sufficiently complete to begin Phase 2 PRD discovery. Phase 1 should not be declared fully closed yet: persona / market validation and deeper competitor workflow research remain incomplete.
- The candidate first-release scope in the synthesis is a working baseline, not a user-approved decision. The PRD must resolve scope and launch journeys before implementation planning.

## Context to preserve

- The P0 experience is a year-stepped, recursively forkable multi-timeline planning model. Users can apply strategies at a year along a path, fork scenarios, and compare outcomes. Keep the base plan distinct from scenario descendants and make scenario changes reversible.
- The three pillars remain visuals-first, approachable without sacrificing analytical depth, and a fast what-if loop. Proposed category priorities are working recommendations, not approved release scope.
- Category boundaries matter: Category 1 owns accumulation and savings; Category 2 owns tax calculations and tax-aware income; Category 3 owns work-exit timing; Category 4 owns early asset access and bridge funding; Category 5 owns healthcare coverage, premiums, subsidies, HSA / medical funding, and Medicare transition; Category 6 owns Social Security / family benefits, pension commencement / payment elections, and private annuity / guaranteed-income comparisons; Category 7 owns portfolio withdrawals and retirement-income methods; Category 8 owns broader longevity, long-term-care, survivor resilience, insurance / protection, incapacity, estate, and beneficiary planning.
- Category 6 owns statutory Social Security survivor benefit calculations and plan-specific pension / annuity survivor payments. Category 8 defines the broader first-death / survivor household scenario and consumes those benefit cash flows.
- **Category 7 core calculation:** calculate the portfolio-funded spending gap after wages and Category 6 guaranteed-income streams, while consuming Category 5 healthcare costs and Category 2 tax results. Keep gross withdrawals, taxable distributions, tax liability, and after-tax spendable cash distinct.
- Category 7 compares user-selected withdrawal policies, account-type sequencing, cash reserves, guardrails, asset-allocation / rebalancing assumptions, and sustainability scenarios. It does not select securities, recommend personalized allocations, or calculate tax, Social Security, pension, healthcare, or early-access rules.
- **Category 8 is the event-and-readiness layer:** it supplies longevity horizons, care-cost shocks, first-death / incapacity assumptions, user-entered insurance proceeds, beneficiary context, and legacy goals. Category 6 supplies survivor benefit / payment amounts; Category 5 supplies healthcare coverage / premium effects; Category 2 calculates tax and transfer-tax consequences; Category 7 projects portfolio withdrawals and sustainability.
- **Cross-category calculation loop:** portfolio withdrawals can change taxable income and program-specific MAGI; MAGI can change taxes, ACA subsidies and later IRMAA premiums; changed taxes / premiums change the portfolio funding gap. One shared annual orchestrator / bounded solver must coordinate Categories 2, 5, and 7. Do not let each category independently gross-up or duplicate another category's calculation.
- Annual display does not mean annual-only date precision. Use month/day dates behind the timeline where eligibility, coverage, plan or tax rules require them.
- RMD gross distribution mechanics are Category 7; taxable income consequences are Category 2; beneficiary context is Category 8. Do not imply all inherited-account cases are supported until the scope is defined.
- Medicaid LTSS and estate recovery are state-administered and fact-sensitive. The app must not suggest asset transfers, trust arrangements, or other actions to qualify for public benefits without individualized elder-law advice.
- Beneficiary designations and asset ownership may control transfers independently of a will. Category 8 can provide a user-maintained inventory / review checklist, but must not make or change designations or infer legal outcomes.
- Preserve the distinction between verified facts, product recommendations, open hypotheses, and deferred decisions. Keep dated source URLs in category documents. Tax, benefit, insurance, Medicaid, and state-law assumptions require re-verification before user-facing calculations.

## Recommended files for the next session

1. `docs/README.md` for repository navigation and status.
2. `docs/planning/cross_category_synthesis.md` for category ownership, data handoffs, candidate release scope and PRD readiness.
3. `docs/planning/prd_discovery_decision_pass.md` for proposed product defaults, candidate launch journeys, explicit scope limits and PRD approval gates.
4. `docs/project/product_vision.md` for enduring product context and the P0 multi-timeline experience.
5. `docs/research/strategy_catalog_index.md` and category research files 01–08 for domain research.
6. `docs/planning/implementation_priorities.md`, `docs/planning/decisions_and_hypotheses.md` and `docs/planning/open_questions.md` for priorities, decision status and unresolved questions.
7. `docs/project/personas_and_market_observations.md`, `docs/research/competitor_landscape.md` and `docs/research/regulatory_considerations.md` for validation and boundary context.
8. `docs/archive/` only when source-preservation or historical context is needed.

## Next step

Continue the owner-review sequence with **D10 — Withdrawals and RMD scope** in `docs/planning/prd_discovery_decision_pass.md`. D9 establishes user-entered SSA statement / official-estimator amounts for relevant claiming dates and administrator-provided pension quotes with preserved dates and key payment terms; the full SSA earnings-record / PIA formula, automated pension calculations, live annuity quotes and product recommendations are deferred. Advanced auxiliary, divorced-spouse and survivor benefit calculations remain separate scope decisions. D4 establishes snapshot-based recursive scenario branches with no silent propagation; intentional descendant refresh / rebase and conflict handling remain to be designed. D5 establishes annual projections by default, date-precise events and selective transition-year monthly treatment without a full monthly engine. D6 establishes manual entry first, core account / tax / plan distinctions, ownership and provenance metadata, and defers aggregation / holdings-level analysis; the exact supported account matrix and field schema remain open. D7 establishes common-case federal tax estimates, separate AGI / taxable income / program-specific MAGI measures, no initial state-tax engine, and optional user-entered state-tax cash-flow assumptions with clear limitations. D8 establishes user-entered healthcare costs, conditional federal Marketplace PTC estimates, and dated Medicare / IRMAA estimates, while deferring plan recommendations, network / formulary ingestion and comprehensive state-assistance eligibility claims. Record only explicitly accepted decisions in `docs/planning/decisions_and_hypotheses.md`; keep unresolved scope and evidence questions in `docs/planning/open_questions.md`. Persona / workflow validation, competitor walkthroughs, representative calculation validation, and specialist legal / privacy review remain necessary before PRD approval. Do not begin detailed implementation planning or treat provisional category priorities as committed scope.
