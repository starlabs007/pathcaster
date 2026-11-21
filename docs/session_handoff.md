# Session handoff

**Project:** Retirement Planning App
**Last updated:** November 20, 2026
**Current phase:** Phase 1 — Domain research
**Working scope:** United States retirement and tax system

## Current status

- Categories 1–6 have completed working passes; see the strategy catalog index and detailed category documents.
- Categories 7–8 remain to be researched.
- The next research task is **Category 7 — Withdrawal and portfolio strategies**, covering retirement withdrawal sequencing across taxable / tax-deferred / Roth accounts, portfolio withdrawals and sustainable spending methods, sequence-of-returns risk, cash reserves / bucket approaches, and dynamic spending guardrails.

## Context to preserve

- The P0 experience is a year-stepped, recursively forkable multi-timeline planning model.
- Category boundaries matter: Category 1 owns accumulation and savings; Category 2 owns tax calculations and tax-aware income; Category 3 owns work-exit timing; Category 4 owns early asset access and bridge funding; Category 5 owns healthcare coverage, premiums, subsidies, HSA / medical funding, and Medicare transition; Category 6 owns Social Security / family benefits, pension commencement / payment elections, and private annuity / guaranteed-income comparisons; Category 7 owns portfolio withdrawal sequencing and retirement-income methods; Category 8 owns broader longevity, long-term-care, survivor, estate, and beneficiary planning.
- Category 6 supplies Social Security, pension, and annuity income dates / amounts to Category 7. Category 7 selects and models the portfolio withdrawal approach; it must not recalculate Social Security, pension, or annuity benefit entitlements.
- Category 6 consumes work-exit and future covered-earnings assumptions from Category 3, supplies benefit and guaranteed-income cash flows to Categories 2, 4, 5, and 7, and leaves tax calculations to Category 2.
- Category 6 calculates statutory Social Security survivor benefits and plan-specific pension / annuity survivor payments; Category 8 owns broader survivor balance-sheet, insurance, long-term-care, and estate strategy.
- Keep verified facts, product recommendations, and unresolved questions distinct. Preserve source URLs and verification dates in category documents. Tax and benefit rules are time-sensitive; reverify before product use.

## Recommended files for the next session

1. `README.md` and `project/product_vision.md` for enduring product context.
2. `research/strategy_catalog_index.md` for category taxonomy and cross-links.
3. `research/categories/category_06_social_security_guaranteed_income.md` for the newest category and its relationships with Categories 2–5 and 7–8.
4. `research/categories/category_03_retirement_timing.md` for work-exit and future-earnings dependencies.
5. `research/categories/category_05_healthcare_planning.md` for Medicare / IRMAA interactions.
6. `planning/decisions_and_hypotheses.md` and `planning/open_questions.md` for current product context.

## Next step

Continue Category 7 using the same research structure used in Categories 1–6: objective, audience fit, boundaries, strategy inventory, detailed notes and modeling implications, priorities, triggers, inputs, calculation boundaries, source examples, conclusions, and primary sources with last-verified dates.
