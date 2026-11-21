# Strategy catalog index

**Scope:** United States retirement and tax system unless changed by the project owner.
**Status as of November 20, 2026:** Categories 1–5 have working passes; Categories 6–8 remain to be researched.

This file is a navigation index, not a substitute for the detailed category documents. Categories are navigation homes, not exclusive silos; cross-tag and link strategies where they affect multiple planning areas.

| # | Category | Objective / scope | Status | Detailed document |
|---|---|---|---|---|
| 1 | Accumulation and savings optimization | Contributions, account selection, savings rate, and building assets | Working pass complete | [Category 1](categories/category_01_accumulation.md) |
| 2 | Tax optimization | Tax-aware income, conversions, gains/losses, charitable distributions, and multi-year tax effects | Working pass complete | [Category 2](categories/category_02_tax_optimization.md) |
| 3 | Retirement timing and transition | Work-exit dates, phased retirement, transition cash flow, and household sequencing | Working pass complete | [Category 3](categories/category_03_retirement_timing.md) |
| 4 | Early retirement and bridge funding | Early access to assets and funding years before other account / healthcare milestones | Working pass complete | [Category 4](categories/category_04_early_retirement.md) |
| 5 | Healthcare planning | Employer coverage, COBRA, ACA Marketplace, HSA / medical spending, Medicare transition | Working pass complete | [Category 5](categories/category_05_healthcare_planning.md) |
| 6 | Social Security and guaranteed income | Claiming choices, household / survivor benefits, pensions, and annuity decisions | Not started | To be created |
| 7 | Withdrawal and portfolio strategies | Withdrawal sequencing, retirement-income methods, portfolio strategies, sequence-risk responses | Not started | To be created |
| 8 | Risk, protection, and legacy | Longevity, long-term care, survivor, estate, and beneficiary planning | Not started | To be created |

## Initial cross-category relationships

- HSA accumulation: Category 1 primary; Category 5 healthcare cross-link for qualified spending, eligible premium use, and Medicare transition.
- Taxable brokerage accumulation: Category 1 primary; Category 4 bridge-funding cross-link; Category 2 tax consequences.
- Roth conversions: Category 2 primary; Category 4 access-clock relationship; Category 5 ACA MAGI relationship.
- Work-exit timing: Category 3 primary; supplies inputs to Categories 2, 4, 5, 6, and 7.
- Employer coverage and coverage transitions: Category 5 owns coverage dates and healthcare costs; Category 3 supplies work-exit / employment facts; Category 4 consumes pre-Medicare bridge costs.
- COBRA: Category 5 owns continuation coverage and cost estimates; Medicare enrollment deadline logic must not treat COBRA as active-employment coverage.
- Healthcare premiums / ACA: Category 5 owns coverage and subsidy calculations; Category 2 supplies tax / program-specific MAGI inputs and tax-return reconciliation.
- Medicare IRMAA: Category 5 owns premium effects; Category 2 supplies the tax-return income measure and relevant tax-year scenarios.
- Social Security and pension commencement: Category 6 owns benefit calculations; Category 3 supplies work / earnings timeline.
- Portfolio withdrawal sequencing: Category 7 owns withdrawal approach; Category 4 supplies asset availability and bridge-gap information.
- Survivor / estate issues: Category 8 owns the specialist analysis and consumes household / beneficiary data from other categories.

## Catalog design convention

Each strategy should be represented as a structured, versioned record with applicable eligibility conditions, effective date / tax year, required inputs, potential effects, risks and limitations, dependencies, calculation capability, and primary references. Use cross-tags rather than duplicate strategy records. Distinguish catalog coverage from first-release calculation depth.
