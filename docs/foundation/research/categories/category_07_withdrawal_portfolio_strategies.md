# Category 7 — Withdrawal and portfolio strategies

> Working-pass research prepared November 20, 2026. U.S. retirement-income rules and research examples below are snapshots checked on the stated date. Portfolio-return assumptions and withdrawal-rate estimates are model-dependent, not guarantees; reverify legal rules and current research before product use.

**Status:** Working pass complete.

> **Decision status (November 23, 2026):** This research predates the recorded product decisions. Where they conflict, the decisions in [`decisions_and_hypotheses.md`](../../planning/decisions_and_hypotheses.md) govern. Most relevant here: **D10** (user-selected fixed-real / percentage methods; validated original-owner RMDs only), **D11** (shared annual orchestration), **D12** (deterministic projection plus named stress cases; outcome definitions), **D15** (no security selection or personalized allocation) and **D19** (when specialist legal review is required). The conclusion that the simulation approach remains open, and the note to revisit the priorities after it is decided, are superseded by D12. The Priority 1/2/3 lists below are pre-decision working recommendations; the current candidate launch boundary for this category is in [cross-category synthesis §5.2](../../planning/cross_category_synthesis.md#52-candidate-first-release-capability-boundary).

**Objective:** Help users translate accumulated assets into a sustainable, understandable retirement cash-flow plan. The category should model the amount that must come from the portfolio after wages and guaranteed-income sources, compare withdrawal methods, show how portfolio risk and market-return sequences affect spending, and help users understand the trade-offs among liquidity, current spending, future purchasing power, and remaining assets. It should support both conventional retirement horizons and the longer horizons common to FIRE.

**Audience fit:**
- **Conventional pre-retirees:** people coordinating the first years of portfolio withdrawals with Social Security, pensions, retirement-account rules, and Medicare.
- **FIRE planners:** people who may need portfolio withdrawals to support 40–50 or more years, often before Social Security and Medicare begin.
- **Households with multiple account types:** users with taxable brokerage, Traditional IRA / employer-plan, Roth, and other investment accounts who need a coordinated drawdown plan.
- **Households with guaranteed income:** people combining portfolio withdrawals with Social Security, pensions, or annuity income, including couples with different start dates.
- **Variable-spending households:** people willing to make discretionary spending adjustments when markets, inflation, or household circumstances change.
- **Analytical DIY users:** people who want to compare withdrawal policies, asset-allocation assumptions, historical sequences, stress scenarios, and projected portfolio outcomes.

## Category boundary — what belongs here and what does not

Category 7 owns **portfolio withdrawal sequencing, retirement spending methods funded by investments, portfolio allocation and rebalancing assumptions, and the sustainability analysis of portfolio-funded cash flows**. It determines how much the portfolio is asked to provide, which user-selected withdrawal policy is being tested, and how the investment portfolio changes over time. It consumes income, spending, tax, coverage, and access assumptions from other categories rather than duplicating their calculations.

- **Accumulation and savings decisions** belong in Category 1. Category 1 supplies projected account balances and contribution history. Category 7 owns retirement-stage asset allocation, rebalancing, withdrawal-source management, and portfolio drawdown. Category 1's investment / plan fee optimization remains a cross-link; Category 7 should include applicable fees as return-reducing assumptions.
- **Income tax, capital-gains tax, taxable-distribution calculations, Roth conversion taxation, QCD treatment, and tax-return calculations** belong in Category 2. Category 7 supplies proposed gross withdrawals by account type and consumes the resulting tax / after-tax cash-flow estimates. Category 7 may model an RMD amount as a distribution requirement, but Category 2 owns its taxable-income consequences.
- **Work-exit dates, phased work, wages, and employment income** belong in Category 3. Category 7 consumes those dates and cash flows when calculating the amount that must be funded from investments.
- **Early access to assets, the Rule of 55, 72(t) / SEPP eligibility, Roth conversion ladder access clocks, and early-distribution exceptions** belong in Category 4. Category 7 must not assume an account withdrawal is legally or operationally available merely because a balance exists. Category 4 supplies account-access restrictions and penalties / exception context.
- **Healthcare coverage, premiums, cost sharing, ACA subsidies, Medicare / IRMAA, and HSA-qualified medical spending** belong in Category 5. Category 5 supplies the projected healthcare cash needs and coverage / premium effects. Category 7 does not select investments or account sources specifically to obtain a healthcare subsidy.
- **Social Security, pension, and private-annuity benefit estimates, commencement dates, and survivor payment forms** belong in Category 6. Category 6 supplies gross guaranteed-income amounts and their timing. Category 7 coordinates those amounts with portfolio withdrawals, but does not re-estimate benefits or recommend claiming ages, pension elections, annuity issuers, or annuity purchases.
- **Longevity, long-term-care, life-insurance, survivor balance-sheet, estate, and beneficiary strategies** belong in Category 8. Category 8 supplies relevant longevity horizons, survivor scenarios, care-cost shocks, and legacy goals; Category 7 models the effect of those user-selected assumptions on portfolio withdrawals and remaining assets.

Important distinctions:

- **Total household spending is not the same as the portfolio withdrawal.** The plan should show spending, taxes, healthcare costs, wages, and Category 6 guaranteed income separately, then calculate the portfolio-funded gap on a clearly defined gross- or after-tax basis. Avoid double-counting taxes or premiums already included elsewhere.
- **A withdrawal rate is not a return assumption.** A 4% initial withdrawal rule, for example, does not mean the portfolio earns 4%, nor does it mean withdrawing 4% of the current balance every year.
- **A required minimum distribution is a tax-law distribution floor, not a recommended spending level or a sustainable-withdrawal-rate calculation.** An RMD can exceed the household's spending need; the excess may remain as taxable assets, subject to Category 2's tax treatment.
- **A cash bucket is a liquidity / spending-management approach, not a guarantee against loss or a substitute for a diversified portfolio.** Excess cash can create a return drag; bucket size and replenishment rules should be user-controlled.
- **Average return alone is insufficient.** When withdrawals occur, the order of returns matters. Poor returns early in retirement can impair the portfolio because withdrawals leave fewer assets to participate in a recovery.
- **There is no universal optimal asset allocation or withdrawal sequence.** Results depend on horizon, spending flexibility, guaranteed income, tax status, account restrictions, risk capacity, inflation, fees, and the user's goals.

## Strategy inventory

Retain the following 10 strategies in the broad catalog. This is catalog coverage, not a commitment to implement every calculation or portfolio comparison in the first release.

| # | Strategy | What it addresses | Primary audience / fit |
|---|---|---|---|
| 1 | Portfolio-funded spending-gap planning | Determining the annual amount investments must provide after wages and guaranteed income, with essential and discretionary spending separated | Both; foundational to every drawdown plan |
| 2 | Initial withdrawal-rate and fixed-real-dollar planning | Setting an initial portfolio withdrawal and increasing the dollar amount for inflation; includes the 4% rule as a benchmark rather than a promise | Both; especially conventional retirees seeking stable real spending |
| 3 | Percentage-of-portfolio and RMD-based withdrawals | Taking a defined percentage of the current portfolio or coordinating withdrawals with statutory RMD minimums | Both; users who value balance-linked withdrawals or need RMD coordination |
| 4 | Tax-aware withdrawal sequencing | Comparing taxable, tax-deferred, and Roth distribution orders in coordination with tax-year assumptions and account restrictions | Households with multiple account types; especially large tax-deferred balances |
| 5 | Dynamic spending and withdrawal guardrails | Adjusting withdrawals when portfolio value, withdrawal rate, inflation, or other pre-defined conditions cross user-selected thresholds | Both; people with discretionary spending flexibility |
| 6 | Cash reserve, spending-fund, and bucket strategies | Holding near-term portfolio withdrawals in cash or short-duration reserves and defining how reserves are replenished | Both; especially users who value liquidity and behavioral support |
| 7 | Sequence-of-returns risk management | Testing and responding to poor early-retirement returns, inflation shocks, and prolonged weak markets | Both; especially early retirees and users near retirement |
| 8 | Retirement asset allocation and glidepath planning | Comparing user-supplied stock / bond / cash mixes and time-based allocation paths, including optional bond-tent scenarios | Both; users with material invested portfolios |
| 9 | Rebalancing and withdrawal-source management | Maintaining a user-selected target allocation and coordinating withdrawals with cash flows or overweight asset classes | Both; users with multiple asset classes or accounts |
| 10 | Portfolio sustainability and stress testing | Evaluating whether planned withdrawals remain supportable across deterministic, historical, and stochastic return / inflation scenarios | Both; foundational analytical capability for longer retirement horizons |

## Strategy notes and modeling implications

1. **Portfolio-funded spending-gap planning**

   **What it is / best fit:** Start with the household's projected spending and identify which portion must be funded by investment assets in each year. This is the connecting calculation between Categories 3, 5, 6, and 7. A household may have a large portfolio but need relatively modest withdrawals after wages, Social Security, pensions, or annuity income are included; another household may have little guaranteed income and depend heavily on the portfolio.

   **Inputs:** Annual essential and discretionary spending, one-time expenses, inflation assumptions, tax cash flows from Category 2, healthcare costs from Category 5, wages / self-employment / part-time income from Category 3, and gross guaranteed-income streams from Category 6. Include start and end dates for each person and income source.

   **Modeling implications:** Show at least three annual amounts separately: total planned spending, nonportfolio income, and gross / net portfolio funding required. Make the basis explicit: pre-tax cash flow and after-tax spendable cash are not interchangeable. If the withdrawal creates incremental income tax, the tax engine must feed that amount back into the funding need rather than treating the gross withdrawal as spendable cash. Preserve essential versus discretionary spending so later strategies can show which expenses could realistically flex.

   **App scope:** This should be the central Category 7 calculation and should feed the year-stepped timeline. It is not a substitute for each source category's specialist calculation.

2. **Initial withdrawal-rate and fixed-real-dollar planning**

   **What it is / best fit:** A fixed-real withdrawal method begins with a selected percentage of the portfolio at retirement and then increases the dollar withdrawal over time to account for inflation, regardless of the current portfolio balance. The familiar 4% rule is a historical rule of thumb of this type; it is not a 4% withdrawal from the current balance every year. It comes from Bengen (1994), who found that a 4% first-year withdrawal, then raised for inflation, should be safe for at least 30 years in U.S. historical data ([Bengen, *Determining Withdrawal Rates Using Historical Data*, Journal of Financial Planning, October 1994; FPA reprint](https://www.financialplanningassociation.org/sites/default/files/2021-04/MAR04%20Determining%20Withdrawal%20Rates%20Using%20Historical%20Data.pdf)).

   **Potential benefit:** A simple starting benchmark helps users understand the relationship among portfolio size, spending gap, retirement horizon, and an initial withdrawal assumption. The method provides a stable inflation-adjusted spending target when the portfolio can support it.

   **Trade-offs / common mistakes:** A fixed-real method can continue increasing withdrawals after a severe market decline, intensifying sequence-of-returns risk. Results are sensitive to the asset mix, fees, inflation, the retirement start date, the horizon, and the definition of success. Many traditional studies assume a 30-year period; that horizon is not automatically appropriate for a 40–50-year FIRE plan. Do not display a single percentage as a guaranteed safe rate or imply that an historical backtest covers all future markets.

   **App scope:** Allow users to set the initial dollar amount or initial rate, the portfolio value used as the starting denominator, the inflation index / assumption, the retirement horizon, and whether nonportfolio income is included in the spending target. Show the subsequent withdrawal rate as a percentage of the changing portfolio as a separate diagnostic.

3. **Percentage-of-portfolio and RMD-based withdrawals**

   **What it is / best fit:** A constant-percentage approach applies a user-selected percentage to the current portfolio balance each year. An RMD-based approach uses the applicable statutory distribution period to calculate a minimum distribution from eligible tax-deferred accounts. These methods are related because both can make withdrawals respond to current balances, but they are not the same rule.

   **Potential benefit:** Percentage-based withdrawals adjust spending down after portfolio losses and up after portfolio gains. They reduce the risk of exhausting a portfolio solely through withdrawals that exceed the current balance over time, but do not guarantee that the resulting income will meet household needs. RMD calculations can help users coordinate statutory distributions with their broader drawdown plan.

   **Trade-offs / common mistakes:** A constant percentage can produce large swings in spendable income, especially after a market decline. An RMD is a required minimum, not an estimate of what the household can sustainably spend. If RMDs exceed planned spending, the model should show the excess distribution and its destination rather than silently treating it as consumption. Account-specific aggregation rules, plan terms, beneficiary status, birth cohort, and continued-employment exceptions make a complete RMD engine more complex than a generic age-based percentage.

   **App scope:** Support a simple percentage-of-current-balance method as a distinct user-selected option. Treat RMD calculation as an effective-dated rule capability with account-type and owner-level inputs. Use the IRS tables and rules for the relevant tax year; Category 2 calculates taxable amounts and downstream tax effects. Do not assume that one account's distribution satisfies another account's RMD.

4. **Tax-aware withdrawal sequencing**

   **What it is / best fit:** A household may hold assets in taxable brokerage, Traditional IRA / 401(k) / 403(b) / 457(b), Roth IRA / designated Roth, and other account types. A distribution order determines which assets are used to meet the portfolio-funded spending gap in a given year.

   **Potential benefit:** A common starting sequence is taxable assets first, tax-deferred accounts next, and Roth assets last; Vanguard calls it a helpful starting place that may not be ideal for everyone ([Vanguard, *Principles for Retirement Income*, "Tax-efficient withdrawal order"](https://corporate.vanguard.com/content/dam/corp/research/pdf/vanguard_principles_retirement_income.pdf)). This can defer tax on retirement accounts and allow Roth assets to continue tax-free growth when qualified-distribution rules are met. It can be a useful baseline to compare with proportional withdrawals or other user-defined sequences.

   **Trade-offs / common mistakes:** The taxable-first / tax-deferred / Roth-last order is not universally optimal. RMDs, current and future tax brackets, Roth-conversion windows, capital gains, ACA / IRMAA thresholds, charitable giving, inherited-account rules, state taxes, survivor filing status, and estate goals can change the result. Drawing down taxable assets first can also reduce liquidity or flexibility later. A traditional IRA withdrawal is only partly taxable when the owner has IRA basis; Category 2 calculates the split with the [pro rata rule](category_02_tax_optimization.md#ira-basis-and-the-pro-rata-rule). The category must not hard-code a simplistic order or present it as individualized tax advice.

   **App scope:** Provide transparent, reversible withdrawal-order scenarios, including taxable-first, tax-deferred-first, Roth-first, and proportional / user-defined approaches where the model has the required data. Category 7 determines the gross source amounts; Category 2 calculates the tax consequences, realized gains, taxable income, MAGI, and withholding. Category 4 supplies early-access constraints; do not bypass its account eligibility logic.

5. **Dynamic spending and withdrawal guardrails**

   **What it is / best fit:** Dynamic spending changes the amount withdrawn as portfolio performance and the household's funding position change. Guardrails define in advance the conditions that permit or require a spending adjustment. Examples include reducing discretionary spending when the current withdrawal rate rises above a selected ceiling, limiting annual raises after strong markets, or suspending an inflation increase after a weak year.

   **Potential benefit:** Spending flexibility can reduce the pressure to sell assets during a downturn and may support a higher initial withdrawal than a rigid inflation-adjusted method. It can also help users distinguish expenses that must be protected from those that can be delayed or reduced.

   **Trade-offs / common mistakes:** A higher initial withdrawal under a flexible method is not equivalent to the same level of stable real spending. Households with limited discretionary spending may have little room to adjust. A guardrail that is too loose may not respond early enough; one that is too strict may create an unacceptable lifestyle reduction. Users need to understand both the potential improvement in portfolio sustainability and the possible reduction in annual spending.

   **App scope:** Let users compare a fixed-real baseline with a selected rule-based method. Expose the trigger, measurement date, increase / decrease cap, floor / ceiling, and whether changes apply to the total budget or only discretionary spending. Show each trigger year and the before / after spending amount on the timeline. Example percentages from a research illustration should not be treated as default rules.

6. **Cash reserve, spending-fund, and bucket strategies**

   **What it is / best fit:** A spending fund holds a defined amount of near-term portfolio withdrawals in liquid cash or cash-like assets. A bucket strategy extends this concept by segmenting assets by the approximate time until they are expected to be spent, often with a near-term cash bucket, an intermediate fixed-income bucket, and a longer-term growth bucket.

   **Potential benefit:** A visible cash reserve can make monthly spending easier, reduce the need to sell investments for routine transfers, and provide behavioral comfort during volatility. A time-segmented approach may help some investors maintain a long-term allocation instead of reacting emotionally to daily market moves.

   **Trade-offs / common mistakes:** Cash is not costless: a large reserve can create cash drag and reduce long-term growth, particularly when cash yields lag inflation or a diversified portfolio. A bucket structure does not eliminate market risk or create new return; outcomes depend on the total allocation and the rules for replenishing buckets. A rigid rule to spend only from cash until it is empty may cause undesirable asset sales later.

   **App scope:** Model the reserve as part of the total portfolio, not as additional wealth. Allow the user to set a cash target in months / years of planned portfolio withdrawals, specify eligible cash-like assets and an assumed yield, and choose a replenishment rule. Support both fixed-period and opportunistic replenishment from interest / dividends or assets that are overweight relative to the target allocation. Make the opportunity cost and cash drag visible.

7. **Sequence-of-returns risk management**

   **What it is / best fit:** Sequence-of-returns risk is the risk that poor investment returns occur near the start of withdrawals, when spending distributions reduce the assets available to participate in a later recovery. The same average return can produce very different results when the order of annual returns changes. It is especially important around the retirement transition and during the first years of withdrawals, but later-life withdrawals and inflation shocks can also matter.

   **Potential benefit:** Explicit scenario testing can show why the average long-term return is not enough to assess a plan. It can reveal whether the household has room to reduce discretionary spending, whether a cash reserve is large enough for its chosen purpose, and how different allocation paths change drawdown risk.

   **Trade-offs / common mistakes:** Do not treat a cash bucket, bond tent, or lower-equity allocation as a guaranteed solution. Defensive assets can reduce some volatility but may also reduce expected growth or fail to protect against inflation. A higher equity allocation can create a different mix of drawdown and longevity risks. The model should show trade-offs rather than label one asset mix as a universal sequence-risk fix.

   **App scope:** Include deterministic shock scenarios such as poor returns in the first several retirement years, a high-inflation period, a prolonged low-return period, and a user-selected market decline. Later phases can add historical rolling-period analysis and stochastic simulation. Allow users to test spending adjustments, reserve levels, and user-supplied allocation paths against the same return scenario.

8. **Retirement asset allocation and glidepath planning**

   **What it is / best fit:** Asset allocation is the distribution of the portfolio across broad asset classes such as equities, fixed income, cash, and inflation-sensitive assets. A glidepath changes the mix over time. A conventional declining glidepath generally reduces equity exposure as the investor ages; a bond tent is a different, temporary path that may increase defensive assets into the retirement transition and later rebuild equity exposure.

   **Potential benefit:** A diversified allocation balances the need for near-term liquidity with long-term growth and purchasing-power protection. A time-based path can help users visualize the effect of changing portfolio risk before and after retirement.

   **Trade-offs / common mistakes:** No allocation is optimal for every household. Risk tolerance, capacity to absorb losses, guaranteed-income coverage, time horizon, taxes, fees, and spending flexibility all matter. Bonds have interest-rate, credit, and inflation risks; cash has inflation and opportunity-cost risk; equities can experience substantial drawdowns. Do not infer a suitable allocation from age alone or present an allocation range as personalized advice.

   **App scope:** Start with user-entered high-level asset-class percentages and expected return / risk assumptions. Allow the user to compare a static allocation with selected glidepath or bond-tent scenarios. Defer specific funds, securities, model portfolios, and automated allocation recommendations pending product and legal review.

9. **Rebalancing and withdrawal-source management**

   **What it is / best fit:** Rebalancing returns the portfolio toward the user's selected target mix after market movements cause the weights to drift. In retirement, withdrawals and reserve replenishment can be coordinated with this process: for example, cash flows or withdrawals can be sourced from an overweight asset class rather than selling a fixed asset regardless of market conditions.

   **Potential benefit:** A disciplined process can keep the portfolio's risk exposure aligned with the user's stated target and can make withdrawals part of routine portfolio maintenance. New cash flows, dividends, interest, and required distributions may sometimes be directed to underweight or liquid portions of the portfolio.

   **Trade-offs / common mistakes:** Rebalancing can create transaction costs and taxable gains in taxable accounts. Rebalancing too frequently can be unnecessary; never rebalancing can allow risk to drift substantially. Using an overweight asset class as the withdrawal source does not mean it should always be sold, and an RMD does not automatically dictate the best asset to liquidate. Category 2 owns realized-gain and tax estimates.

   **App scope:** Allow a time-based or allocation-band rebalancing assumption and expose the chosen withdrawal-source policy. Support an educational comparison of periodic rebalancing with cash-flow / threshold-based rebalancing. Do not generate security-level trades or personalized buy / sell instructions.

10. **Portfolio sustainability and stress testing**

   **What it is / best fit:** Sustainability testing evaluates whether a selected withdrawal and investment policy can support the household's spending goals across a defined planning horizon and uncertain market / inflation paths. It is a calculation capability that should accompany every withdrawal method rather than a separate claim that a particular method is safe.

   **Potential benefit:** Multiple scenario types can communicate uncertainty more honestly than one deterministic ending balance. Historical sequences show what happened in selected past periods; deterministic stress scenarios isolate a specified shock; Monte Carlo or other stochastic methods estimate a distribution of possible outcomes based on assumptions.

   **Trade-offs / common mistakes:** These methods answer different questions. Historical results depend on the available history and period selection. Deterministic scenarios do not assign probabilities unless explicitly designed to do so. Monte Carlo probabilities depend on assumed returns, volatility, correlations, inflation, fees, and model structure. A high simulated success percentage is not a guarantee and does not mean every year of planned spending is met.

   **App scope:** Report more than a single success score: probability or count of portfolio depletion under stated assumptions, years and amount of spending shortfall, essential-spending coverage, lowest projected real balance, after-tax income where supported, and ending assets / bequest range. Define success explicitly and keep portfolio survival separate from spending adequacy.

## Trigger and timing classification

Base trigger types are defined once in the [strategy catalog index](../strategy_catalog_index.md#trigger-types). Each label below shows its base type in brackets.

- **Continuous / annual review:** [Continuous] spending needs, portfolio withdrawals, cash reserve, allocation drift, and rebalancing can be reviewed each planning year and after material changes.
- **Retirement-transition-triggered:** [Event] the first portfolio withdrawal, change in work status, end of employment income, or start of a new spending phase changes the funding gap.
- **Income-start-triggered:** [Event] Social Security, pension, annuity, part-time work, or other income starts / stops and changes the amount required from the portfolio.
- **Age- and law-triggered:** [Age] RMD requirements begin according to the applicable birth cohort and account rules; age-based access rules and tax rules are maintained by Categories 2 and 4.
- **Market- and threshold-triggered:** [Condition / threshold] a portfolio decline, withdrawal-rate threshold, inflation shock, allocation-band breach, or reserve shortfall may trigger a user-selected adjustment.
- **Life-event-triggered:** [Event] a household change, survivor event, relocation, care-cost shock, inheritance, or major one-time expense can change spending, income, horizon, or asset availability. Coordinate with Categories 3, 5, 6, and 8.

These trigger types support strategy discovery along the year-stepped, forkable planning timelines. They do not prescribe detailed timeline UX or imply that every market movement should generate an alert.

## Key inputs and calculation scope

**Household and spending inputs:**
- Household members, dates of birth, filing status, retirement dates, and the selected planning horizon for each person.
- Annual essential and discretionary expenses, one-time purchases, debt payments, planned spending changes, and user-selected inflation assumptions.
- Healthcare premiums and out-of-pocket estimates from Category 5; do not independently recreate coverage or IRMAA calculations.
- Wages, part-time income, and other employment cash flows from Category 3.
- Gross Social Security, pension, and annuity payment amounts, start dates, and survivor assumptions from Category 6.

**Portfolio and account inputs:**
- Account owner, account type, current and projected balance, tax registration, and whether the account is an IRA, employer plan, Roth account, taxable brokerage, HSA, or other asset.
- Account availability / distribution constraints and any early-access conditions supplied by Category 4.
- Taxable-account basis / unrealized gain information and Roth / after-tax basis information when needed for Category 2.
- Broad asset-class allocation, expected nominal or real returns, volatility / correlation assumptions where used, inflation assumptions, fees, and cash yield.
- Cash reserve target, spending-fund size, bucket definitions, withdrawal policy, rebalancing frequency / thresholds, and reserve replenishment rules.
- RMD birth cohort, eligible account type, prior-year-end account balance, applicable beneficiary / spouse facts, and the correct IRS distribution table / factor where RMD calculation is supported.

**Reasonable Category 7 calculation / explanation scope:**
- Annual household spending gap and portfolio withdrawal need, showing gross versus after-tax measures clearly.
- User-selected systematic withdrawal policies and annual portfolio balances by account type and broad asset class.
- Basic RMD amount calculation as a withdrawal requirement for supported accounts, using effective-dated official tables and account-level constraints.
- Transparent comparison of user-selected withdrawal orders, with Category 2 calculating tax and MAGI effects.
- Deterministic stress testing and, in a later priority, historical / stochastic outcome distributions.
- Portfolio allocation, cash reserve, and rebalancing scenario comparisons based on user-entered or clearly disclosed assumptions.

## Proposed first-release prioritization

The following are working product priorities, not finalized engineering estimates or release commitments.

**Priority 1 — core annual cash-flow and withdrawal simulation**
- Calculate the portfolio-funded spending gap using wage / work income from Category 3, healthcare costs from Category 5, and gross guaranteed-income streams from Category 6.
- Support an initial fixed-real-dollar withdrawal method, a user-selected percentage-of-current-balance method, and a basic RMD calculation / input workflow for supported account types.
- Track balances by taxable, tax-deferred, and Roth account type; allow transparent withdrawal-order scenarios and pass gross distribution amounts to Category 2 for tax results.
- Accept user-entered broad asset allocation, return, inflation, and fee assumptions. Include a basic diversified portfolio model without recommending securities or a specific allocation.
- Provide deterministic sequence-risk scenarios, including a poor early-retirement return sequence and an inflation shock, and show spending / balance effects by year.
- Display essential versus discretionary spending, portfolio withdrawals, taxes, and ending balances separately.

**Priority 2 — flexible spending and richer risk analysis**
- Add user-configurable spending guardrails, annual increase / decrease caps, and discretionary-spending floors / ceilings.
- Add cash spending-fund and bucket scenarios, including target reserve size and replenishment rules.
- Add historical rolling-period backtests and Monte Carlo or comparable stochastic analysis, with explicit assumptions and outcome distributions.
- Add user-controlled static versus glidepath allocation comparisons, including educational bond-tent scenarios and allocation-band rebalancing.
- Improve RMD coordination, multiple account-owner / household scenarios, and advanced tax-aware withdrawal sequencing in collaboration with Category 2.

**Priority 3 — advanced automation and specialized methods**
- Account aggregation, holdings-level data, tax-lot-aware withdrawal sourcing, and direct financial-institution integrations.
- Advanced dynamic guardrail research, more specialized bucket maintenance rules, and detailed multi-account distribution optimization.
- Sophisticated asset-class correlation / capital-market assumptions and customized historical / stochastic scenario libraries.
- Any automated portfolio construction, security-level investment recommendations, trading, or compensated referrals should remain deferred pending specialist legal, compliance, data, and product review.

These priorities should be revisited after the project's overall first-release scope and simulation approach are decided. *(Closed by D12.)*

## Modeling boundaries and safety controls

- **No universal safe withdrawal rate:** label the initial rate as an assumption / benchmark tied to a stated horizon, portfolio mix, inflation method, fee assumption, and outcome definition. Never call it guaranteed or suitable for every user.
- **Separate return and withdrawal assumptions:** users should be able to inspect the portfolio return path and the withdrawal rule independently. A fixed 4% initial withdrawal is not the same as earning a 4% return or withdrawing 4% of the current balance every year.
- **Define success and shortfall:** portfolio survival, meeting essential expenses, meeting total desired spending, and leaving a target bequest are different outcomes. Show them separately rather than compressing them into an unexplained score.
- **Make uncertainty visible:** distinguish deterministic projections, historical backtests, and stochastic simulations. Show the assumptions, period / data source, probability meaning, and limitations alongside each result.
- **Avoid return-sequence blindness:** show the effect of a poor early sequence and allow the same average return to be tested in different orders. Do not imply that cash reserves or a bond tent eliminate sequence risk.
- **Protect purchasing power:** expose inflation assumptions and, where useful, alternative spending inflation for healthcare or other categories. Do not assume all spending rises at the same rate.
- **Respect account rules:** enforce Category 4 access restrictions and Category 2 tax logic. An available balance is not necessarily an available or tax-free distribution.
- **Keep asset allocation user-directed:** the initial model should compare user-supplied broad asset mixes and hypothetical glidepaths. A personalized allocation suggestion, specific investment recommendation, or trade instruction requires separate legal and regulatory analysis.
- **Avoid false precision:** round outputs appropriately and explain that portfolio return / inflation forecasts are uncertain. A 90% simulation result is conditional on its model assumptions and is not a 90% guarantee for a specific person.

The project already identifies specialist legal review as necessary for the investment-advice boundary. Category 7 makes that review especially important because withdrawal, asset-allocation, and rebalancing features can move from general education and scenario modeling toward personalized investment recommendations depending on the user experience, marketing, and how the calculations are presented. A disclaimer alone does not determine the regulatory status. *(Timing of the review: see D19.)*

**Defer or refer:**
- Security selection, fund / ETF recommendations, personalized target allocations, investment manager selection, trading, and custody.
- Tax-return preparation, individualized tax advice, complex inherited-account determinations, legal interpretation of plan documents, and detailed distribution eligibility where Category 4 or a qualified professional must confirm the facts.
- Guaranteed return, guaranteed withdrawal rate, guaranteed lifetime income, or a claim that an investment mix eliminates market / longevity risk.
- Any optimization that purports to identify the single best investment strategy for an individual without specialist legal and regulatory review.

## Rule concepts (United States)

The following rule and research concepts demonstrate why withdrawal strategies must be assumption-driven and why statutory distribution rules should be separated from portfolio sustainability analysis. They are not a complete calculation specification. Values are in the Parameters table below.

| Topic | Verified planning implication | Category ownership / modeling note |
|---|---|---|
| Required minimum distribution starting age | The applicable age depends on birth year (C7-P01); IRS proposed regulations address the statutory overlap for the 1959 birth cohort | Category 7 calculates required distributions where supported. Preserve birth date and effective rule version; required beginning dates also depend on account / plan type, retirement status, and applicable exceptions |
| RMD calculation basis | The owner's RMD is generally based on the prior December 31 account balance divided by the applicable distribution period from the IRS table; a different table can apply for a much younger sole spouse beneficiary (C7-P02) | Category 7 owns the gross distribution requirement; Category 2 owns taxable-income treatment. Do not treat an RMD as a spending recommendation |
| Roth owner lifetime RMDs | Roth IRAs and designated Roth accounts in employer plans generally do not require lifetime RMDs for the original account owner; beneficiary distribution rules still apply | Category 7 must distinguish account type and owner / beneficiary status |
| Initial withdrawal-rate benchmark | Morningstar's annual retirement-income update reports a base-case starting rate (C7-P03) for a stated horizon and modeled probability of having assets remaining | Research benchmark only, not an IRS rule, guarantee, or FIRE default. The study's assumptions and definition of success must be displayed |
| Flexible withdrawal-rate research | Morningstar's 2025 annual study, used in its 2026 update, reports that selected flexible methods can support materially higher starting withdrawals (C7-P04) when spending can change with portfolio conditions | Do not compare a flexible starting percentage with a fixed-real percentage as though both provide the same year-by-year spending stability |
| Dynamic spending example | Vanguard's 2026 research illustrates one hypothetical dynamic-spending policy with capped annual increases and decreases (C7-P05) | This is a study illustration, not a recommended or default guardrail. The app should expose user-controlled rules |
| Cash spending fund example | Vanguard's 2026 retirement-income research describes a balanced spending-fund example (C7-P06) and illustrates the potential wealth drag from holding a larger cash reserve | Educational reference only; reserve size, cash yield, and opportunity cost depend on household circumstances and market conditions |
| Asset allocation and rebalancing | SEC investor education explains diversification across and within asset classes and rebalancing toward a target allocation, while noting that rebalancing may create transaction fees or tax consequences | Category 7 supports broad, user-entered allocation and rebalancing scenarios; Category 2 calculates tax effects |

## Parameters (United States)

Values as checked November 20, 2026. They are snapshots: reverify each value against its source before product use. Parameter IDs are permanent; other documents refer to them.

**Change risk:** *Annual* = indexed or reset each year. *Sunset YYYY* = ends by law after that year. *Pending* = legislation or a proposed rule may change it. *Stable* = set by law, not indexed.

| ID | Parameter | Value | Year | Source | Change risk |
|---|---|---|---|---|---|
| C7-P01 | RMD applicable age | 73 for birth years 1951–1959 (1959 per IRS proposed regulations); 75 for people born on or after January 1, 1960 | 2026 | [IRS RMD topics](https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-required-minimum-distributions-rmds); [IRS IRB 2024-33](https://www.irs.gov/irb/2024-33_IRB) | Pending |
| C7-P02 | Spouse-beneficiary table condition | A different distribution table can apply when the sole beneficiary is a spouse more than 10 years younger | 2026 | [IRS Pub 590-B](https://www.irs.gov/publications/p590b) | Stable |
| C7-P03 | Research benchmark: base-case starting withdrawal rate | 3.9% (Morningstar; inflation-adjusted spending, 30-year horizon, 90% modeled probability of assets remaining) | 2026 | [Morningstar safe withdrawal rate 2026](https://www.morningstar.com/retirement/whats-safe-retirement-withdrawal-rate-2026); [Morningstar state of retirement income 2026](https://www.morningstar.com/business/insights/research/the-state-of-retirement-income) | Annual |
| C7-P04 | Research benchmark: flexible-method starting withdrawal rates | Up to about 5.7% in Morningstar's tested configurations (2025 study used in its 2026 update) | 2026 | [Morningstar boosting starting withdrawal rates](https://www.morningstar.com/retirement/best-strategies-boosting-starting-withdrawal-rates-retirement); [Morningstar state of retirement income 2026](https://www.morningstar.com/business/insights/research/the-state-of-retirement-income) | Annual |
| C7-P05 | Research illustration: dynamic-spending caps | Annual increases capped at 5% and decreases capped at 2.5% (Vanguard hypothetical policy) | 2026 | [Vanguard principles for retirement income 2026](https://corporate.vanguard.com/content/dam/corp/research/pdf/vanguard_principles_retirement_income.pdf) | Annual |
| C7-P06 | Research illustration: cash spending fund | About 12 months of planned portfolio withdrawals (Vanguard example) | 2026 | [Vanguard principles for retirement income 2026](https://corporate.vanguard.com/content/dam/corp/research/pdf/vanguard_principles_retirement_income.pdf) | Annual |
| C7-P07 | Uniform Lifetime Table distribution periods (extract) | Age 72: 27.4; 73: 26.5; 74: 25.5; 75: 24.6; 76: 23.7; 77: 22.9; 78: 22.0; 79: 21.1; 80: 20.2 (full table in source) | Current regulation (eCFR as of August 13, 2026) | [26 CFR 1.401(a)(9)-9(c)](https://www.ecfr.gov/current/title-26/chapter-I/subchapter-A/part-1/subject-group-ECFR6f8c3724b50e44d/section-1.401(a)(9)-9) | Stable |
| C7-P08 | Long-run inflation assumption (PRD inflation pre-fill, item 8b) | CPI-W ultimate annual rate of change: 2.40% intermediate; 3.00% low-cost; 1.80% high-cost alternative. The intermediate rate is reached in 2028 | 2026 report (long-range period) | [SSA 2026 Trustees Report, economic assumptions](https://www.ssa.gov/OACT/TR/2026/V_B_econ.html); [SSA 2026 long-range economic assumptions](https://www.ssa.gov/oact/TR/2026/2026_Long-Range_Economic_Assumptions.pdf) (June 9, 2026; "unchanged from the 2025 report"). Opened December 1, 2026 | Annual |
| C7-P09 | Research reference: Vanguard 10-year return forecast | U.S. equities 4.8%–6.8% a year; U.S. aggregate bonds 5.1%–6.1% a year (ranges; 10-year annualized) | As of September 30, 2026 (page dated October 21, 2026) | [Vanguard return forecasts](https://corporate.vanguard.com/content/corporatesite/us/en/corp/vemo/vemo-return-forecasts.html). Opened December 1, 2026 | Annual |
| C7-P10 | Research reference: J.P. Morgan Long-Term Capital Market Assumptions | U.S. large cap equity 7.5% a year over a 10- to 15-year horizon (2027 edition). U.S. aggregate bond value not stated | 2027 edition (data as of September 2026; released October 19, 2026) | [J.P. Morgan 2027 LTCMA press release (U.S.)](https://am.jpmorgan.com/us/en/asset-management/institutional/about-us/media/press-releases/jp-morgan-releases-2027-long-term-capital-market-assumptions/). Opened December 2, 2026 | Annual |
| C7-P11 | Research reference: Schwab Long-Term Capital Market Expectations | U.S. large-cap equities 5.9% a year; U.S. aggregate bonds 4.8% a year, 2026–2035 | 2026 edition (January 2, 2026; data as of October 31, 2025) | [Schwab 2026 long-term capital market expectations](https://www.schwabassetmanagement.com/story/schwabs-long-term-capital-market-expectations). Opened December 1, 2026 | Annual |

### Concept notes for these parameters

- *Annual* for C7-P03 to C7-P06 means the research is republished each year, not that the law changes.
- C7-P03 to C7-P06 are research benchmarks and illustrations. They are not IRS rules, guarantees, recommended defaults or FIRE defaults. Show each study's assumptions and its definition of success.
- C7-P07 is an extract for the reference cases, checked November 29, 2026. Treasury can update the life-expectancy tables by regulation, so store the table version with each calculation. The table applies to distribution calendar years beginning on or after January 1, 2022 ([T.D. 9930, 85 FR 72472](https://www.govinfo.gov/content/pkg/FR-2020-11-12/html/2020-24723.htm); verified November 30, 2026). Change risk stays Stable: the regulation has no automatic updates, but the agencies plan to review the tables at the earlier of 10 years or a new mortality study, so expect a review by about 2030.
- Do not compare a flexible starting rate (C7-P04) with a fixed-real rate (C7-P03) as though both give the same year-by-year spending stability.
- "The 4% rule" stays in the prose as the name of a historical rule of thumb.
- C7-P08 is the one official long-run inflation value that the PRD pre-fills (item 8b, December 1, 2026). It is an SSA actuarial assumption, not a forecast by the app. It is the CPI-W, the index that also sets the Social Security COLA. It is a national price index, not a forecast of any one household's spending mix; health costs have their own growth input (C5-P23, C5-P24).
- C7-P09 to C7-P11 are published capital-market assumptions for the PRD return reference panel (F-W10). They are not IRS rules, forecasts by the app or recommended values. **Experts disagree:** the U.S. stock values range from 4.8% (low end of the Vanguard range) to 7.5% (J.P. Morgan), with different horizons and dates. Show each one with its source, horizon and date; do not average them or pre-select one (D15).
- The applicable age (C7-P01) depends on birth date and the rule version in effect. Required beginning dates also depend on account / plan type, retirement status and exceptions.

**Sources added December 1, 2026 (opened that day) for C7-P08 to C7-P11:**

- Social Security Administration, *2026 OASDI Trustees Report, V.B Economic Assumptions and Methods*: https://www.ssa.gov/OACT/TR/2026/V_B_econ.html
- Social Security Administration, Office of the Chief Actuary, *The 2026 Long-Range Economic Assumptions* (June 9, 2026): https://www.ssa.gov/oact/TR/2026/2026_Long-Range_Economic_Assumptions.pdf
- Congressional Budget Office, *The Budget and Economic Outlook: 2026 to 2036* (February 11, 2026), checked as the other candidate inflation source: https://www.cbo.gov/publication/61882
- Vanguard, *Setting realistic expectations* (return forecasts, October 21, 2026): https://corporate.vanguard.com/content/corporatesite/us/en/corp/vemo/vemo-return-forecasts.html
- J.P. Morgan Asset Management, *J.P. Morgan releases 2027 Long-Term Capital Market Assumptions* (U.S. press release, October 19, 2026; opened December 2, 2026): https://am.jpmorgan.com/us/en/asset-management/institutional/about-us/media/press-releases/jp-morgan-releases-2027-long-term-capital-market-assumptions/
- Schwab Asset Management, *Schwab's 2026 Long-Term Capital Market Expectations* (January 2, 2026): https://www.schwabassetmanagement.com/story/schwabs-long-term-capital-market-expectations

**Sources consulted for Category 7 (checked November 20, 2026):**

- Internal Revenue Service, *Retirement Topics — Required Minimum Distributions*: https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-required-minimum-distributions-rmds
- Internal Revenue Service, *Internal Revenue Bulletin 2024-33* (Required Minimum Distributions — Final Regulations, T.D. 10001, and proposed clarification that the 1959 birth cohort's applicable age is 73): https://www.irs.gov/irb/2024-33_IRB
- Electronic Code of Federal Regulations, *26 CFR § 1.401(a)(9)-2 — Distributions commencing during an employee's lifetime* (applicable-age rules; the 1959 paragraph is reserved in the final regulation text): https://www.ecfr.gov/current/title-26/section-1.401(a)(9)-2
- Internal Revenue Service, *Retirement Plan and IRA Required Minimum Distributions FAQs*: https://www.irs.gov/retirement-plans/retirement-plan-and-ira-required-minimum-distributions-faqs
- Internal Revenue Service, *Publication 590-B — Distributions from Individual Retirement Arrangements*: https://www.irs.gov/publications/p590b
- U.S. Securities and Exchange Commission / Investor.gov, *Beginner's Guide to Asset Allocation, Diversification, and Rebalancing*: https://www.investor.gov/additional-resources/general-resources/publications-research/info-sheets/beginners-guide-asset
- U.S. Securities and Exchange Commission / Investor.gov, *How Fees and Expenses Affect Your Investment Portfolio — Investor Bulletin* (July 23, 2025): https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/updated
- Morningstar, *The State of Retirement Income for 2026*: https://www.morningstar.com/business/insights/research/the-state-of-retirement-income
- Morningstar, *What's a Safe Retirement Withdrawal Rate for 2026?* (December 3, 2025): https://www.morningstar.com/retirement/whats-safe-retirement-withdrawal-rate-2026
- Morningstar, *The Best Strategies for Boosting Starting Withdrawal Rates in Retirement* (February 17, 2026): https://www.morningstar.com/retirement/best-strategies-boosting-starting-withdrawal-rates-retirement
- Morningstar, *How Do You Maintain a Bucket System for Your Retirement Portfolio?* (May 29, 2025): https://www.morningstar.com/retirement/how-do-you-maintain-bucket-system-your-retirement-portfolio
- Vanguard, *Principles for Retirement Income* (2026; includes the tax-efficient withdrawal order): https://corporate.vanguard.com/content/dam/corp/research/pdf/vanguard_principles_retirement_income.pdf
- William P. Bengen, *Determining Withdrawal Rates Using Historical Data*, Journal of Financial Planning (October 1994; FPA 2004 reprint, opened December 2, 2026): https://www.financialplanningassociation.org/sites/default/files/2021-04/MAR04%20Determining%20Withdrawal%20Rates%20Using%20Historical%20Data.pdf
- Financial Planning Association, Jonathan T. Guyton and William J. Klinger, *Decision Rules and Maximum Initial Withdrawal Rates*, *Journal of Financial Planning* (March 2006): https://www.financialplanningassociation.org/article/journal/MAR06-decision-rules-and-maximum-initial-withdrawal-rates
- Wade D. Pfau, *The Four Approaches to Managing Retirement Income Risk* (2019): https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3501673

## Category 7 conclusions

- Keep all 10 strategies in the broad Category 7 catalog. They cover the full drawdown lifecycle, from determining the portfolio-funded spending gap through withdrawal-policy selection, account sourcing, sequence-risk responses, allocation, and ongoing monitoring.
- Make the portfolio-funded spending gap the core calculation. The app should combine the user's spending assumptions with wage income from Category 3, healthcare costs from Category 5, and guaranteed-income cash flows from Category 6 before calculating portfolio withdrawals.
- Compare fixed-real, percentage-based, RMD-based, and dynamic methods as distinct policies. Do not collapse them into a single "safe withdrawal rate" or imply that they provide equivalent spending stability.
- Treat tax-aware account sequencing as a Category 7 decision supported by Category 2's tax engine. A taxable-first / tax-deferred / Roth-last sequence is a useful baseline scenario, not a universal optimum.
- Treat RMDs as legal distribution requirements, not spending advice. Use effective-dated, account-specific rules and keep tax calculation in Category 2.
- Include sequence-of-returns risk as a first-class scenario dimension, especially for FIRE users and households near the retirement transition. Show the role and limits of spending flexibility, cash reserves, allocation, and rebalancing.
- Keep the initial investment model broad and user-directed. Use user-supplied assumptions and broad asset classes; do not select securities, recommend a personalized portfolio, or generate trades.
- Show portfolio survival, spending adequacy, essential-expense coverage, taxes, and ending wealth as separate outcomes. Explain all probabilities and model assumptions.
- Cross-link to Categories 1–6 and 8 rather than duplicating accumulation, tax, employment, early-access, healthcare, guaranteed-income, or legacy calculations.
- Use the Priority 1/2/3 grouping above as the current implementation discussion baseline. The overall scope and simulation approach remain open product decisions.
- Reverify IRS distribution rules, tax-year data, research assumptions, and source links before implementation or user-facing calculations.
