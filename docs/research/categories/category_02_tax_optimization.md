# Category 2 — Tax optimization

> Working-pass research extracted from the November 14, 2026 handoff. Rule values and sources are historical snapshots and must be reverified before product use.

**Status:** Working pass complete.

> **Decision status (November 23, 2026):** This research predates the D1–D17 product decisions. Where they conflict, the decisions in [`decisions_and_hypotheses.md`](../../planning/decisions_and_hypotheses.md) govern. Most relevant here: **D7** (common-case federal estimates only; no state income-tax engine), **D11** (one shared annual projection layer; no category-level gross-up loops) and **D15** (no tax-return preparation or tax opinions). The Priority 1/2/3 lists below are pre-decision working recommendations; the current candidate launch boundary for this category is in [PRD discovery and decision pass §5](../../planning/prd_discovery_decision_pass.md#5-candidate-first-release-capability-boundary).

**Objective:** Help users understand and model the tax consequences of retirement-related income, conversions, investment gains and losses, charitable distributions, and major financial events across multiple tax years. The objective is not simply to minimize the current year's tax bill; it is to compare the after-tax consequences of choices over the user's planning horizon.

**Audience fit:**
- **Conventional pre-retirees:** manage the final high-income years, the transition from wages to retirement income, lower-income years before RMDs, and the interaction among pensions, Social Security, investment income, and Medicare premiums.
- **FIRE planners:** use lower-income years after leaving work but before Social Security and RMDs to evaluate Roth conversions and capital-gain realization, while accounting for ACA premium tax credits.
- **Late starters / catch-up planners:** understand whether accelerating taxable income now may reduce later tax concentration from large tax-deferred balances.
- **Self-employed / small-business owners:** model irregular income and, where relevant, the tax consequences of a business sale or other liquidity event.
- **Analytical DIY users:** compare marginal tax effects, effective rates, income thresholds, and cumulative after-tax outcomes across multiple years.

## Category boundary — what belongs here and what does not

Category 2 should own the **tax treatment and timing of income and assets already accumulated**. It should not duplicate Category 1's contribution-route inventory.

- **Traditional vs. Roth workplace contributions** remain in Category 1 because they concern the initial contribution choice. Category 2 models later conversions of existing pre-tax assets and the tax effects of those conversions.
- **Backdoor Roth IRA and mega backdoor Roth** remain in Category 1 as contribution routes. The conversion step intrinsic to those workflows should not be entered again as a separate Category 2 strategy. Category 2 covers conversions of other existing pre-tax balances and broader conversion scheduling.
- **Taxable brokerage contributions and accumulation** remain in Category 1. Category 2 covers the tax consequences of realizing gains/losses and locating user-defined assets across taxable, tax-deferred, and Roth account types.
- **Basic RMD rules and withdrawal sequencing** belong primarily in Category 7 (Withdrawal and portfolio strategies), with retirement-income cross-links as appropriate. Category 2 covers the tax implications of future RMD exposure, pre-RMD conversions, and QCD treatment.
- **Asset allocation and rebalancing** belong primarily in Category 7. Category 2 may model the tax effects of a user-supplied allocation or account placement, but should not prescribe securities or portfolio allocations.
- **ACA coverage and Medicare planning** belong primarily in Category 5 (Healthcare planning). Category 2 should expose the tax/MAGI inputs and estimate tax-side effects; healthcare-premium and subsidy calculations should be owned and maintained by Category 5.
- **Social Security claiming** belongs in Category 6. Category 2 should consume the selected benefit amount and estimate the taxable portion of benefits and interactions with other income.
- **State relocation and housing decisions** belong primarily in Category 3 (Retirement timing and transition), but state tax consequences are a Category 2 cross-link.

## Strategy inventory

Retain the following 10 strategies in the broad catalog. This is catalog coverage, not a commitment to implement every calculation in the first release.

| # | Strategy | What it addresses | Primary audience / fit |
|---|---|---|---|
| 1 | Multi-year tax-bracket and income smoothing | Coordinating income, deductions, conversions, gains, and withdrawals across tax years rather than optimizing one return in isolation | Both; especially 5–10-year pre-retirees and users entering a lower-income retirement window |
| 2 | Roth conversion timing and sizing | Choosing whether, when, and how much existing pre-tax retirement money to convert to Roth, based on current and projected future tax effects | Both; especially early retirees and users with substantial tax-deferred balances |
| 3 | Capital-gain realization and gain harvesting | Timing taxable gains, managing tax lots, and evaluating whether available 0% long-term capital-gain room can be used | FIRE and newly retired users with taxable investments; also both audiences |
| 4 | Tax-loss harvesting and capital-loss carryforwards | Realizing eligible losses to offset gains or, within limits, ordinary income, while managing wash-sale restrictions | Users with taxable investment accounts and volatile/unrealized positions |
| 5 | MAGI-sensitive threshold and surtax management | Showing interactions with NIIT, taxable Social Security, the senior deduction, IRMAA, and ACA premium tax credits | Both; particularly Medicare-age households and FIRE users using ACA coverage |
| 6 | Tax-aware asset location | Comparing the tax drag and future tax consequences of placing user-defined asset types among taxable, tax-deferred, and Roth accounts | Both; households with several account types and meaningful balances |
| 7 | Charitable giving and deduction timing | Evaluating appreciated-asset gifts, bunching, donor-advised funds, and the choice between standard and itemized deductions | Charitably inclined users, especially those with appreciated taxable assets or variable giving |
| 8 | Qualified charitable distributions (QCDs) | Making eligible IRA-to-charity transfers that can be excluded from income and count toward an RMD | IRA owners age 70½ or older who make charitable gifts |
| 9 | State income-tax and residency planning | Estimating how state tax rules, retirement-income treatment, and a genuine residency change may affect lifetime after-tax outcomes | Retirees considering relocation or living/working across state lines; advanced |
| 10 | Business-exit and liquidity-event tax planning | Identifying tax-sensitive components and timing considerations when a self-employed person or owner sells a business or business assets | Self-employed / small-business-owner persona; event-triggered and advanced |

**Supporting capability, not a standalone strategy:** tax withholding and estimated-tax planning should support conversions, taxable sales, business income, and irregular retirement distributions. It is an implementation/control feature that helps users plan tax payments and avoid underpayment penalties, rather than a core retirement optimization strategy in its own right.

## Strategy notes and modeling implications

1. **Multi-year tax-bracket and income smoothing:** Build a year-by-year estimate of ordinary income, preferentially taxed income, deductions, credits, and taxes. Include wages, self-employment income, pensions, Social Security, interest, dividends, capital gains, retirement distributions, and planned Roth conversions. Allow the user to compare filling a selected marginal bracket, deferring income, or realizing income earlier. Do not assume that the lowest current-year tax is the lowest lifetime-tax outcome. Future tax rates, spending needs, account returns, and legislative changes remain uncertain.

2. **Roth conversion timing and sizing:** Model conversions of existing Traditional, SEP, and SIMPLE IRA assets to Roth, and explain that the taxable portion is generally included in ordinary income for the conversion year. The model must capture nondeductible basis and the aggregation/pro-rata rules rather than assume the user can select only pre-tax IRA dollars for conversion. Required minimum distributions for the year are not eligible for rollover/conversion treatment and must be handled separately. Conversion transactions made on or after January 1, 2018 generally cannot be recharacterized. Inputs include account type and balance, IRA basis, other aggregated IRA balances, current-year income, filing status, state, age, tax year, planned conversion amount, and whether the user expects to pay the tax from outside funds. Compare current tax cost with projected future tax, RMD exposure, qualified Roth distribution treatment, and household after-tax assets. A simple conversion calculator is feasible for an initial release; complex employer-plan conversions and unusual basis situations should be clearly limited or referred to a tax professional.

3. **Capital-gain realization and gain harvesting:** Model realized short- and long-term gains separately. Investment property held more than one year generally produces long-term gain; property held one year or less generally produces short-term gain, which is ordinarily taxed at regular income-tax rates. Long-term gains and qualified dividends use preferential rate bands, including a 0% band for qualifying taxable income. Those bands stack above ordinary taxable income, so the available 0% space is not simply the headline threshold minus the gain. Capture cost basis, acquisition date, planned sale amount, filing status, other income, capital-loss carryforwards, and tax year. Show federal tax and relevant MAGI side effects, including potential NIIT, ACA, and IRMAA effects. Do not turn the feature into a recommendation to sell or buy a particular security.

4. **Tax-loss harvesting and capital-loss carryforwards:** Estimate the effect of realizing losses in taxable accounts and applying them against capital gains. If net capital losses exceed gains, the annual deduction against ordinary income is generally limited to $3,000 ($1,500 for married filing separately), with unused losses carried forward under the applicable rules. The app must explain the wash-sale window: a loss can be disallowed when substantially identical securities are acquired within 30 days before or after the loss sale; spouse and IRA/Roth IRA transactions can also matter. An IRA purchase can create a particularly unfavorable result because the loss may be disallowed without the usual taxable-account basis adjustment. Capture taxable-account lots, basis, holding period, realized gains/losses, carryforwards, and relevant household/IRA transaction flags. Initial support can estimate tax effects and warn about wash-sale checks; it should not direct securities transactions or claim to monitor every account unless the necessary data is actually connected.

5. **MAGI-sensitive threshold and surtax management:** Create a shared threshold engine rather than scattering threshold calculations throughout the product. Distinguish taxable income, AGI, and each program's specific MAGI definition. Examples include the 3.8% Net Investment Income Tax (NIIT), the formula for taxable Social Security benefits (up to 85% of benefits may be taxable), the temporary enhanced deduction for eligible taxpayers age 65 or older, Medicare IRMAA, and ACA premium tax credits. A Roth conversion may increase ordinary taxable income and AGI even though the conversion itself is not investment income; the resulting MAGI increase can still affect NIIT on investment income, IRMAA, or ACA subsidy eligibility. IRMAA generally uses tax information from two years before the premium year, so a conversion today can affect premiums later. These are not all the same kind of threshold: some are marginal, some phase out, and some create step changes. Show the incremental tax and benefit effect instead of treating every threshold as a hard cliff to avoid.

6. **Tax-aware asset location:** Allow a user to enter broad asset/income characteristics and account types, then compare modeled tax drag and after-tax balances under alternative placements. This is distinct from selecting the household's asset allocation. The app should not say that a specific security or fund belongs in a specific account based on the user's circumstances. Initial support can be educational and user-directed, with assumptions for interest, qualified/nonqualified dividends, capital-gain distributions, turnover, account tax treatment, and future withdrawals. More detailed modeling requires careful treatment of return composition, tax lots, state taxes, and the interaction with withdrawal sequencing in Category 7.

7. **Charitable giving and deduction timing:** Compare the likely tax effects of cash gifts, appreciated long-term capital-gain property, bunching multiple years of gifts, and donor-advised funds. The result depends on whether the household itemizes, the eligible recipient, holding period and basis of contributed property, AGI limitations, and current-year law. Beginning in 2026, non-itemizers may deduct up to $1,000 of qualifying cash contributions ($2,000 for joint filers), subject to the statutory requirements. For itemizers, 2026 law adds a 0.5%-of-AGI floor for charitable contribution deductions. This changes the analysis of bunching and makes it important to calculate the actual incremental deduction rather than assume every gift creates a deduction. Advanced gifts of business interests, private assets, or complex property should be referred to specialists.

8. **Qualified charitable distributions (QCDs):** For an eligible IRA owner who is at least age 70½ when the distribution is made, a QCD is a direct IRA-trustee transfer to an eligible charity. A qualifying amount is excluded from gross income, is not also claimed as an itemized charitable deduction, and can count toward the owner's RMD for that year. Capture age on distribution date, IRA type, recipient eligibility, amount, timing, prior IRA deduction/basis complications where relevant, and RMD amount. The annual excludable limit is indexed: the IRS states that the 2027 limit is $114,000, up from $111,000 in 2026. This is a useful high-confidence eligibility and tax-treatment workflow, with clear warnings that the money must go directly from the IRA custodian to the charity and that not all charitable recipients qualify.

9. **State income-tax and residency planning:** State tax treatment can affect wages, pensions, retirement-account distributions, Social Security, capital gains, estate/inheritance taxes, and business-sale proceeds. Residency and source-of-income rules are fact-specific; changing an address or spending part of the year in another state does not automatically change tax residency. A national initial product may capture current state, planned destination, expected move year, and income categories, then provide supported estimates only for jurisdictions with maintained rules. Otherwise it should flag the issue and link to official state sources or a qualified professional. This is better treated as an advanced extension than as a promise of full 50-state tax coverage at launch.

10. **Business-exit and liquidity-event tax planning:** A business sale can involve multiple tax character categories, including ordinary income, capital gain, and depreciation recapture, and treatment may differ materially between an asset sale and an equity/stock sale. Installment treatment may defer recognition of some gain but does not automatically reduce total tax and may not apply to every component. Inputs may include entity type, sale structure, allocation of price among assets, adjusted basis, accumulated depreciation, goodwill, inventory/receivables, payment schedule, seller financing, state, and transaction costs. This is high complexity and should initially be an educational checklist / event flag with a simplified scenario only where assumptions are explicit. Do not calculate or recommend deal structure as a substitute for a CPA, tax attorney, or transaction adviser.

**Withholding / estimated-tax support:** Where a user models a Roth conversion, gain realization, business income, or a large retirement distribution, estimate whether withholding or quarterly payments may be needed. For 2026, IRS Publication 505 generally describes an estimated-tax requirement when the expected balance due is at least $1,000 and withholding/credits do not satisfy the smaller of 90% of current-year tax or 100% of prior-year tax; the prior-year safe-harbor percentage is generally 110% for higher-income taxpayers (with the applicable AGI and filing-status conditions). This should be a warning and planning estimate, not a tax-payment service.

## Trigger and timing classification

- **Continuous / annual:** bracket management, tax-efficient asset location, harvesting review, deduction planning, and tax-payment estimates.
- **Low-income-window / event-triggered:** Roth conversions and planned gain realization after work stops, during phased retirement, or after a major income reduction.
- **Age-triggered:** senior deduction eligibility at age 65; QCD eligibility at age 70½; RMD-related planning at the applicable RMD age.
- **Threshold-triggered:** NIIT, capital-gain rate bands, taxable Social Security, senior-deduction phaseout, IRMAA, and ACA subsidy effects.
- **Life-event / transaction-triggered:** business sale, inheritance, relocation, spouse death, sale of highly appreciated property, job loss, or pension commencement.

The same action may be continuous and threshold-triggered. For example, a Roth conversion is available in multiple years, but its preferred size can change sharply when the user's income, filing status, healthcare coverage, or age changes.

## Key inputs and app calculation boundaries

**Core household and tax inputs:**
- Tax year, date of birth, filing status, household composition, state of residence, and planned residency changes.
- Wages, self-employment income, pensions, Social Security benefits, interest, dividends, realized gains/losses, rental/business income, and retirement distributions.
- Account types and balances, IRA basis, planned conversion amounts, RMD estimates, taxable-account cost basis / holding periods, and capital-loss carryforwards.
- Standard or itemized deduction assumptions, charitable giving, other deductions/credits, tax-exempt interest, and estimated payments/withholding.
- Medicare status and premium year for IRMAA cross-linking; ACA coverage and household assumptions for Category 5.
- Business entity, sale structure, tax basis, depreciation, price allocation, and payment terms only for the advanced business-exit workflow.

**Reasonable app calculation / explanation scope:**
- Federal income tax estimates using effective-dated tax tables and clearly stated assumptions.
- Separate calculation of AGI, taxable income, ordinary income, preferentially taxed gains/dividends, and relevant MAGI definitions.
- Comparison of conversion amounts, gain realization amounts, and tax outcomes across years and timelines.
- Basic NIIT, taxable Social Security, and QCD eligibility/tax-treatment estimates; cross-category handoff of IRMAA / ACA impacts.
- User-directed charitable deduction scenarios and estimated-tax warnings.

**Defer or refer:**
- Tax-return preparation or filing, legal opinions, business transaction structuring, complex trusts/estates, multistate residency disputes, private-asset charitable gifts, and unusual IRA basis / plan transactions.
- Specific security, fund, ETF, or portfolio buy/sell/hold instructions.
- Any claim that a tax projection guarantees a future tax rate or future law.

The project already identifies legal review as necessary for the investment-advice boundary. Category 2 adds a separate need to review the tax-advice / tax-preparation boundary, marketing language, and any feature that could be understood as a personalized tax recommendation. A disclaimer alone does not resolve that question.

## Proposed first-release prioritization

**Priority 1 — high-value tax engine capabilities and core scenario calculations**
- Multi-year federal tax projection with year-specific brackets, standard deduction, and basic itemized-deduction treatment.
- Roth conversion what-if modeling for common IRA cases, including basis/pro-rata input and separation of the RMD from convertible amounts.
- Capital-gain realization modeling, including holding period, preferential-rate stacking, and user-entered capital-loss carryforwards.
- Capital-loss utilization and wash-sale education / warnings based on user-provided transaction information.
- Shared AGI/MAGI threshold engine for NIIT, taxable Social Security, senior deduction, and the data needed by Category 5 for IRMAA / ACA estimates.

**Priority 2 — valuable extensions with more specialized assumptions**
- QCD eligibility, RMD interaction, and indexed annual limit.
- Charitable deduction comparison, including non-itemizer deduction and itemizer floor rules effective in 2026.
- Educational asset-location comparisons based on user-provided asset types and account types.
- Estimated-tax / withholding estimates tied to modeled one-time income events.

**Priority 3 — advanced, jurisdiction-specific, or professional-led topics**
- Full state-by-state income tax and residency planning.
- Business-sale allocation, depreciation recapture, installment-sale, and entity-specific calculations.
- Sophisticated charitable gifts, private assets, trust structures, and other transactions requiring specialist review.

These are proposed priorities, not finalized engineering estimates. The product can explain and flag a strategy before it supports every calculation needed for a fully personalized estimate.

## Rule and source examples (United States)

| Tax item | 2026 | 2027 |
|---|---:|---:|
| Standard deduction — married filing jointly | $32,200 | $33,200 |
| Standard deduction — single / married filing separately | $16,100 | $16,600 |
| Standard deduction — head of household | $24,150 | $24,925 |
| Enhanced deduction for eligible taxpayers age 65+ | $6,000 per eligible person, subject to MAGI phaseout; applies for 2025–2028 | Same statutory amount and phaseout period |
| Non-itemizer charitable cash-contribution deduction | Up to $1,000 single / $2,000 joint, subject to requirements | Continues under current law; verify annual instructions |
| QCD annual aggregate exclusion limit | $111,000 | $114,000 |
| NIIT rate / individual MAGI thresholds | 3.8%; $200,000 single/HOH, $250,000 MFJ/qualifying surviving spouse, $125,000 MFS | Same statutory thresholds unless law changes |

Additional verified context:
- The enhanced deduction for people age 65 or older applies for tax years 2025–2028, is $6,000 per eligible individual, and phases out when MAGI exceeds $75,000 ($150,000 for joint filers). It is separate from the ordinary additional standard deduction for age/blindness and does **not** make Social Security benefits categorically tax-free.
- Beginning in 2026, itemizers can deduct charitable contributions only to the extent they exceed 0.5% of AGI, subject to the other charitable-contribution limitations. Beginning in 2026, qualifying cash gifts by non-itemizers can support a deduction up to $1,000 ($2,000 joint).
- For 2026 Medicare premiums, the IRMAA income thresholds begin above $109,000 for individual filers and $218,000 for joint filers. SSA generally uses the tax return from two years before the premium year (2024 tax data for 2026 premiums), with exceptions and a process for certain life-changing events. Category 5 should own the healthcare-premium estimate; Category 2 supplies modeled income/MAGI.
- For NIIT, the 3.8% tax applies to the lesser of net investment income or the amount by which MAGI exceeds the statutory threshold. The thresholds shown above are not indexed annually.
- Capital-gain rate bands, ordinary-income brackets, deduction limits, QCD limits, and other thresholds must be stored as effective-dated tax-year data. Do not hard-code the current values in calculation logic.

These are selected examples, not a complete tax specification. Rules, forms, thresholds, and state treatment must be reverified for each tax year before the app presents them as current.

**Sources consulted for Category 2 (checked November 14, 2026):**

- IRS, Working Families Tax Cuts — Individuals and workers (2026 standard deduction amounts and senior deduction): https://www.irs.gov/newsroom/working-families-tax-cuts-individuals-and-workers
- IRS, 2027 tax-year inflation adjustments (Revenue Procedure 2026-35 announcement): https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2027-taxpayers-continue-to-benefit-from-the-working-families-tax-cuts
- IRS, Notice 2026-66 (2027 retirement-plan/IRA limits, including QCD limit): https://www.irs.gov/pub/irs-drop/n-26-66.pdf
- IRS, Retirement Plans FAQs regarding IRAs (Roth conversions and recharacterization): https://www.irs.gov/retirement-plans/retirement-plans-faqs-regarding-iras
- IRS, Instructions for Form 8606 (IRA basis and conversions): https://www.irs.gov/instructions/i8606
- IRS, Publication 590-A (IRA contributions and conversions): https://www.irs.gov/publications/p590a
- IRS, Publication 590-B (IRA distributions, RMDs, and QCDs): https://www.irs.gov/publications/p590b
- IRS, Publication 550 (investment income, holding periods, wash sales, capital losses): https://www.irs.gov/publications/p550
- IRS, Net Investment Income Tax: https://www.irs.gov/individuals/net-investment-income-tax
- IRS, Publication 915 (taxation of Social Security benefits): https://www.irs.gov/publications/p915
- IRS, Publication 526 (charitable contributions and gifts of property): https://www.irs.gov/publications/p526
- IRS, Publication 505 (2026 withholding, estimated tax, and charitable deduction changes): https://www.irs.gov/publications/p505
- Social Security Administration, POMS HI 01101.010 (IRMAA MAGI and two-year lookback): https://secure.ssa.gov/POMS.NSF/LNX/0601101010
- CMS, 2026 Medicare Parts A & B premiums and deductibles / IRMAA amounts: https://www.cms.gov/newsroom/fact-sheets/2026-medicare-parts-b-premiums-deductibles
- IRS, Publication 544 (sales and other dispositions of assets): https://www.irs.gov/publications/p544

## Category 2 conclusions

- Keep 10 strategies in the broad Category 2 catalog, with a supporting tax-payment capability outside the core strategy count.
- Build the tax engine around multi-year household cash flows and effective-dated rules rather than one-year tax estimates or fixed constants.
- Treat Roth conversions, gain realization, and tax-loss harvesting as reversible planning scenarios; compare the current-year cost with cumulative after-tax effects on each timeline.
- Maintain separate measures for AGI, taxable income, and program-specific MAGI. This is essential because federal tax brackets, capital-gain bands, NIIT, the senior deduction, IRMAA, and ACA subsidies do not all use the same income measure.
- Cross-link to Categories 1, 3, 4, 5, 6, 7, and 8 rather than duplicating contribution, health-care, Social Security, withdrawal, or legacy strategies.
- Use Priority 1/2/3 above as the current implementation discussion baseline. Full state taxation and business-sale calculations should not be assumed in the first release.
- Each strategy record should contain effective tax year, eligibility rules, inputs, tax calculation capability, thresholds, trade-offs, interactions, primary sources, and last-verified date.
