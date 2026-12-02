# Implementation priorities — consolidated working baseline

> **Archived November 24, 2026** (findings #15 and #26). §2 (sequencing) and §4 (interpretation rules) now live in [cross-category synthesis §5.4 and §5.5](../foundation/planning/cross_category_synthesis.md#54-cross-category-release-sequencing). §1 is replaced by [synthesis §5.2](../foundation/planning/cross_category_synthesis.md#52-candidate-first-release-capability-boundary). The release gates in §3 are closed by decisions D1–D19. This file is history only. Do not update it.

**Last consolidated:** November 21, 2026  
**Status:** Provisional product recommendations; not approved release commitments, engineering estimates, or sprint sequencing.

This register consolidates the eight category-level priority discussions. Use [cross-category synthesis](../foundation/planning/cross_category_synthesis.md) as the source for shared dependencies, calculation ownership, candidate vertical slice, and PRD readiness. Detailed capability definitions remain in the category documents.

## 1. Category priority references

| Category | Working Priority 1 focus | Detailed priority register |
|---|---|---|
| 1. Accumulation and savings | Employer match, contribution-rate choices, common Traditional / Roth and IRA decisions, HSA funding, taxable savings | [Category 1](../foundation/research/categories/category_01_accumulation.md#proposed-first-release-prioritization) |
| 2. Tax optimization | Common multi-year federal tax projections, Roth conversion scenarios, capital gains / losses, shared AGI and program-specific MAGI outputs | [Category 2](../foundation/research/categories/category_02_tax_optimization.md#proposed-first-release-prioritization) |
| 3. Retirement timing | Compare work-exit years, phased income, staggered couple retirement, transition-year cash flows | [Category 3](../foundation/research/categories/category_03_retirement_timing.md#proposed-first-release-prioritization) |
| 4. Early retirement and bridge funding | Cash / taxable bridge, supported Rule-of-55 awareness, governmental 457(b) distinction, Roth basis, rollover warnings | [Category 4](../foundation/research/categories/category_04_early_retirement.md#proposed-first-release-prioritization) |
| 5. Healthcare planning | Person-level coverage timeline, common employer / COBRA / Marketplace / Medicare costs, ACA / IRMAA estimates, enrollment warnings | [Category 5](../foundation/research/categories/category_05_healthcare_planning.md#proposed-first-release-prioritization) |
| 6. Social Security and guaranteed income | SSA estimate inputs and common worker-claiming comparisons, work / earnings context, user-entered pension estimates | [Category 6](../foundation/research/categories/category_06_social_security_guaranteed_income.md#proposed-first-release-prioritization) |
| 7. Withdrawal and portfolio strategies | Spending-gap calculation, basic withdrawal policies and RMDs, account-level balances / withdrawals, transparent deterministic stress cases | [Category 7](../foundation/research/categories/category_07_withdrawal_portfolio_strategies.md#proposed-first-release-prioritization) |
| 8. Risk, protection, and legacy | User-selected longevity and care-cost assumptions, basic first-death / survivor context, protection and beneficiary readiness | [Category 8](../foundation/research/categories/category_08_risk_protection_legacy.md#proposed-first-release-prioritization) |

## 2. Cross-category sequencing recommendation

A product release should deliver coherent end-to-end user journeys, not simply add all eight category Priority 1 lists together.

1. **Foundation:** household / person and account model; year-stepped primary timeline; recursive scenario branching and comparison; deterministic annual cash flow; effective-dated rules and calculation provenance.
2. **Core retirement path:** Category 3 work-exit scenarios + Category 6 user-entered guaranteed-income streams + Category 5 healthcare costs + Category 2 common federal tax estimates + Category 7 spending gap and portfolio withdrawals.
3. **Accumulation and access levers:** Category 1 contribution scenarios and Category 4 supported early-access rules, integrated into the same account model and projection.
4. **Resilience extension:** Category 8 longevity, care and first-death scenarios once survivor data contracts and the required Category 6 / 5 / 2 / 7 handoffs are defined.
5. **Advanced analysis:** richer guardrails, historical backtesting / Monte Carlo, advanced survivor and benefit calculations, state-specific rules, and external data integrations.

This sequence is a dependency recommendation, not an engineering estimate or a promise to release in separate versions. Under D13, step 4 is deferred to a later release.

## 3. Cross-category release gates

The candidate initial release should not be treated as implementation-ready until the PRD resolves:

- Household / couple support, per-person dates, account ownership and the minimum dependent model.
- Recursive branch inheritance, strategy application, override / undo behavior, and comparison semantics.
- Annual projection orchestration, including the tax / ACA / IRMAA / gross-withdrawal feedback loop and fallback behavior.
- Supported account types, early-access constraints, RMD cases, and inherited-account boundaries.
- Gross distribution, taxable distribution, tax liability, program-specific MAGI, healthcare premiums, and after-tax spendable cash semantics.
- Whether initial survivor outputs use calculated Category 6 benefits or user-entered benefit assumptions.
- Deterministic / stress-test baseline and the explicit definition of each reported outcome.
- Manual data entry versus account aggregation, data privacy / retention, and specialist legal review.

## 4. Interpretation rules

- Category priorities remain provisional. Do not treat Priority 1 as user-approved scope.
- Strategy catalog inclusion does not imply that the app calculates the strategy in the first release.
- A strategy can be educational or user-entered in the initial release while its full calculation is deferred; the interface must label that limitation.
- A shared value has one calculation owner. Other categories consume it through a documented handoff rather than re-implementing the formula.
- Revisit this register after PRD decisions and validation. Add estimates and engineering sequencing only during the appropriate planning phase.

See [cross-category synthesis and PRD-readiness review](../foundation/planning/cross_category_synthesis.md) for the rationale and detailed integration rules.
