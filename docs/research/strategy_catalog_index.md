# Strategy catalog index

**Scope:** United States retirement and tax system unless changed by the project owner.
**Status as of November 24, 2026:** Categories 1–8 have working passes; initial category taxonomy research is complete.

This file is a navigation index, not a substitute for the detailed category documents. Categories are navigation homes, not exclusive silos; cross-tag and link strategies where they affect multiple planning areas.

| # | Category | Objective / scope | Status | Detailed document |
|---|---|---|---|---|
| 1 | Accumulation and savings optimization | Contributions, account selection, savings rate, and building assets | Working pass complete | [Category 1](categories/category_01_accumulation.md) |
| 2 | Tax optimization | Tax-aware income, conversions, gains/losses, charitable distributions, and multi-year tax effects | Working pass complete | [Category 2](categories/category_02_tax_optimization.md) |
| 3 | Retirement timing and transition | Work-exit dates, phased retirement, transition cash flow, and household sequencing | Working pass complete | [Category 3](categories/category_03_retirement_timing.md) |
| 4 | Early retirement and bridge funding | Early access to assets and funding years before other account / healthcare milestones | Working pass complete | [Category 4](categories/category_04_early_retirement.md) |
| 5 | Healthcare planning | Employer coverage, COBRA, ACA Marketplace, HSA / medical spending, Medicare transition | Working pass complete | [Category 5](categories/category_05_healthcare_planning.md) |
| 6 | Social Security and guaranteed income | Social Security claiming / family benefits, employer pensions, and private lifetime-income / QLAC decisions | Working pass complete | [Category 6](categories/category_06_social_security_guaranteed_income.md) |
| 7 | Withdrawal and portfolio strategies | Portfolio-funded spending, withdrawal sequencing, retirement-income methods, allocation / rebalancing assumptions, and sequence-risk responses | Working pass complete | [Category 7](categories/category_07_withdrawal_portfolio_strategies.md) |
| 8 | Risk, protection, and legacy | Longevity, long-term care, survivor resilience, insurance / protection, incapacity, estate, and beneficiary planning | Working pass complete | [Category 8](categories/category_08_risk_protection_legacy.md) |


**Cross-category synthesis:** The consolidated ownership matrix, annual calculation dependencies, shared data-contract minimum and PRD-readiness assessment are maintained in [the cross-category synthesis](../planning/cross_category_synthesis.md). Use that document for integrated product planning; this index is the category navigation.

## Cross-category relationships

Cross-category ownership and handoffs are maintained in one place: the [ownership matrix, boundary clarifications and seams table](../planning/cross_category_synthesis.md#2-consolidated-category-ownership) in the cross-category synthesis (§2 and §4). Each category file's boundary section describes that category's side of each relationship.

## Catalog design convention

Each strategy should be represented as a structured, versioned record with applicable eligibility conditions, effective date / tax year, required inputs, potential effects, risks and limitations, dependencies, calculation capability, and primary references. Use cross-tags rather than duplicate strategy records. Distinguish catalog coverage from first-release calculation depth.

## Trigger types

Each category's "Trigger and timing classification" section uses its own detailed labels. Each label maps to one or more of these base types. A strategy may have more than one trigger type. The types support strategy discovery along the user's year-stepped planning paths; they do not prescribe the detailed timeline UI or implementation.

| Base type | Meaning | Examples |
|---|---|---|
| Continuous | Can be adjusted or evaluated across many years, or is a scenario input | Contribution rate, withdrawal rate, planning horizon |
| Age | Becomes available or changes at an age or for a birth cohort | Catch-up contributions, Medicare eligibility, RMD start |
| Condition / threshold | Depends on income, tax, filing status, account, plan, service, market or legal facts, or on crossing a threshold | IRMAA and ACA income thresholds, plan vesting rules, portfolio decline |
| Event | Becomes relevant after a work, life, household, coverage or care event | Leaving employment, marriage or death, loss of coverage, care need |
| Date / window | Tied to a calendar date, plan year, tax year or a time-limited window | Medicare enrollment periods, Roth conversion five-year clocks, plan-year deadlines |

## Category file template

Each category file uses these sections, with these names and in this order. Add a section only where the category has content for it. Do not add empty sections.

| # | Section | Required | Content |
|---|---|---|---|
| — | Header block | Yes | Status, Objective and Audience fit |
| 1 | Category boundary — what belongs here and what does not | Yes | Scope, and what other categories own |
| 2 | Strategy inventory | Yes | Numbered strategy table |
| 3 | Strategy notes and modeling implications | Yes | One note for each strategy |
| 4 | Trigger and timing classification | Yes | Category trigger labels, each with its base type (see [Trigger types](#trigger-types)) |
| 5 | Key inputs and calculation scope | Optional | Required inputs, and what the app calculates or explains |
| 6 | Proposed first-release prioritization | Yes | Priority 1 / 2 / 3 lists (working, not committed scope) |
| 7 | Modeling boundaries and safety controls | Optional | Safety rules for calculations, and a **Defer or refer** list |
| 8 | Rule concepts (United States) | Optional | How the rules work, without values |
| 9 | Parameters (United States) | Yes | `ID \| Parameter \| Value \| Year \| Source \| Change risk` |
| 10 | Category *n* conclusions | Yes | Summary of the category |
