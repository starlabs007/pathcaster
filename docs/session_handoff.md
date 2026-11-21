# Session handoff

**Project:** Retirement Planning App
**Last updated:** November 20, 2026
**Current phase:** Phase 1 — Domain research
**Working scope:** United States retirement and tax system

## Current status

- Categories 1–7 have completed working passes; see the strategy catalog index and detailed category documents.
- Category 8 — Risk, protection, and legacy — remains to be researched.
- The next research task is **Category 8**, covering longevity, long-term care, survivor and household resilience, insurance / protection, estate, and beneficiary planning. Respect Category 6's ownership of statutory Social Security survivor benefits and plan-specific pension / annuity survivor payments.

## Context to preserve

- The P0 experience is a year-stepped, recursively forkable multi-timeline planning model. Users can apply strategies at a year along a path, fork scenarios, and compare outcomes.
- The three pillars remain visuals-first, approachable without sacrificing analytical depth, and a fast what-if loop. Proposed category priorities are working recommendations, not approved release scope.
- Category boundaries matter: Category 1 owns accumulation and savings; Category 2 owns tax calculations and tax-aware income; Category 3 owns work-exit timing; Category 4 owns early asset access and bridge funding; Category 5 owns healthcare coverage, premiums, subsidies, HSA / medical funding, and Medicare transition; Category 6 owns Social Security / family benefits, pension commencement / payment elections, and private annuity / guaranteed-income comparisons; Category 7 owns portfolio withdrawals and retirement-income methods; Category 8 owns broader longevity, long-term-care, survivor, insurance, estate, and beneficiary planning.
- **Category 7 core calculation:** calculate the portfolio-funded spending gap after wages and Category 6 guaranteed-income streams, while consuming Category 5 healthcare costs and Category 2 tax results. Keep gross withdrawals and after-tax spendable cash distinct.
- Category 7 compares user-selected withdrawal policies, account-type sequencing, cash reserves, guardrails, asset-allocation / rebalancing assumptions, and sustainability scenarios. It does not select securities, recommend personalized allocations, or calculate tax, Social Security, pension, healthcare, or early-access rules.
- Category 2 calculates the tax effects of Category 7's gross withdrawals; Category 4 supplies account access restrictions; Category 5 supplies healthcare cost and premium effects; Category 6 supplies guaranteed-income cash flows; Category 8 supplies relevant longevity, survivor, care-cost, and legacy assumptions.
- Category 7's RMD calculation is a gross distribution requirement, not a spending recommendation. Use effective-dated birth-cohort and account rules; Category 2 owns taxable-income consequences. Reverify the applicable age / account rules against current IRS primary sources before implementation.
- Preserve the distinction between verified facts, product recommendations, open hypotheses, and deferred decisions. Keep dated source URLs in category documents. Tax, benefit, and investment-related source assumptions require re-verification before user-facing calculations.

## Recommended files for the next session

1. `docs/README.md` and `docs/project/product_vision.md` for enduring project context.
2. `docs/research/strategy_catalog_index.md` for the eight-category taxonomy and cross-category ownership.
3. `docs/research/categories/category_07_withdrawal_portfolio_strategies.md` for the newest category and its dependencies.
4. `docs/research/categories/category_06_social_security_guaranteed_income.md` for guaranteed-income and survivor payment handoffs.
5. `docs/research/categories/category_05_healthcare_planning.md` and `docs/research/categories/category_02_tax_optimization.md` for healthcare / MAGI and tax interactions.
6. `docs/planning/decisions_and_hypotheses.md` and `docs/planning/open_questions.md` for product hypotheses and unresolved questions.

## Next step

Begin Category 8 using the same category-document structure: objective, audience fit, boundaries, strategy inventory, detailed notes and modeling implications, proposed priorities, triggers, inputs, calculation boundaries, modeling / safety controls, source examples, conclusions, and primary sources with last-verified dates. Explicitly distinguish Category 8's broader survivor and legacy scope from Category 6's statutory benefit and plan-payment calculations.
