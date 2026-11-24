# Session handoff

**Project:** Retirement Planning App
**Last updated:** November 23, 2026
**Current phase:** Phase 2 — PRD discovery and product decisions (not yet PRD approval)
**Working scope:** United States retirement and tax system

## Current status

- Categories 1–8 have completed working passes. The broad catalog contains 76 strategy entries. Detailed research remains in `docs/research/categories/`.
- A cross-category synthesis and PRD-readiness review has been added at `docs/planning/cross_category_synthesis.md`. It consolidates category ownership, calculation dependencies, the proposed annual projection flow, shared data-contract requirements, a candidate first-release slice, market-research status and PRD decision gates.
- The consolidated priority register is `docs/planning/implementation_priorities.md`. All category priorities remain provisional, not approved release scope or engineering estimates.
- A PRD discovery / decision pass is at `docs/planning/prd_discovery_decision_pass.md`. The project owner dispositioned all of D1–D17 on November 23, 2026: D1–D12 and D14–D16 accepted (D16 as a deferral of the business-model choice), D17 accepted with modifications (formal target-user interviews and specialist legal reviews deferred to a later phase), and D13 (survivor / care scope) deferred to a later release. The canonical decision text is in `docs/planning/decisions_and_hypotheses.md`; do not restate it here.
- `docs/planning/open_questions.md` holds questions 1–52. Many are now fully or partially resolved, or deferred, by D1–D17 and are tagged inline; the disposition table at the end gives current status by question group.
- Domain category research is sufficiently complete for Phase 2 PRD discovery. Persona / market validation and deeper competitor workflow research remain incomplete. D17 defers formal interviews to a later phase, so whether Phase 1 is formally closed is an open owner question.
- The launch journeys are accepted (D2). The candidate first-release capability scope (PRD pass §5; synthesis §5.2, which predates D13) is still a working baseline, not an approved decision.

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

D1–D17 are all dispositioned. Next, carry out the validation and release work accepted in D17: competitor workflow walkthroughs; product / usability evaluation of baseline creation and recursive fork / compare; representative calculation reference cases; formula / boundary validation against dated primary sources and documented fixtures; regression tests; explicit unsupported-case handling; approval of launch journeys, branch semantics and support matrix; approval of annual calculation orchestration and outcome definitions; and privacy / security, export / deletion and retention controls before real household data is used. Formal interviews and specialist legal review are deferred; D17 states when to revisit them. D15's prohibited-activity boundary remains in force.

Record only explicitly accepted decisions in `docs/planning/decisions_and_hypotheses.md`; keep unresolved scope and evidence questions in `docs/planning/open_questions.md`. Under D17, competitor walkthroughs, representative calculation validation, usability evaluation and privacy / security controls are required, while formal interviews and specialist legal review are deferred and are not PRD-approval gates. Do not begin detailed implementation planning or treat provisional category priorities as committed scope.
