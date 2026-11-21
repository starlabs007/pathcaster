# Session handoff

**Project:** Retirement Planning App
**Last updated:** November 20, 2026
**Current phase:** Phase 1 — Domain research
**Working scope:** United States retirement and tax system

## Current status

- Categories 1–5 have completed working passes; see the strategy catalog index and detailed category documents.
- Categories 6–8 remain to be researched.
- The next research task is **Category 6 — Social Security and guaranteed income**, covering retirement and survivor benefit claiming, household coordination, pension commencement/elections, and annuity / guaranteed-income decisions.

## Context to preserve

- The P0 experience is a year-stepped, recursively forkable multi-timeline planning model.
- Category boundaries matter: Category 3 owns work-exit timing; Category 4 owns early asset access and bridge funding; Category 2 owns tax / MAGI calculations; Category 5 owns healthcare coverage, premiums, subsidies, HSA / medical funding, and Medicare transition; Category 6 owns Social Security / pension commencement and guaranteed-income choices; Category 7 owns withdrawal sequencing; Category 8 owns survivor / estate issues.
- Category 5 consumes Category 2 tax-return and program-specific income measures, but ACA Marketplace MAGI and Medicare IRMAA MAGI must not be treated as interchangeable.
- Category 5 consumes employment and coverage-transition facts from Category 3 and provides healthcare costs to Category 4 for bridge-funding projections.
- Keep verified facts, product recommendations, and unresolved questions distinct. Preserve source URLs and verification dates in category documents. Tax and benefit rules are time-sensitive; reverify before product use.

## Recommended files for the next session

1. `README.md` and `project/product_vision.md` for enduring product context.
2. `research/strategy_catalog_index.md` for category taxonomy and cross-links.
3. `research/categories/category_05_healthcare_planning.md` for the newest category and its relationships with Categories 2, 3, and 4.
4. `research/categories/category_04_early_retirement.md` and `research/categories/category_03_retirement_timing.md` for bridge and work-exit dependencies.
5. `planning/decisions_and_hypotheses.md` and `planning/open_questions.md` for current product context.

## Next step

Continue Category 6 using the same research structure used in Categories 1–5: objective, audience fit, boundaries, strategy inventory, detailed notes and modeling implications, priorities, triggers, inputs, calculation boundaries, source examples, conclusions, and primary sources with last-verified dates.
