# Category 2 — Tax optimization

> Working-pass research extracted from the November 14, 2026 handoff. Rule values and sources are historical snapshots and must be reverified before product use.

**Status:** Working pass complete.

> **Decision status (November 23, 2026):** This research predates the recorded product decisions. Where they conflict, the decisions in [`decisions_and_hypotheses.md`](../../planning/decisions_and_hypotheses.md) govern. Most relevant here: **D7** (common-case federal estimates only; no state income-tax engine), **D11** (one shared annual projection layer; no category-level gross-up loops), **D15** (no tax-return preparation or tax opinions) and **D19** (when specialist legal review is required). The Priority 1/2/3 lists below are pre-decision working recommendations; the current candidate launch boundary for this category is in [cross-category synthesis §5.2](../../planning/cross_category_synthesis.md#52-candidate-first-release-capability-boundary).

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
| 8 | Qualified charitable distributions (QCDs) | Making eligible IRA-to-charity transfers that can be excluded from income and count toward an RMD | IRA owners at or above the QCD age (C2-P13) who make charitable gifts |
| 9 | State income-tax and residency planning | Estimating how state tax rules, retirement-income treatment, and a genuine residency change may affect lifetime after-tax outcomes | Retirees considering relocation or living/working across state lines; advanced |
| 10 | Business-exit and liquidity-event tax planning | Identifying tax-sensitive components and timing considerations when a self-employed person or owner sells a business or business assets | Self-employed / small-business-owner persona; event-triggered and advanced |

**Supporting capability, not a standalone strategy:** tax withholding and estimated-tax planning should support conversions, taxable sales, business income, and irregular retirement distributions. It is an implementation/control feature that helps users plan tax payments and avoid underpayment penalties, rather than a core retirement optimization strategy in its own right.

## Strategy notes and modeling implications

1. **Multi-year tax-bracket and income smoothing:** Build a year-by-year estimate of ordinary income, preferentially taxed income, deductions, credits, and taxes. Include wages, self-employment income, pensions, Social Security, interest, dividends, capital gains, retirement distributions, and planned Roth conversions. Allow the user to compare filling a selected marginal bracket, deferring income, or realizing income earlier. Do not assume that the lowest current-year tax is the lowest lifetime-tax outcome. Future tax rates, spending needs, account returns, and legislative changes remain uncertain.

2. **Roth conversion timing and sizing:** Model conversions of existing Traditional, SEP, and SIMPLE IRA assets to Roth, and explain that the taxable portion is generally included in ordinary income for the conversion year. The model must capture nondeductible basis and the aggregation/pro-rata rules rather than assume the user can select only pre-tax IRA dollars for conversion (see [IRA basis and the pro rata rule](#ira-basis-and-the-pro-rata-rule)). Required minimum distributions for the year are not eligible for rollover/conversion treatment and must be handled separately. Conversions made on or after the recharacterization cutoff date (C2-P18) generally cannot be recharacterized. Inputs include account type and balance, IRA basis, other aggregated IRA balances, current-year income, filing status, state, age, tax year, planned conversion amount, and whether the user expects to pay the tax from outside funds. Compare current tax cost with projected future tax, RMD exposure, qualified Roth distribution treatment, and household after-tax assets. A simple conversion calculator is feasible for an initial release; complex employer-plan conversions and unusual basis situations should be clearly limited or referred to a tax professional.

3. **Capital-gain realization and gain harvesting:** Model realized short- and long-term gains separately. Investment property held longer than the long-term holding period (C2-P14) generally produces long-term gain; property held for that period or less generally produces short-term gain, which is ordinarily taxed at regular income-tax rates. Long-term gains and qualified dividends use preferential rate bands, including a 0% band for qualifying taxable income. The band thresholds are C2-P12. Those bands stack above ordinary taxable income, so the available 0% space is not simply the headline threshold minus the gain. Capture cost basis, acquisition date, planned sale amount, filing status, other income, capital-loss carryforwards, and tax year. Show federal tax and relevant MAGI side effects, including potential NIIT, ACA, and IRMAA effects. Do not turn the feature into a recommendation to sell or buy a particular security.

4. **Tax-loss harvesting and capital-loss carryforwards:** Estimate the effect of realizing losses in taxable accounts and applying them against capital gains. If net capital losses exceed gains, the annual deduction against ordinary income is generally limited (C2-P15), with unused losses carried forward under the applicable rules. The app must explain the wash-sale window: a loss can be disallowed when substantially identical securities are acquired within the wash-sale window before or after the loss sale (C2-P16); spouse and IRA/Roth IRA transactions can also matter. An IRA purchase can create a particularly unfavorable result because the loss may be disallowed without the usual taxable-account basis adjustment. Capture taxable-account lots, basis, holding period, realized gains/losses, carryforwards, and relevant household/IRA transaction flags. Initial support can estimate tax effects and warn about wash-sale checks; it should not direct securities transactions or claim to monitor every account unless the necessary data is actually connected.

5. **MAGI-sensitive threshold and surtax management:** Create a shared threshold engine rather than scattering threshold calculations throughout the product. Distinguish taxable income, AGI, and each program's specific MAGI definition. Examples include the Net Investment Income Tax (NIIT; C2-P10, C2-P11), the formula for taxable Social Security benefits (C2-P17), the temporary enhanced senior deduction (C2-P04, C2-P05), Medicare IRMAA, and ACA premium tax credits. A Roth conversion may increase ordinary taxable income and AGI even though the conversion itself is not investment income; the resulting MAGI increase can still affect NIIT on investment income, IRMAA, or ACA subsidy eligibility. IRMAA generally uses tax information from an earlier year (C2-P20), so a conversion today can affect premiums later. These are not all the same kind of threshold: some are marginal, some phase out, and some create step changes. Show the incremental tax and benefit effect instead of treating every threshold as a hard cliff to avoid.

6. **Tax-aware asset location:** Allow a user to enter broad asset/income characteristics and account types, then compare modeled tax drag and after-tax balances under alternative placements. This is distinct from selecting the household's asset allocation. The app should not say that a specific security or fund belongs in a specific account based on the user's circumstances. Initial support can be educational and user-directed, with assumptions for interest, qualified/nonqualified dividends, capital-gain distributions, turnover, account tax treatment, and future withdrawals. More detailed modeling requires careful treatment of return composition, tax lots, state taxes, and the interaction with withdrawal sequencing in Category 7.

7. **Charitable giving and deduction timing:** Compare the likely tax effects of cash gifts, appreciated long-term capital-gain property, bunching multiple years of gifts, and donor-advised funds. The result depends on whether the household itemizes, the eligible recipient, holding period and basis of contributed property, AGI limitations, and current-year law. Beginning in 2026, non-itemizers may deduct qualifying cash contributions up to a cap (C2-P06), subject to the statutory requirements. For itemizers, 2026 law adds an AGI-based floor for charitable contribution deductions (C2-P07). This changes the analysis of bunching and makes it important to calculate the actual incremental deduction rather than assume every gift creates a deduction. Advanced gifts of business interests, private assets, or complex property should be referred to specialists.

8. **Qualified charitable distributions (QCDs):** For an eligible IRA owner who has reached the QCD age (C2-P13) when the distribution is made, a QCD is a direct IRA-trustee transfer to an eligible charity. A qualifying amount is excluded from gross income, is not also claimed as an itemized charitable deduction, and can count toward the owner's RMD for that year. Capture age on distribution date, IRA type, recipient eligibility, amount, timing, prior IRA deduction/basis complications where relevant, and RMD amount. The annual excludable limit is indexed (C2-P08, C2-P09). This is a useful high-confidence eligibility and tax-treatment workflow, with clear warnings that the money must go directly from the IRA custodian to the charity and that not all charitable recipients qualify.

9. **State income-tax and residency planning:** State tax treatment can affect wages, pensions, retirement-account distributions, Social Security, capital gains, estate/inheritance taxes, and business-sale proceeds. Residency and source-of-income rules are fact-specific; changing an address or spending part of the year in another state does not automatically change tax residency. A national initial product may capture current state, planned destination, expected move year, and income categories, then provide supported estimates only for jurisdictions with maintained rules. Otherwise it should flag the issue and link to official state sources or a qualified professional. This is better treated as an advanced extension than as a promise of full 50-state tax coverage at launch.

10. **Business-exit and liquidity-event tax planning:** A business sale can involve multiple tax character categories, including ordinary income, capital gain, and depreciation recapture, and treatment may differ materially between an asset sale and an equity/stock sale. Installment treatment may defer recognition of some gain but does not automatically reduce total tax and may not apply to every component. Inputs may include entity type, sale structure, allocation of price among assets, adjusted basis, accumulated depreciation, goodwill, inventory/receivables, payment schedule, seller financing, state, and transaction costs. This is high complexity and should initially be an educational checklist / event flag with a simplified scenario only where assumptions are explicit. Do not calculate or recommend deal structure as a substitute for a CPA, tax attorney, or transaction adviser.

**Withholding / estimated-tax support:** Where a user models a Roth conversion, gain realization, business income, or a large retirement distribution, estimate whether withholding or quarterly payments may be needed. IRS Publication 505 generally describes an estimated-tax requirement when the expected balance due reaches a minimum (C2-P21) and withholding/credits do not satisfy the safe harbors (C2-P22); a higher prior-year safe harbor applies to higher-income taxpayers, with the applicable AGI and filing-status conditions. This should be a warning and planning estimate, not a tax-payment service.

## Trigger and timing classification

Base trigger types are defined once in the [strategy catalog index](../strategy_catalog_index.md#trigger-types). Each label below shows its base type in brackets.

- **Continuous / annual:** [Continuous] bracket management, tax-efficient asset location, harvesting review, deduction planning, and tax-payment estimates.
- **Low-income-window / event-triggered:** [Event] Roth conversions and planned gain realization after work stops, during phased retirement, or after a major income reduction.
- **Age-triggered:** [Age] senior deduction eligibility (C2-P04); QCD eligibility (C2-P13); RMD-related planning at the applicable RMD age (owned by Category 7).
- **Threshold-triggered:** [Condition / threshold] NIIT, capital-gain rate bands, taxable Social Security, senior-deduction phaseout, IRMAA, and ACA subsidy effects.
- **Life-event / transaction-triggered:** [Event] business sale, inheritance, relocation, spouse death, sale of highly appreciated property, job loss, or pension commencement.

The same action may be continuous and threshold-triggered. For example, a Roth conversion is available in multiple years, but its preferred size can change sharply when the user's income, filing status, healthcare coverage, or age changes.

## Key inputs and calculation scope

**Core household and tax inputs:**
- Tax year, date of birth, filing status, household composition, state of residence, and planned residency changes.
- Wages, self-employment income, pensions, Social Security benefits, interest, dividends, realized gains/losses, rental/business income, and retirement distributions.
- Account types and balances, IRA basis (per person: prior-year total basis and the December 31 value of all traditional, SEP and SIMPLE IRAs; see [IRA basis and the pro rata rule](#ira-basis-and-the-pro-rata-rule)), planned conversion amounts, RMD estimates, taxable-account cost basis / holding periods, and capital-loss carryforwards.
- Standard or itemized deduction assumptions, charitable giving, other deductions/credits, tax-exempt interest, and estimated payments/withholding.
- Medicare status and premium year for IRMAA cross-linking; ACA coverage and household assumptions for Category 5.
- Business entity, sale structure, tax basis, depreciation, price allocation, and payment terms only for the advanced business-exit workflow.

**Reasonable app calculation / explanation scope:**
- Federal income tax estimates using effective-dated tax tables and clearly stated assumptions.
- Separate calculation of AGI, taxable income, ordinary income, preferentially taxed gains/dividends, and relevant MAGI definitions.
- Comparison of conversion amounts, gain realization amounts, and tax outcomes across years and timelines.
- Basic NIIT, taxable Social Security, and QCD eligibility/tax-treatment estimates; cross-category handoff of IRMAA / ACA impacts.
- User-directed charitable deduction scenarios and estimated-tax warnings.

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

## Modeling boundaries and safety controls

**Defer or refer:**
- Tax-return preparation or filing, legal opinions, business transaction structuring, complex trusts/estates, multistate residency disputes, private-asset charitable gifts, and unusual IRA basis / plan transactions.
- Specific security, fund, ETF, or portfolio buy/sell/hold instructions.
- Any claim that a tax projection guarantees a future tax rate or future law.

The project already identifies legal review as necessary for the investment-advice boundary. Category 2 adds a separate need to review the tax-advice / tax-preparation boundary, marketing language, and any feature that could be understood as a personalized tax recommendation. A disclaimer alone does not resolve that question. *(Timing of the review: see D19.)*

## Rule concepts (United States)

How the rules work, without values. Values are in the Parameters table below.

### IRA basis and the pro rata rule

Category 2 owns this rule. Categories 1 (backdoor Roth), 4 (conversion ladder) and 7 (withdrawals) use its result: the taxable and tax-free parts of each IRA distribution or conversion.

- **IRA basis.** Basis is the after-tax money in a person's traditional IRAs: nondeductible contributions plus nontaxable amounts rolled in. It is not taxed again when it comes out. Form 8606 records it; line 14 carries the total basis to the next year. Employer contributions to SEP and SIMPLE IRAs are not basis. ([i8606](https://www.irs.gov/instructions/i8606))
- **One pool.** For basis, all of one person's traditional IRAs are one pool. "Traditional IRA" includes SEP and SIMPLE IRAs. A user cannot convert or withdraw only the pre-tax dollars, or only the basis, even from a separate account. Every distribution and conversion in the year is partly tax-free and partly taxable. ([IRC §408(d)(2)](https://www.law.cornell.edu/uscode/text/26/408); [i8606](https://www.irs.gov/instructions/i8606))
- **Formula (Form 8606 Part I, lines 6–10).** Tax-free share = total basis ÷ (pool value at the valuation date (C2-P23) + distributions in the year + net conversions in the year). The tax-free part of a conversion or distribution = its amount × that share. The rest is ordinary income. ([Form 8606](https://www.irs.gov/pub/irs-pdf/f8606.pdf))
- **Not in the pool:** Roth IRAs, because the law applies the aggregation separately to Roth IRAs ([IRC §408A(d)(4)(A)](https://www.law.cornell.edu/uscode/text/26/408A)); employer plans (401(k), 403(b), 457(b)); inherited IRAs, which use a separate Form 8606 for each decedent, with basis that cannot be combined with the owner's own basis; and the spouse's IRAs, because each spouse has a separate pool and a separate Form 8606. ([i8606](https://www.irs.gov/instructions/i8606); [Pub 590-B](https://www.irs.gov/publications/p590b))
- **Year-end effect.** The pool is valued at year-end, not on the conversion date. A rollover from an employer plan into an IRA later in the same year makes the pool larger. This makes an earlier conversion in that year more taxable. Calculations must use the projected year-end balance and all IRA events in the year.
- **Workaround: reverse rollover.** If an employer plan accepts roll-ins, a person can move pre-tax IRA money into the plan. Only the taxable part of an IRA can go into an employer plan, so the basis stays in the IRA. A smaller pool gives a larger tax-free share. This depends on the plan's terms, which the user must confirm. ([IRC §408(d)(3)(A)(ii)](https://www.law.cornell.edu/uscode/text/26/408))
- **QCDs.** A QCD is not a distribution on Form 8606 line 7. The law treats it as coming from the taxable part first, up to the taxable amount of all the person's IRAs, so it does not use basis. ([i8606](https://www.irs.gov/instructions/i8606); [IRC §408(d)(8)(D)](https://www.law.cornell.edu/uscode/text/26/408))
- **After-tax money in employer plans (mega backdoor Roth)** uses a different rule. IRS Notice 2014-54 lets one plan distribution send pre-tax and after-tax amounts to different destinations. Category 1 strategy 7 owns that route. ([IRS Notice 2014-54](https://www.irs.gov/pub/irs-drop/n-14-54.pdf))
- **Expert views and change risk.** The IRS has not given formal guidance on whether the "step-transaction" doctrine can apply to a contribution that is converted soon after (backdoor Roth). Some advisers suggest a wait between the two steps; others see no need. (No primary source for this point was verified; treat it as practitioner opinion.) In 2021, section 138311 of the House Build Back Better bill (H.R. 5376) proposed to stop conversions of after-tax money in IRAs and plans (backdoor and mega backdoor Roth) from 2022 ([CRS In Focus IF11963](https://www.congress.gov/crs_external_products/IF/PDF/IF11963/IF11963.2.pdf)). It did not become law: H.R. 5376 was enacted as P.L. 117-169 on August 16, 2022, without that section ([P.L. 117-169 (govinfo)](https://www.govinfo.gov/app/details/PLAW-117publ169)). Status: C2-P24 (*Pending*).

**Data inputs (per person):** prior-year total basis (last Form 8606 line 14); nondeductible contributions this year; projected December 31 value of each traditional, SEP and SIMPLE IRA; planned distributions and conversions; planned rollovers into or out of IRAs in the same year; and, for the workaround, whether the employer plan accepts roll-ins (user-entered). If basis is unknown, the model must show that it assumes zero basis (this overstates tax) and ask the user for records. It must not estimate basis from balances.

**Advice boundary:** The app can explain the rule and show the math for a user-entered scenario. A statement that the user should do a backdoor Roth, a reverse rollover or a specific conversion amount is a personalized tax recommendation (D15; see Modeling boundaries and safety controls). Complex basis reconstruction stays on the **Defer or refer** list.

## Parameters (United States)

Values as checked November 14, 2026. They are snapshots: reverify each value against its source before product use. Parameter IDs are permanent; other documents refer to them.

**Change risk:** *Annual* = indexed or reset each year. *Sunset YYYY* = ends by law after that year. *Pending* = legislation or a proposed rule may change it. *Stable* = set by law, not indexed.

| ID | Parameter | Value | Year | Source | Change risk |
|---|---|---|---|---|---|
| C2-P01 | Standard deduction — married filing jointly | $32,200 (2026); $33,200 (2027) | 2026, 2027 | [IRS WFTC](https://www.irs.gov/newsroom/working-families-tax-cuts-individuals-and-workers); [IRS 2027 adjustments](https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2027-taxpayers-continue-to-benefit-from-the-working-families-tax-cuts) | Annual |
| C2-P02 | Standard deduction — single / married filing separately | $16,100 (2026); $16,600 (2027) | 2026, 2027 | [IRS WFTC](https://www.irs.gov/newsroom/working-families-tax-cuts-individuals-and-workers); [IRS 2027 adjustments](https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2027-taxpayers-continue-to-benefit-from-the-working-families-tax-cuts) | Annual |
| C2-P03 | Standard deduction — head of household | $24,150 (2026); $24,925 (2027) | 2026, 2027 | [IRS WFTC](https://www.irs.gov/newsroom/working-families-tax-cuts-individuals-and-workers); [IRS 2027 adjustments](https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2027-taxpayers-continue-to-benefit-from-the-working-families-tax-cuts) | Annual |
| C2-P04 | Enhanced senior deduction — amount and eligibility | $6,000 per eligible individual age 65 or older | 2025–2028 | [IRS WFTC](https://www.irs.gov/newsroom/working-families-tax-cuts-individuals-and-workers) | Sunset 2028 |
| C2-P05 | Enhanced senior deduction — MAGI phaseout start | $75,000 ($150,000 joint) | 2025–2028 | [IRS WFTC](https://www.irs.gov/newsroom/working-families-tax-cuts-individuals-and-workers) | Sunset 2028 |
| C2-P06 | Non-itemizer charitable cash-contribution deduction cap | $1,000 ($2,000 joint) | 2026 onward | [IRS Pub 505 (2026), What's New for 2026](https://www.irs.gov/publications/p505) | Stable (verify annual instructions) |
| C2-P07 | Itemizer charitable-deduction floor | 0.5% of AGI | 2026 onward | [IRS Pub 505 (2026), What's New for 2026](https://www.irs.gov/publications/p505) | Stable |
| C2-P08 | QCD annual aggregate exclusion limit — 2026 | $111,000 | 2026 | [IRS Notice 2025-67](https://www.irs.gov/pub/irs-drop/n-25-67.pdf) | Annual |
| C2-P09 | QCD annual aggregate exclusion limit — 2027 | $114,000 | 2027 | [IRS Notice 2026-66](https://www.irs.gov/pub/irs-drop/n-26-66.pdf) | Annual |
| C2-P10 | NIIT rate | 3.8% | 2026 | [IRS NIIT](https://www.irs.gov/individuals/net-investment-income-tax) | Stable |
| C2-P11 | NIIT MAGI thresholds | $200,000 single / HOH; $250,000 MFJ / qualifying surviving spouse; $125,000 MFS (not indexed) | 2026 | [IRS NIIT](https://www.irs.gov/individuals/net-investment-income-tax) | Stable |
| C2-P12 | Long-term capital gain / qualified dividend rate bands (taxable-income maximums) | MFJ: 0% to $98,900; 15% to $613,700; 20% above. Single: 0% to $49,450; 15% to $545,500; 20% above | 2026 | [IRS Rev. Proc. 2025-32](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) §4.03 | Annual |
| C2-P13 | QCD minimum age on the distribution date | 70½ | 2026 | [IRS Pub 590-B](https://www.irs.gov/publications/p590b) | Stable |
| C2-P14 | Long-term holding period | More than 1 year | 2026 | [IRS Pub 550](https://www.irs.gov/publications/p550) | Stable |
| C2-P15 | Net capital-loss deduction against ordinary income | $3,000 per year ($1,500 MFS) | 2026 | [IRS Pub 550](https://www.irs.gov/publications/p550) | Stable |
| C2-P16 | Wash-sale window | 30 days before or after the loss sale | 2026 | [IRS Pub 550](https://www.irs.gov/publications/p550) | Stable |
| C2-P17 | Maximum taxable share of Social Security benefits | 85% | 2026 | [IRS Pub 915](https://www.irs.gov/publications/p915) | Stable |
| C2-P18 | Roth conversion recharacterization cutoff | Conversions on or after January 1, 2018 cannot be recharacterized | 2018 onward | [IRS IRA FAQs](https://www.irs.gov/retirement-plans/retirement-plans-faqs-regarding-iras) | Stable |
| C2-P19 | IRMAA starting MAGI thresholds | Moved to [C5-P09](category_05_healthcare_planning.md#parameters-united-states) | — | — | — |
| C2-P20 | IRMAA income lookback | Tax return from 2 years before the premium year (2024 data for 2026 premiums) | 2026 | [SSA POMS HI 01101.010](https://secure.ssa.gov/POMS.NSF/LNX/0601101010) | Stable |
| C2-P21 | Estimated-tax minimum expected balance due | $1,000 | 2026 | [IRS Pub 505](https://www.irs.gov/publications/p505) | Stable |
| C2-P22 | Estimated-tax safe harbors | Smaller of 90% of current-year tax or 100% of prior-year tax; 110% of prior-year tax for higher-income taxpayers | 2026 | [IRS Pub 505](https://www.irs.gov/publications/p505) | Stable |
| C2-P23 | IRA basis pool valuation date (pro rata rule) | December 31 of the distribution / conversion year, plus outstanding rollovers | 2025 instructions | [IRS i8606](https://www.irs.gov/instructions/i8606) (line 6) | Stable |
| C2-P24 | Conversion of after-tax IRA money (backdoor Roth) | Allowed under current law; a 2021 House proposal to stop it (H.R. 5376 §138311) was not enacted: H.R. 5376 became P.L. 117-169 (August 16, 2022) without it | 2026 | [CRS IF11963](https://www.congress.gov/crs_external_products/IF/PDF/IF11963/IF11963.2.pdf) (the proposal); [P.L. 117-169 (govinfo)](https://www.govinfo.gov/app/details/PLAW-117publ169) (the enacted law) | Pending |
| C2-P25 | Ordinary income tax brackets (taxable income) | 2026: MFJ: 10% to $24,800; 12% to $100,800; 22% to $211,400; 24% to $403,550; 32% to $512,450; 35% to $768,700; 37% above. Single: 10% to $12,400; 12% to $50,400; 22% to $105,700; 24% to $201,775; 32% to $256,225; 35% to $640,600; 37% above. 2027: MFJ: 10% to $25,600; 12% to $104,050; 22% to $218,250; 24% to $416,650; 32% to $529,100; 35% to $793,650; 37% above. Single: 10% to $12,800; 12% to $52,025; 22% to $109,125; 24% to $208,325; 32% to $264,550; 35% to $661,375; 37% above | 2026, 2027 | [IRS Rev. Proc. 2025-32](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) §4.01 (2026); [IRS Rev. Proc. 2026-35](https://www.irs.gov/pub/irs-drop/rp-26-35.pdf) §3.01 (2027; opened December 2, 2026) | Annual |
| C2-P26 | Additional standard deduction for age 65+ or blindness (per condition, per person) | $1,650 (married); $2,050 (unmarried and not a surviving spouse) | 2026 | [IRS Rev. Proc. 2025-32](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) §4.14(3) | Annual |
| C2-P27 | Social Security taxation base and adjusted base amounts (provisional-income test) | Base: $25,000 (single), $32,000 (MFJ), $0 (MFS living together). Adjusted base: $34,000, $44,000, $0 (not indexed) | Statutory | [26 U.S.C. §86(c)](https://www.law.cornell.edu/uscode/text/26/86); [IRS Pub 915](https://www.irs.gov/publications/p915) | Stable |
| C2-P28 | Enhanced senior deduction — phaseout rate and MAGI | Each eligible person's $6,000 (C2-P04) is reduced by 6% of MAGI above the C2-P05 start, not below $0. MAGI = AGI + excluded Puerto Rico, foreign earned (Form 2555) and possession (Form 4563) income; tax-exempt interest is not added. Valid SSN required; married must file jointly | 2026 (draft form) | [Draft 2026 Schedule 1-A](https://www.irs.gov/pub/irs-dft/f1040s1a--dft.pdf), Parts I and V | Sunset 2028 (recheck the final 2026 form) |
| C2-P29 | Self-employment tax rates | 12.4% Social Security (up to the wage base C6-P05, less Social Security wages of the same person) + 2.9% Medicare (no limit) | 2026 | [IRS Schedule SE (2026)](https://www.irs.gov/pub/irs-pdf/f1040sse.pdf) lines 7–11; [IRS Topic 554](https://www.irs.gov/taxtopics/tc554) | Stable |
| C2-P30 | Share of net self-employment profit subject to SE tax | 92.35% | 2026 | [IRS Schedule SE (2026)](https://www.irs.gov/pub/irs-pdf/f1040sse.pdf) line 4a | Stable |
| C2-P31 | Minimum for SE tax | No SE tax if net profit × 92.35% is less than $400 | 2026 | [IRS Schedule SE (2026)](https://www.irs.gov/pub/irs-pdf/f1040sse.pdf) line 4c | Stable |
| C2-P32 | Deduction for one-half of SE tax | 50% of SE tax, an adjustment to income (Schedule 1, line 15), so it reduces AGI | 2026 | [IRS Schedule SE (2026)](https://www.irs.gov/pub/irs-pdf/f1040sse.pdf) line 13; IRS Topic 554 | Stable |
| C2-P33 | Employee Social Security tax rate on wages | 6.2% of wages up to the wage base (C6-P05), for each person; the employer pays another 6.2% | 2026 | [IRS Topic 751](https://www.irs.gov/taxtopics/tc751) (opened December 1, 2026) | Stable |
| C2-P34 | Employee Medicare tax rate on wages | 1.45% of all wages (no wage base); the employer pays another 1.45%. Pre-tax 401(k) deferrals are still wages for Social Security and Medicare tax ([IRS Topic 424](https://www.irs.gov/taxtopics/tc424)) | 2026 | [IRS Topic 751](https://www.irs.gov/taxtopics/tc751) (opened December 1, 2026) | Stable |
| C2-P35 | Additional Medicare tax: rate and thresholds | 0.9% of Medicare wages and self-employment income above $250,000 (married filing jointly), $125,000 (married filing separately) or $200,000 (all others), not indexed. Wages are compared first; the threshold for self-employment income is reduced by the Medicare wages. Employers withhold above $200,000 of wages whatever the filing status | 2026 | [IRS Topic 560](https://www.irs.gov/taxtopics/tc560) (opened December 1, 2026) | Stable |

### Concept notes for these parameters

- The enhanced senior deduction (C2-P04, C2-P05) is separate from the ordinary additional standard deduction for age / blindness. It does **not** make Social Security benefits categorically tax-free.
- The charitable floor (C2-P07) applies together with the other charitable-contribution limitations.
- IRMAA (C2-P20): SSA allows exceptions and a process for certain life-changing events. Category 5 owns the healthcare-premium estimate and the IRMAA thresholds and schedule (C5-P09, C5-P10); Category 2 supplies modeled income / MAGI. C2-P19 is a stub: the ID is permanent.
- NIIT (C2-P10, C2-P11): the tax applies to the lesser of net investment income or the amount by which MAGI exceeds the threshold.
- Tax brackets and bands (C2-P12, C2-P25): long-term gains and qualified dividends stack on top of ordinary taxable income; the bands apply to total taxable income. Worked examples are in [calculation reference cases](../../planning/calculation_reference_cases.md).
- Self-employment tax (C2-P29 to C2-P32): a self-employed person pays both the employee and employer shares of Social Security and Medicare tax, and deducts half of it from income. The Social Security wage base (C6-P05) is shared with W-2 Social Security wages (boxes 3 and 7), which include pre-tax 401(k) deferrals. Category 3 supplies the earnings.
- Social Security (C2-P17, C2-P27): the base amounts are set in the statute and are not indexed for inflation, so more benefits become taxable over time.
- The pro rata rule (C2-P23, C2-P24) is explained in [IRA basis and the pro rata rule](#ira-basis-and-the-pro-rata-rule). C2-P24 records a legal status, not a number; recheck it each tax year.
- Capital-gain rate bands, ordinary-income brackets, deduction limits, QCD limits and other thresholds must be stored as effective-dated tax-year data. Do not hard-code current values in calculation logic.

These are selected parameters, not a complete tax specification. Rules, forms, thresholds and state treatment must be reverified for each tax year before the app presents them as current.

**Sources consulted for Category 2 (checked November 14, 2026):**

- IRS, Working Families Tax Cuts — Individuals and workers (2026 standard deduction amounts and senior deduction): https://www.irs.gov/newsroom/working-families-tax-cuts-individuals-and-workers
- IRS, 2027 tax-year inflation adjustments (Revenue Procedure 2026-35 announcement): https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2027-taxpayers-continue-to-benefit-from-the-working-families-tax-cuts
- IRS, Revenue Procedure 2026-35 (2027 tax rate tables, §3.01; opened December 2, 2026): https://www.irs.gov/pub/irs-drop/rp-26-35.pdf
- IRS, Notice 2025-67 (2026 retirement-plan/IRA limits, including the 2026 QCD limit; opened December 2, 2026): https://www.irs.gov/pub/irs-drop/n-25-67.pdf
- IRS, Notice 2026-66 (2027 retirement-plan/IRA limits, including QCD limit): https://www.irs.gov/pub/irs-drop/n-26-66.pdf
- IRS, Retirement Plans FAQs regarding IRAs (Roth conversions and recharacterization): https://www.irs.gov/retirement-plans/retirement-plans-faqs-regarding-iras
- IRS, Instructions for Form 8606 (IRA basis and conversions): https://www.irs.gov/instructions/i8606
- IRS, Form 8606 (2026 form; Part I lines 6–10, nontaxable share; checked November 29, 2026): https://www.irs.gov/pub/irs-pdf/f8606.pdf
- 26 U.S.C. §408(d)(2), (d)(3)(A)(ii), (d)(8)(D) (aggregation, rollovers to employer plans, QCD ordering; Cornell LII copy of the U.S. Code, checked November 29, 2026): https://www.law.cornell.edu/uscode/text/26/408
- 26 U.S.C. §408A(d)(4)(A) (Roth IRAs aggregated separately; checked November 29, 2026): https://www.law.cornell.edu/uscode/text/26/408A
- IRS, Notice 2014-54 (allocation of pre-tax and after-tax amounts in plan distributions; checked November 29, 2026): https://www.irs.gov/pub/irs-drop/n-14-54.pdf
- Congressional Research Service, In Focus IF11963 (November 5, 2021), proposed Roth conversion changes in H.R. 5376 §138311 (checked November 29, 2026): https://www.congress.gov/crs_external_products/IF/PDF/IF11963/IF11963.2.pdf
- GovInfo, Public Law 117-169 (H.R. 5376, approved August 16, 2022; opened December 2, 2026): https://www.govinfo.gov/app/details/PLAW-117publ169
- IRS, Publication 590-A (IRA contributions and conversions): https://www.irs.gov/publications/p590a
- IRS, Publication 590-B (IRA distributions, RMDs, and QCDs): https://www.irs.gov/publications/p590b
- IRS, Publication 550 (investment income, holding periods, wash sales, capital losses): https://www.irs.gov/publications/p550
- IRS, Net Investment Income Tax: https://www.irs.gov/individuals/net-investment-income-tax
- IRS, Publication 915 (taxation of Social Security benefits): https://www.irs.gov/publications/p915
- IRS, Publication 526 (charitable contributions and gifts of property; the 2025 edition does not yet state the 2026 rules C2-P06 and C2-P07): https://www.irs.gov/publications/p526
- IRS, Publication 505 (2026 withholding, estimated tax, and charitable deduction changes): https://www.irs.gov/publications/p505
- Social Security Administration, POMS HI 01101.010 (IRMAA MAGI and two-year lookback): https://secure.ssa.gov/POMS.NSF/LNX/0601101010
- CMS, 2026 Medicare Parts A & B premiums and deductibles / IRMAA amounts: https://www.cms.gov/newsroom/fact-sheets/2026-medicare-parts-b-premiums-deductibles
- IRS, Publication 544 (sales and other dispositions of assets): https://www.irs.gov/publications/p544
- IRS, Schedule SE (Form 1040) 2026, Part I lines 4a–13 (opened December 1, 2026, for O-2): https://www.irs.gov/pub/irs-pdf/f1040sse.pdf
- IRS, Topic 554, Self-employment tax (updated November 9, 2026; opened December 1, 2026): https://www.irs.gov/taxtopics/tc554

## Category 2 conclusions

- Keep 10 strategies in the broad Category 2 catalog, with a supporting tax-payment capability outside the core strategy count.
- Build the tax engine around multi-year household cash flows and effective-dated rules rather than one-year tax estimates or fixed constants.
- Treat Roth conversions, gain realization, and tax-loss harvesting as reversible planning scenarios; compare the current-year cost with cumulative after-tax effects on each timeline.
- Maintain separate measures for AGI, taxable income, and program-specific MAGI. This is essential because federal tax brackets, capital-gain bands, NIIT, the senior deduction, IRMAA, and ACA subsidies do not all use the same income measure.
- Cross-link to Categories 1, 3, 4, 5, 6, 7, and 8 rather than duplicating contribution, health-care, Social Security, withdrawal, or legacy strategies.
- Use Priority 1/2/3 above as the current implementation discussion baseline. Full state taxation and business-sale calculations should not be assumed in the first release.
- Each strategy record should contain effective tax year, eligibility rules, inputs, tax calculation capability, thresholds, trade-offs, interactions, primary sources, and last-verified date.
