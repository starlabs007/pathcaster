# Strategy catalog index

**Scope:** United States retirement and tax system unless changed by the project owner.
**Status as of November 20, 2026:** Categories 1–8 have working passes; initial category taxonomy research is complete.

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


**Cross-category synthesis:** The consolidated ownership matrix, annual calculation dependencies, shared data-contract minimum and PRD-readiness assessment are maintained in [the cross-category synthesis](../planning/cross_category_synthesis.md). Use that document for integrated product planning; this index remains the category navigation and relationship summary.

## Initial cross-category relationships

- HSA accumulation: Category 1 primary; Category 5 healthcare cross-link for qualified spending, eligible premium use, and Medicare transition.
- Taxable brokerage accumulation: Category 1 primary; Category 4 bridge-funding cross-link; Category 2 tax consequences.
- Roth conversions: Category 2 primary; Category 4 access-clock relationship; Category 5 ACA MAGI relationship.
- Work-exit timing: Category 3 primary; supplies inputs to Categories 2, 4, 5, 6, and 7.
- Employer coverage and coverage transitions: Category 5 owns coverage dates and healthcare costs; Category 3 supplies work-exit / employment facts; Category 4 consumes pre-Medicare bridge costs.
- COBRA: Category 5 owns continuation coverage and cost estimates; Medicare enrollment deadline logic must not treat COBRA as active-employment coverage.
- Healthcare premiums / ACA: Category 5 owns coverage and subsidy calculations; Category 2 supplies tax / program-specific MAGI inputs and tax-return reconciliation.
- Medicare IRMAA: Category 5 owns premium effects; Category 2 supplies the tax-return income measure and relevant tax-year scenarios.
- Social Security retirement and family-benefit estimates: Category 6 owns eligibility / benefit amounts / claiming dates; Category 3 supplies work and covered-earnings assumptions; Category 2 owns benefit taxation.
- Pension commencement and payment elections: Category 6 owns plan-benefit and survivor-payment comparisons; Category 3 supplies work-exit / service milestone dates; Category 2 owns tax effects.
- Private annuities and QLACs: Category 6 owns educational contract comparisons and income start / payment streams; Category 2 owns tax treatment and RMD tax calculations; Category 7 owns portfolio-level funding / withdrawal choices.
- Guaranteed-income cash flows: Category 6 supplies Social Security, pension, and annuity dates / amounts to Category 7; Category 7 calculates the portfolio-funded spending gap and owns withdrawal methods / sustainability analysis.
- Portfolio withdrawals and tax: Category 7 determines gross withdrawals by account type and compares user-selected sequences; Category 2 owns taxable distributions, gains, tax, withholding, and program-specific MAGI effects.
- Required minimum distributions: Category 7 owns the gross distribution requirement and account-level withdrawal modeling; Category 2 owns taxable-income consequences. RMDs are not a spending recommendation.
- Portfolio allocation and fees: Category 7 owns retirement-stage broad asset-allocation, glidepath, rebalancing, and cash-reserve scenarios; Category 1 retains accumulation-stage fee optimization, with fees also modeled as return-reducing assumptions in Category 7.
- Portfolio-funded spending gap: Category 7 consumes work income from Category 3, healthcare cash needs from Category 5, and guaranteed-income cash flows from Category 6; it must not duplicate those categories’ calculations.
- Survivor / estate issues: Category 6 calculates statutory Social Security survivor benefits and pension / annuity survivor options; Category 8 owns the wider survivor household scenario, care / protection gaps, incapacity, estate readiness, and beneficiary coordination.
- First-death household scenarios: Category 8 defines the event and changed survivor assumptions; Category 6 supplies Social Security / pension / annuity survivor cash flows; Category 5 supplies healthcare coverage and premiums; Category 2 calculates tax effects; Category 7 projects portfolio withdrawals and sustainability.
- Long-term-care needs and funding: Category 8 owns custodial-care exposure, care-setting / duration assumptions, insurance policy comparison, and public-benefit referral prompts; Category 5 owns Medicare / medical coverage details and Category 2 owns tax effects. Medicaid eligibility, estate recovery, and spousal protections require state-aware review.
- Incapacity and financial continuity: Category 8 tracks readiness for financial POA, healthcare agent / advance directive, trustee, executor, caregiver, and trusted-contact roles; legal authority and state document validity must not be inferred by the app.
- Beneficiaries and asset transfers: Category 8 maintains user-reviewed beneficiary / ownership inventory and legacy intent; Category 6 / plan administrators supply benefit and contract terms, Category 7 calculates supported inherited-account distribution requirements, and Category 2 owns tax basis, income, gift, and estate tax calculations.

## Catalog design convention

Each strategy should be represented as a structured, versioned record with applicable eligibility conditions, effective date / tax year, required inputs, potential effects, risks and limitations, dependencies, calculation capability, and primary references. Use cross-tags rather than duplicate strategy records. Distinguish catalog coverage from first-release calculation depth.
