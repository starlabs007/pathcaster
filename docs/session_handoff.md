# Session handoff

**Project:** Retirement Planning App
**Last updated:** November 20, 2026
**Current phase:** Phase 1 — Domain research
**Working scope:** United States retirement and tax system

## Current status

- Categories 1–8 have completed working passes. The initial eight-category strategy taxonomy is now covered; see the strategy catalog index and detailed category documents.
- The next recommended task is a **cross-category synthesis and PRD-readiness review**. Reconcile overlapping concepts, confirm calculation ownership and category data handoffs, consolidate strategy records / priorities, and decide which unresolved items must be settled before Phase 2.
- Phase 1 also calls for persona / market segmentation and competitor research. Confirm whether those deliverables are sufficiently complete before declaring Phase 1 closed.

## Context to preserve

- The P0 experience is a year-stepped, recursively forkable multi-timeline planning model. Users can apply strategies at a year along a path, fork scenarios, and compare outcomes.
- The three pillars remain visuals-first, approachable without sacrificing analytical depth, and a fast what-if loop. Proposed category priorities are working recommendations, not approved release scope.
- Category boundaries matter: Category 1 owns accumulation and savings; Category 2 owns tax calculations and tax-aware income; Category 3 owns work-exit timing; Category 4 owns early asset access and bridge funding; Category 5 owns healthcare coverage, premiums, subsidies, HSA / medical funding, and Medicare transition; Category 6 owns Social Security / family benefits, pension commencement / payment elections, and private annuity / guaranteed-income comparisons; Category 7 owns portfolio withdrawals and retirement-income methods; Category 8 owns broader longevity, long-term-care, survivor resilience, insurance / protection, incapacity, estate, and beneficiary planning.
- Category 6 owns statutory Social Security survivor benefit calculations and plan-specific pension / annuity survivor payments. Category 8 defines the broader first-death / survivor household scenario and consumes those benefit cash flows.
- **Category 7 core calculation:** calculate the portfolio-funded spending gap after wages and Category 6 guaranteed-income streams, while consuming Category 5 healthcare costs and Category 2 tax results. Keep gross withdrawals and after-tax spendable cash distinct.
- Category 7 compares user-selected withdrawal policies, account-type sequencing, cash reserves, guardrails, asset-allocation / rebalancing assumptions, and sustainability scenarios. It does not select securities, recommend personalized allocations, or calculate tax, Social Security, pension, healthcare, or early-access rules.
- **Category 8 is the event-and-readiness layer:** it supplies longevity horizons, care-cost shocks, first-death / incapacity assumptions, user-entered insurance proceeds, beneficiary context, and legacy goals. Category 6 supplies survivor benefit / payment amounts; Category 5 supplies healthcare coverage / premium effects; Category 2 calculates tax and transfer-tax consequences; Category 7 projects portfolio withdrawals and sustainability.
- Category 8 should not draft legal documents, interpret estate / Medicaid law, determine insurance claims or eligibility, recommend insurance products, or calculate estate / gift taxes. State law and program rules require effective dates and qualified professional review.
- Medicaid LTSS and estate recovery are state-administered and fact-sensitive. The app must not suggest asset transfers, trust arrangements, or other actions to qualify for public benefits without individualized elder-law advice.
- Beneficiary designations and asset ownership may control transfers independently of a will. Category 8 can provide a user-maintained inventory / review checklist, but must not make or change designations or infer legal outcomes.
- Preserve the distinction between verified facts, product recommendations, open hypotheses, and deferred decisions. Keep dated source URLs in category documents. Tax, benefit, insurance, Medicaid, and state-law assumptions require re-verification before user-facing calculations.

## Recommended files for the next session

1. `docs/README.md` and `docs/project/product_vision.md` for enduring project context and agreed project sequence.
2. `docs/research/strategy_catalog_index.md` for the completed eight-category taxonomy and cross-category ownership.
3. `docs/research/categories/category_01_accumulation.md` through `category_08_risk_protection_legacy.md` for the detailed category research.
4. `docs/planning/decisions_and_hypotheses.md` and `docs/planning/open_questions.md` for current hypotheses and unresolved product questions.
5. `docs/archive/` and earlier handoff material only when source-preservation or historical context is needed.

## Next step

Perform a cross-category synthesis: identify duplicated / overlapping strategy records, confirm ownership of shared inputs and outputs (especially tax, healthcare, survivor, RMD / inherited-account, and portfolio calculations), consolidate the Priority 1/2/3 proposals into a candidate first-release scope, and identify the open questions that must be resolved for the PRD. Then verify completion of persona / market segmentation and competitor research before moving to Phase 2 — app refinement and PRD.
