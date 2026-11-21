# Retirement Planning App — Session 01 Handoff

**Session date:** November 14, 2026
**Status:** Phase 1 domain research underway; Categories 1 (Accumulation and savings optimization), 2 (Tax optimization), 3 (Retirement timing and transition), and 4 (Early retirement and bridge funding) have completed working passes; Categories 5–8 remain to be researched.
**Last updated:** November 14, 2026
**Scope assumption:** United States retirement and tax system unless the project owner changes this

## 1. Product brief

The product is a personal retirement-planning application for two overlapping audiences:

- People approximately 5–10 years from a conventional retirement date.
- People pursuing Financial Independence / Retire Early (FIRE), including users who may retire substantially before age 65.

The app has three foundational pillars:

1. **Visuals-first:** the default experience should communicate the user's position and choices visually.
2. **Approachable, but not shallow:** easy to use for someone who wants a clear answer, with the ability to inspect assumptions, calculations, and details for a more analytical user.
3. **A fast what-if loop:** users can introduce a scenario or change an assumption and see the effects in real time or near-real time.

Product goals:

- Surface strategies that may improve retirement readiness or extend the retirement runway, with eligibility and timing context (for example, age-, employment-, income-, or account-specific strategies).
- Explain retirement concepts in plain language and link to reputable primary or educational sources.
- Support flexible planning and experimentation rather than producing a single static retirement number.

Business model is undecided: open source/free versus monetized. A core constraint is to avoid turning the product into a regulated investment-advisory service, particularly one involving SEC registration. This requires legal review; product labels and disclaimers alone do not determine regulatory status.

### 1.1 P0 product experience — multi-timeline, branchable planning paths

**User-designated P0 requirement:** The core UX is a view containing multiple timelines (paths), with calendar years as the step values.

- The user starts with a **primary timeline**, seeded with starting parameters such as current age, desired retirement-start age, and other baseline assumptions.
- The user can apply a strategy at any point/year along a timeline.
- The app may suggest strategies that are available or potentially relevant in a given year, based on the user's age, circumstances, accounts, and applicable rules. Contextual strategy suggestions are a promising capability, but their exact behavior remains to be designed.
- The user can **fork a timeline into a scenario timeline** at any point, either manually or as the result of applying a scenario/strategy.
- A scenario timeline can itself be forked, repeatedly, creating a tree of related planning paths rather than a flat list of unrelated scenarios.
- The app projects outcomes for all timelines so the user can compare the consequences of different choices and assumptions.

This is more than a conventional single-plan calculator with a few side-by-side comparisons. The primary plan and its descendants form a navigable family of paths, each with a point of divergence and its own subsequent assumptions/strategy changes. Preserve this as a foundational P0 requirement for later UX, PRD, scenario-model, and architecture work. Do not attempt to settle implementation details during the current strategy-catalog research.

## 2. Agreed project sequence

### Phase 1 — Domain research

- Build a practical taxonomy of retirement and FIRE strategies.
- Explain when each strategy is relevant, its eligibility gates, potential benefits, trade-offs, and interactions with other strategies.
- Segment the target market into useful planning personas / user groups.
- Analyze direct and adjacent competitors, their features, positioning, UX patterns, and pricing.
- Identify gaps and product opportunities without assuming that every competitor weakness is a market opportunity.

### Phase 2 — App refinement and PRD

- Refine the product owner's existing product ideas.
- Define personas, user journeys, scope, features, and non-functional requirements.
- Decide web versus desktop (and whether mobile is a first-class experience).
- Decide what simulation techniques are needed, including whether Monte Carlo is necessary for the initial product.
- Establish the product's advice/education boundary and business-model constraints.
- Produce a PRD after the decisions are sufficiently resolved.

### Phase 3 — TAD/TDD

- Define technical architecture and detailed design once the PRD is stable.
- Address calculation engine, tax/rules data, scenario engine, persistence, visualization, data security, update cadence, testing, and deployment.

A Markdown handoff should be produced at the end of each working session and kept current with decisions, open questions, and source links.

## 3. Initial domain observations

### 3.1 A shared planning engine, with different strategy paths

The two audiences share many concepts, but their planning contexts differ:

- **Conventional pre-retirees (often 50–64):** catch-up contributions, retirement-date selection, pension elections, Social Security claiming, health coverage transition, Medicare enrollment, tax-bracket management, Roth conversions, and upcoming required minimum distributions.
- **FIRE / early-retirement users:** longer planning horizons, funding the bridge to Medicare, accessing retirement assets before age 59½, taxable-account bridge planning, ACA premium tax credits, Roth conversion ladders, and sequence-of-returns risk over potentially 40–60 years.

Working product hypothesis: use one underlying household/financial model, with context-sensitive strategy discovery and different onboarding or dashboard paths for these segments. Validate this with user research rather than hard-coding separate products prematurely.

### 3.2 Useful age- and condition-based examples

The app's strategy layer should distinguish the rule trigger from the user's age alone. Examples:

- **Age 50:** catch-up contributions may become available for eligible IRAs and employer plans that permit them.
- **Ages 60–63:** eligible participants in many 401(k)/403(b)/governmental 457(b) plans have a higher catch-up limit. It is $11,250 for 2026 and $11,750 for 2027; SIMPLE-plan limits differ, and plan provisions still matter.
- **Age 55:** the separation-from-service exception may permit penalty-free withdrawals from an eligible employer plan when separation occurs in or after the year the person turns 55. It generally is not an IRA exception, and details matter.
- **Age 59½:** the usual 10% additional tax on early distributions no longer applies to qualified retirement plans and IRAs, though income-tax treatment still matters.
- **Age 62:** earliest Social Security retirement claiming age for many people; claiming early permanently reduces the monthly benefit relative to full retirement age. Age 62 is not a universal "retirement eligibility" switch.
- **Age 65:** Medicare eligibility generally begins, but enrollment timing depends on current coverage and other factors. HSA contributions must stop once Medicare coverage applies; retroactive Part A coverage can create complications.
- **Age 70:** Social Security delayed retirement credits stop increasing the retirement benefit after this age.
- **Age 70½:** QCDs may be made from an eligible IRA directly to an eligible charity, subject to applicable rules.
- **Age 73:** current general RMD start age for many traditional retirement accounts; future birth cohorts can be subject to age 75 under SECURE 2.0. The app must calculate by birth year and applicable law, not simply hard-code age 73.

These are examples, not a complete eligibility specification. The app will need to account for birth date, tax year, filing status, plan rules, account type, employment/separation status, household income, state, and other facts.

In addition, the app should allow the user to introduce other scenarios, such as sequence of returns risk at specific age(s) for example.

### 3.3 Initial strategy taxonomy to research

The working catalog structure developed during the Category 1 discussion has eight top-level categories. Categories 1–4 have been worked through at a first-pass level; Categories 5–8 are the remaining research steps. Categories are navigation homes, not exclusive silos: strategies should be cross-tagged and linked where they affect multiple planning areas.

1. **Accumulation and savings optimization** — contributions, account selection, savings rate, and building assets.
2. **Tax optimization** — tax-aware contributions and conversions, tax-bracket management, and tax-efficient realization of income/gains.
3. **Retirement timing and transition** — retirement-date choices, phased retirement, pensions, and work-to-retirement transition.
4. **Early retirement and bridge funding** — accessing assets and funding the years before standard retirement-account or Medicare milestones.
5. **Healthcare planning** — employer coverage, ACA Marketplace, HSA/medical funding, and Medicare transition.
6. **Social Security and guaranteed income** — claiming choices, household/survivor benefits, pensions, and annuity decisions.
7. **Withdrawal and portfolio strategies** — withdrawal sequencing, portfolio-level retirement-income approaches, and sequence-risk responses.
8. **Risk, protection, and legacy** — longevity, long-term care, survivor, estate, and beneficiary planning.

This eight-category structure is a working taxonomy for the catalog, not a claim that every strategy belongs in only one category. For example, HSA accumulation has a primary home in Category 1 but a strong relationship to Category 5; taxable brokerage accumulation belongs in Category 1 but also supports Category 4 bridge funding.

**Accumulation and savings optimization**

- Employer match and contribution prioritization.
- Traditional versus Roth contribution decisions and tax diversification.
- Catch-up contributions, including the age 60–63 higher catch-up window.
- HSA use as a long-term health-care funding vehicle.
- Backdoor Roth and mega-backdoor Roth strategies, where plan and tax circumstances allow.
- Self-employed plans: Solo 401(k), SEP IRA, SIMPLE IRA, and defined-benefit/cash-balance plans.
- Taxable brokerage savings as a flexible bridge or supplement to tax-advantaged accounts.
- Savings-rate, spending, fee, asset-allocation, and rebalancing decisions.
- Tax-loss harvesting and tax-gain harvesting, where relevant.

**Retirement transition and bridge planning**

- Testing alternative retirement dates and phased retirement / part-time work.
- Rule of 55, 72(t)/substantially equal periodic payments, and Roth conversion ladder mechanics for eligible early retirees.
- Funding pre-Medicare health insurance and estimating ACA Marketplace premiums / premium tax credits.
- Social Security claiming age and household / survivor implications.
- Pension lump-sum versus annuity and survivor-benefit choices.
- Debt payoff, housing changes, and relocation scenarios.

**Tax and withdrawal planning**

- Roth conversions during lower-income windows.
- Managing tax brackets, capital gains, taxable Social Security, and Medicare IRMAA thresholds.
- Withdrawal sequencing across taxable, tax-deferred, and Roth accounts.
- Required minimum distributions and QCDs.
- Tax-aware income planning across the full household timeline.

**Retirement income and longevity-risk planning**

- 4% rule as a heuristic / benchmark, not a guarantee.
- Fixed real withdrawals versus percentage withdrawals and dynamic guardrails.
- Bucket strategies and cash reserves.
- Sequence-of-returns stress testing and asset-allocation glide paths / bond tents.
- Annuities and other guaranteed-income choices, with careful treatment of costs, inflation protection, liquidity, and insurer risk.
- Long-term care, longevity, survivor, estate, and beneficiary planning.

## 4. Initial market and persona observations

The personas below are hypotheses for research, not finalized segmentation:

1. **The 5–10-year pre-retiree:** wants to know whether retirement is feasible, when to claim Social Security, how to use the final high-earning years, and how taxes / health care change after work stops.
2. **The FIRE planner:** may be in their 30s–50s, often has a long horizon and cares about savings rate, early access to assets, health insurance before Medicare, and withdrawal resilience.
3. **The late starter / catch-up planner:** has a shorter runway and wants concrete levers (higher contributions, delayed retirement, lower spending, part-time work, debt/housing changes) without judgment.
4. **The self-employed / small-business owner:** has irregular income and more plan-design options, but more complicated eligibility and contribution calculations.
5. **The analytical DIY optimizer:** wants transparency, detailed annual cash flows, editable assumptions, scenario comparisons, and the ability to inspect calculation logic.
6. **The couple with different ages or work plans:** must coordinate two Social Security records, survivor benefits, staggered retirement, health coverage, account ownership, and household spending.

A 2026 Federal Reserve report on 2025 household finances found that 73% of adults aged 55–64 had tax-preferred retirement savings accounts, but only 35% of non-retirees overall said their retirement savings were on track. This suggests both significant existing account participation and substantial perceived planning gaps. It does not by itself prove demand for a new app.

## 5. Initial competitor landscape

| Competitor / category | Current visible strengths | Strategic read |
|---|---|---|
| **Boldin (formerly NewRetirement)** | Broad DIY financial planning; scenarios and side-by-side comparisons; tax projections; Roth conversion explorer; Monte Carlo; account aggregation; AI features. The current pricing page lists PlannerPlus at $168/year. | A broad, approachable retirement-planning benchmark. The product already covers much of the proposed what-if and educational territory. |
| **ProjectionLab** | Highly flexible modeling; free and paid tiers; Monte Carlo and historical backtesting; cash-flow projections, tax optimization, withdrawal strategies, ACA subsidies, Roth conversions, what-if scenarios, and compare mode. Premium listed at $129/year. | A strong benchmark for visual, flexible, scenario-centric planning; especially relevant to FIRE and power users. |
| **MaxiFi** | Lifetime financial planning, Social Security and Roth conversion optimizers, withdrawal optimizer, Monte Carlo, and multiple scenario comparisons. Unlocked listed at $149/year. | A benchmark for economic/lifetime optimization and decision support. |
| **Pralana** | Detailed income, expense, account, loan, tax, healthcare, ACA, HSA, Social Security, QCD, withdrawal, Monte Carlo, and year-by-year reporting. | A benchmark for depth and calculation transparency, particularly for analytical users. |
| **Empower Personal Dashboard / Retirement Planner** | Free toolset, account aggregation, net-worth and investment views, retirement projections and scenario testing; also connects users to financial professionals. | A major free/adjacent competitor and a distribution / advisor-funnel model. |
| **Fidelity and other provider calculators** | Free planning and education tools, retirement income calculators, scenario testing, contribution and health-insurance calculators, with access to the provider's financial professionals/products. | Adjacent ecosystem competitors; convenient, but often spread across separate calculators and provider journeys. |
| **FIRECalc and similar FIRE calculators** | Historical-return stress tests and withdrawal-survival analysis; generally narrower than full household financial planning. | A useful benchmark for explaining sequence risk and historical stress scenarios, not a complete competitor to a holistic planner. |

**Early differentiation hypothesis:** visuals and what-if modeling alone are not enough; several existing products offer both. A more distinctive angle may be a strategy-discovery layer that identifies potentially relevant strategies, explains *why* they may apply, shows eligibility gates and trade-offs, links to reputable sources, and lets the user apply the strategy as a reversible scenario. This is a hypothesis to test, not yet a validated market gap.

## 6. Regulatory product boundary — preliminary only

The SEC's investor guidance describes an investment adviser as a person or firm that, for compensation, is in the business of providing advice about securities or issuing analyses about securities as part of a regular business. The SEC also describes robo-advisers as investment advisers using algorithms to provide online advisory services. Registration allocation is generally state-level below $100 million in regulatory assets under management, subject to exceptions; being outside SEC registration does not necessarily mean being outside financial regulation.

Potentially lower-risk product direction for counsel to evaluate:

- General financial education with reputable source links.
- User-controlled calculators and scenario projections based on clearly disclosed assumptions.
- General explanations of tax and retirement rules.
- Contextual reminders about possible eligibility or planning topics, phrased as issues to investigate rather than personalized instructions.
- No portfolio management, trade execution, custody, or individualized security / fund / ETF buy-sell-hold recommendations.

Higher-risk features to avoid in an initial version until counsel has reviewed the model:

- Recommending specific securities, funds, ETFs, portfolios, or individualized asset allocations.
- Telling a user to buy, sell, or hold a security based on their personal facts.
- Managing or rebalancing an account or directing transactions.
- Monetization arrangements that create product-sales conflicts or compensated referrals without appropriate analysis and disclosures.

Important: a subscription fee, disclaimers, or describing output as "education" does not automatically settle the legal question. Personalization, the nature of the recommendation, compensation, marketing, and actual product behavior matter. State investment-adviser laws and other regimes can also matter. Before product launch, obtain advice from a lawyer experienced in investment-adviser / fintech regulation. This note is not a legal opinion.

## 7. Initial product implications / hypotheses

- Treat rules and thresholds as **versioned, effective-dated data**, not constants embedded in calculation code. 2026 and 2027 contribution limits already illustrate annual changes.
- Model each strategy as structured data: eligibility conditions, effective date / tax year, potential upside, risks and limitations, required inputs, dependencies, and source references.
- Use progressive disclosure: simple visual summary first, then assumptions, year-by-year cash flows, tax details, and calculation explanations.
- Keep planning scenarios separate from the base plan; make comparisons reversible and show deltas (retirement date, taxes, cash flow, balances, healthcare costs, failure / shortfall measures).
- Treat the user-designated P0 experience as a multi-timeline, branchable path model: a primary timeline plus recursively forked scenario timelines, with year-level steps and projected outcomes for each path. Strategy application can create or modify a branch; contextual suggestions by year are a candidate companion capability. Detailed UX and technical modeling are deferred to PRD/TAD/TDD work.
- Explain uncertainty and distinguish deterministic projections, historical backtests, and Monte Carlo simulations.
- Avoid presenting a single "success score" without explaining what success means, what assumptions were used, and what the model does not include.
- Design the product to support both conventional and early-retirement timelines without assuming everyone retires at 65 or starts withdrawals at 59½.

## 8. Open questions for subsequent research and product refinement

1. What is the smallest useful first-release scope that serves both pre-retirees and FIRE users without making the product unwieldy?
2. Which strategy categories should be calculated directly by the app versus explained and linked to an external source or professional?
3. How much tax modeling is essential at launch: federal only, federal plus state, or state-specific in a later release?
4. Should the model start with manual data entry and scenario inputs, or include account aggregation?
5. What is the intended stance on investment assumptions: user-entered return / allocation assumptions only, or generalized portfolio modeling?
6. The core UX direction is now P0: a year-stepped, multi-timeline view with recursively forkable scenario paths. How should the timeline view balance guided discovery, visual clarity, and deeper analytical inspection?
7. Which legal boundary can support the desired level of personalized strategy discovery without becoming an investment-advisory service?
8. Is the preferred business model free/open source, a direct subscription, freemium, or something else?
9. How should couple / household planning, survivor cases, and multiple retirement dates be represented?
10. What evidence should be gathered through interviews or usability tests before committing to the feature set?

## 9. Sources checked in this session

### Government / primary sources

- IRS, 401(k) and profit-sharing plan contribution limits: https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-401k-and-profit-sharing-plan-contribution-limits
- IRS, 2026 and 2027 cost-of-living adjustments: https://www.irs.gov/retirement-plans/cola-increases-for-dollar-limitations-on-benefits-and-contributions
- IRS, 2027 401(k) and IRA contribution limit announcement (published November 12, 2026): https://www.irs.gov/newsroom/401k-limit-increases-to-25500-for-2027-ira-limit-remains-7500
- IRS, Notice 2026-66 (2027 retirement-plan and IRA limits; includes age-60–63 catch-up and 2027 Roth catch-up wage-threshold adjustment): https://www.irs.gov/pub/irs-drop/n-26-66.pdf
- IRS, Notice 2025-67 (2026 retirement-plan and IRA limits; includes 2026 age-60–63 catch-up and Roth catch-up wage threshold): https://www.irs.gov/pub/irs-drop/n-25-67.pdf
- IRS, 2026 HSA limits, Revenue Procedure 2025-19: https://www.irs.gov/pub/irs-irbs/irb25-21.pdf
- IRS, 2027 HSA limits, Revenue Procedure 2026-24: https://www.irs.gov/irb/2026-25_irb
- IRS, Instructions for Form 8606 (nondeductible IRA contributions, IRA basis, conversions, and distributions): https://www.irs.gov/instructions/i8606
- IRS, Publication 560 (retirement plans for small business): https://www.irs.gov/publications/p560
- IRS, Publication 590-A, IRA contributions and Roth IRA eligibility: https://www.irs.gov/publications/p590a
- IRS, significant ages for retirement plan participants: https://www.irs.gov/retirement-plans/retirement-topics-significant-ages-for-retirement-plan-participants
- IRS, required minimum distribution FAQs: https://www.irs.gov/retirement-plans/retirement-plan-and-ira-required-minimum-distributions-faqs
- IRS, substantially equal periodic payments (72(t)): https://www.irs.gov/retirement-plans/substantially-equal-periodic-payments
- IRS, one-participant / Solo 401(k): https://www.irs.gov/retirement-plans/one-participant-401k-plans
- Social Security Administration, benefits before full retirement age: https://www.ssa.gov/benefits/retirement/planner/applying2.html
- Social Security Administration, delayed retirement credits: https://www.ssa.gov/benefits/retirement/planner/delayret.html
- Medicare.gov, enrollment timing: https://www.medicare.gov/basics/get-started-with-medicare/sign-up/when-can-i-sign-up-for-medicare
- HealthCare.gov, health coverage for retirees: https://www.healthcare.gov/retirees/
- Federal Reserve, Report on the Economic Well-Being of U.S. Households in 2025 (May 2026): https://www.federalreserve.gov/publications/2026-economic-well-being-of-us-households-in-2025-savings-investments.htm
- SEC / Investor.gov, definition and description of investment advisers: https://www.investor.gov/introduction-investing/getting-started/working-investment-professional/investment-advisers
- SEC, Robo-advisers guidance and investor bulletin announcement: https://www.sec.gov/news/press-release/2017-52
- SEC, registration overview / AUM thresholds: https://www.sec.gov/resources-small-businesses/glossary

### Competitor sources

- Boldin pricing and features: https://www.boldin.com/retirement/pricing/
- ProjectionLab pricing and feature set: https://projectionlab.com/pricing
- MaxiFi pricing and feature set: https://www.maxifi.com/pricing
- Pralana user manual / key features: https://pralana.online/static/prc_manual/topic_002_key-features.html
- Empower retirement planner: https://www.empower.com/tools/retirement-planner
- Fidelity retirement calculators and tools: https://www.fidelity.com/calculators-tools/retirement-calculator
- FIRECalc: https://firecalc.ai/

## 10. Category 1 — Accumulation and savings optimization (working pass complete)

**Objective:** Help users maximize the resources available to fund retirement through effective savings, contribution, and account-selection decisions during their working years.

**Audience fit:**
- **Conventional pre-retirees:** maximize contributions during the final high-earning years, use catch-up provisions, and improve tax efficiency.
- **FIRE planners:** maximize savings rates, use tax-advantaged accounts efficiently, and build enough accessible assets to support an earlier retirement.

### 10.1 Strategy inventory

Retain the following 12 strategies in the broad catalog. This is catalog coverage, not a commitment to implement full calculations for every strategy in the first release.

| # | Strategy | What it addresses | Primary audience / fit |
|---|---|---|---|
| 1 | Employer match maximization | Capturing the full employer match while accounting for match formulas, eligible compensation, vesting, and true-up provisions | Both; workplace-plan participants |
| 2 | Contribution-rate optimization | Setting and changing the savings rate, including annual increases and changes as income or work status changes | Both; especially useful for FIRE and shorter-runway planners |
| 3 | Traditional vs. Roth workplace contributions | Comparing tax deferral now with potentially tax-free qualified Roth distributions later | Both |
| 4 | Catch-up contributions | Using age-based additional contribution limits, including the higher age-60–63 window where available | Conventional pre-retirees; also older FIRE planners |
| 5 | IRA contribution optimization | Evaluating deductible Traditional IRA, nondeductible Traditional IRA, direct Roth IRA, and spousal IRA contribution routes | Both; subject to compensation, income, filing-status, and workplace-plan rules |
| 6 | Backdoor Roth IRA | Potential Roth contribution route for people over the direct Roth income limit, with attention to existing pre-tax IRA balances and pro-rata taxation | Higher-income users; advanced |
| 7 | Mega backdoor Roth | Using after-tax contributions to a qualifying employer plan and eligible in-plan Roth conversion or in-service rollover features | Higher earners with suitable plan provisions; advanced |
| 8 | HSA as a long-term savings vehicle | Accumulating and potentially investing HSA funds for qualified future healthcare expenses | Both; requires HSA eligibility |
| 9 | Self-employed retirement plans | Comparing Solo 401(k), SEP IRA, and SIMPLE IRA arrangements and their contribution/administrative characteristics | Self-employed and small-business owners |
| 10 | Defined benefit / cash balance plans | Evaluating potentially substantial tax-advantaged contributions through an actuarially designed plan | High-income self-employed people and business owners; advanced |
| 11 | Taxable brokerage accumulation | Building flexible assets outside retirement accounts, including assets that may help bridge early retirement | Both; especially FIRE planners |
| 12 | Investment and plan fee optimization | Understanding the long-term effect of plan administration fees, advisory fees, and investment expenses | Both |

### 10.2 Strategy notes and modeling implications

1. **Employer match maximization:** Model the employer's matching formula, compensation definition, contribution timing, vesting, and true-up rules. Show the potential value of capturing the match and the potential cost of leaving match dollars unclaimed. A headline match percentage alone is insufficient to determine the value to a specific user.

2. **Contribution-rate optimization:** Support current savings rate, target savings rate, annual contribution increases, income-linked increases, and contribution changes as retirement approaches or work becomes part-time. A useful output is the effect on projected balances, cash flow, and potential retirement timing.

3. **Traditional vs. Roth workplace contributions:** Compare current-year tax effects with modeled future after-tax outcomes. Inputs may include household income, filing status, current tax situation, state, expected retirement income, account balances, and time horizon. Avoid treating current versus future marginal tax rates as known facts; they are assumptions to expose and test. Cross-link to Category 2 (Tax optimization) and later Roth conversion planning.

4. **Catch-up contributions:** Evaluate age, tax year, plan type, plan participation, and employer-plan provisions. The higher age-60–63 catch-up is not a universal limit across every plan type. The SECURE 2.0 Roth catch-up requirement for certain higher-wage participants also needs effective-dated logic and careful treatment of the applicable prior-year FICA-wage threshold.

5. **IRA contribution optimization:** Distinguish contribution eligibility from deductibility. Evaluate compensation, filing status, household income, workplace-plan coverage, and the rules for spousal contributions. Direct Roth IRA contribution eligibility and Traditional IRA deductibility are separate determinations.

6. **Backdoor Roth IRA:** Model the nondeductible contribution and conversion path, but explicitly capture existing Traditional, SEP, and SIMPLE IRA balances and after-tax basis. The pro-rata calculation and Form 8606 reporting are central; this is not simply a generic “contribute then convert” workflow.

7. **Mega backdoor Roth:** Treat this as plan-feature-dependent. Required plan questions include whether after-tax employee contributions are permitted and whether in-plan Roth conversions or in-service distributions are allowed. Respect annual additions limits and potential taxation of earnings before conversion.

8. **HSA accumulation:** Check HSA-qualified coverage and eligibility by month, coverage tier, employer contributions, age-based catch-up eligibility, and Medicare enrollment. Cross-link to Category 5 (Healthcare planning), especially for future medical spending and the Medicare transition.

9. **Self-employed plans:** Compare Solo 401(k), SEP IRA, and SIMPLE IRA options, while accounting for business structure, net self-employment earnings/compensation, employees, plan eligibility, contribution calculations, deadlines, and administrative requirements. Contribution calculations should not be reduced to a simplistic percentage of gross business revenue.

10. **Defined benefit / cash balance plans:** Include broad educational coverage and perhaps a preliminary suitability screen. Defer full actuarial calculations and plan-design modeling unless there is a compelling product case and appropriate specialist support.

11. **Taxable brokerage accumulation:** Capture contributions, balances, cost basis, dividends/distributions, gains, and planned withdrawals where supported. This is especially important for FIRE users who need liquidity before some retirement-account access rules apply. Cross-link to Category 4 (Early retirement and bridge funding) and Category 2 (Tax optimization).

12. **Fee optimization:** Let users model expense assumptions and their cumulative effects. Keep this user-controlled and educational; do not turn it into security- or fund-specific buy/sell recommendations. It may also cross-link to Category 7 (Withdrawal and portfolio strategies).

### 10.3 Proposed first-release prioritization

The discussion produced the following working priorities:

**Priority 1 — core accumulation strategies with meaningful initial calculation/simulation support**
- Employer match maximization.
- Contribution-rate optimization.
- Traditional vs. Roth workplace contributions.
- Catch-up contributions.
- IRA contribution optimization.
- HSA accumulation.
- Taxable brokerage accumulation.

**Priority 2 — advanced or plan-specific strategies; include in the catalog, but allow deeper calculation support to follow**
- Backdoor Roth IRA.
- Mega backdoor Roth.
- Self-employed retirement plans.
- Defined benefit / cash balance plans.

**Priority 3 — accumulation efficiency**
- Investment and plan fee optimization.

These are proposed product priorities for discussion, not finalized engineering estimates or immutable release commitments.

### 10.4 Trigger and timing classification

Use more than age-only triggers when surfacing strategies. A useful cross-catalog classification is:

- **Continuous:** can be adjusted or evaluated across many years (e.g., contribution rate, taxable savings, fees).
- **Age-triggered:** becomes available or changes at a relevant age (e.g., catch-up contributions).
- **Condition-triggered:** depends on income, filing status, account type, health-plan coverage, employer plan provisions, or employment status.
- **Event-triggered:** becomes relevant after a life or work event (e.g., changing employers, leaving employment, becoming self-employed, or enrolling in a qualifying health plan).

A strategy may have multiple trigger types. These classifications support future strategy discovery along the user's year-stepped planning paths; they do not prescribe the detailed timeline UI or implementation.

### 10.5 Category boundaries and cross-links

- **Roth conversions** belong primarily in Category 2 (Tax optimization), not here. Traditional-versus-Roth contribution decisions remain in Category 1 because they concern the initial contribution choice.
- **Tax-loss harvesting and tax-gain harvesting** belong primarily in Category 2.
- **Asset allocation and rebalancing** belong primarily in Category 7, although fee effects may be cross-linked to this category.
- **Rule of 55, 72(t), and Roth conversion ladders** belong primarily in Category 4 (Early retirement and bridge funding), with relevant tax cross-links.
- **ACA coverage and Medicare planning** belong primarily in Category 5; HSA accumulation is listed here because it is an accumulation/account strategy.
- **Taxable brokerage accumulation** belongs here, with a strong Category 4 bridge-funding relationship.
- **Spending reduction** is better treated as a cross-cutting planning lever than as an account-specific accumulation strategy.

### 10.6 Category 1 conclusions

- Keep all 12 strategies in the broad catalog.
- Do not equate catalog breadth with first-release calculation depth. The catalog can explain a strategy even when the app initially supports only a basic estimate or an external professional referral.
- Use the Priority 1/2/3 grouping above as the current working implementation sequence.
- Treat strategy entries as structured, versioned records with eligibility conditions, tax-year/effective-date validity, required inputs, potential effects, trade-offs, dependencies, calculation capability, and primary references.
- Use tags and cross-links so users can discover a strategy from multiple objectives or life stages without creating duplicate records.

**Tax-year examples verified for this handoff (United States):**

| Limit / threshold | 2026 | 2027 |
|---|---:|---:|
| 401(k)/403(b)/governmental 457(b)/TSP employee elective deferral limit | $24,500 | $25,500 |
| General age-50+ catch-up for most such plans | $8,000 | $8,500 |
| Higher catch-up for eligible participants attaining age 60–63 | $11,250 | $11,750 |
| IRA annual contribution limit | $7,500 | $7,500 |
| HSA contribution limit — self-only coverage | $4,400 | $4,500 |
| HSA contribution limit — family coverage | $8,750 | $9,000 |

The 2027 age-50+ IRA catch-up limit is $1,100. Certain SIMPLE plan limits and catch-up amounts differ from the general 401(k)/403(b)/governmental 457(b) figures. The Roth catch-up wage threshold for 2026 is based on 2025 FICA wages and is $150,000; the threshold used for 2027 is based on 2026 FICA wages and is $155,000. These are examples, not a complete limits table. All statutory limits, income thresholds, plan rules, and effective dates must be maintained as tax-year-specific source data and reverified before use.

**Sources consulted for these examples and rules:** IRS 2027 retirement-plan announcement (November 12, 2026); IRS Notice 2026-66; IRS Notice 2025-67; IRS Revenue Procedure 2025-19 (2026 HSA limits); IRS Revenue Procedure 2026-24 (2027 HSA limits); IRS Instructions for Form 8606; IRS Publications 590-A and 560. Direct URLs are listed in Section 9.

---

## 11. Category 2 — Tax optimization (working pass complete)

**Objective:** Help users understand and model the tax consequences of retirement-related income, conversions, investment gains and losses, charitable distributions, and major financial events across multiple tax years. The objective is not simply to minimize the current year's tax bill; it is to compare the after-tax consequences of choices over the user's planning horizon.

**Audience fit:**
- **Conventional pre-retirees:** manage the final high-income years, the transition from wages to retirement income, lower-income years before RMDs, and the interaction among pensions, Social Security, investment income, and Medicare premiums.
- **FIRE planners:** use lower-income years after leaving work but before Social Security and RMDs to evaluate Roth conversions and capital-gain realization, while accounting for ACA premium tax credits.
- **Late starters / catch-up planners:** understand whether accelerating taxable income now may reduce later tax concentration from large tax-deferred balances.
- **Self-employed / small-business owners:** model irregular income and, where relevant, the tax consequences of a business sale or other liquidity event.
- **Analytical DIY users:** compare marginal tax effects, effective rates, income thresholds, and cumulative after-tax outcomes across multiple years.

### 11.1 Category boundary — what belongs here and what does not

Category 2 should own the **tax treatment and timing of income and assets already accumulated**. It should not duplicate Category 1's contribution-route inventory.

- **Traditional vs. Roth workplace contributions** remain in Category 1 because they concern the initial contribution choice. Category 2 models later conversions of existing pre-tax assets and the tax effects of those conversions.
- **Backdoor Roth IRA and mega backdoor Roth** remain in Category 1 as contribution routes. The conversion step intrinsic to those workflows should not be entered again as a separate Category 2 strategy. Category 2 covers conversions of other existing pre-tax balances and broader conversion scheduling.
- **Taxable brokerage contributions and accumulation** remain in Category 1. Category 2 covers the tax consequences of realizing gains/losses and locating user-defined assets across taxable, tax-deferred, and Roth account types.
- **Basic RMD rules and withdrawal sequencing** belong primarily in Category 7 (Withdrawal and portfolio strategies), with retirement-income cross-links as appropriate. Category 2 covers the tax implications of future RMD exposure, pre-RMD conversions, and QCD treatment.
- **Asset allocation and rebalancing** belong primarily in Category 7. Category 2 may model the tax effects of a user-supplied allocation or account placement, but should not prescribe securities or portfolio allocations.
- **ACA coverage and Medicare planning** belong primarily in Category 5 (Healthcare planning). Category 2 should expose the tax/MAGI inputs and estimate tax-side effects; healthcare-premium and subsidy calculations should be owned and maintained by Category 5.
- **Social Security claiming** belongs in Category 6. Category 2 should consume the selected benefit amount and estimate the taxable portion of benefits and interactions with other income.
- **State relocation and housing decisions** belong primarily in Category 3 (Retirement timing and transition), but state tax consequences are a Category 2 cross-link.

### 11.2 Strategy inventory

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

### 11.3 Strategy notes and modeling implications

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

### 11.4 Proposed first-release prioritization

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

### 11.5 Trigger and timing classification

- **Continuous / annual:** bracket management, tax-efficient asset location, harvesting review, deduction planning, and tax-payment estimates.
- **Low-income-window / event-triggered:** Roth conversions and planned gain realization after work stops, during phased retirement, or after a major income reduction.
- **Age-triggered:** senior deduction eligibility at age 65; QCD eligibility at age 70½; RMD-related planning at the applicable RMD age.
- **Threshold-triggered:** NIIT, capital-gain rate bands, taxable Social Security, senior-deduction phaseout, IRMAA, and ACA subsidy effects.
- **Life-event / transaction-triggered:** business sale, inheritance, relocation, spouse death, sale of highly appreciated property, job loss, or pension commencement.

The same action may be continuous and threshold-triggered. For example, a Roth conversion is available in multiple years, but its preferred size can change sharply when the user's income, filing status, healthcare coverage, or age changes.

### 11.6 Key inputs and app calculation boundaries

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

### 11.7 Tax-year examples verified for this handoff (United States)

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

### 11.8 Category 2 conclusions

- Keep 10 strategies in the broad Category 2 catalog, with a supporting tax-payment capability outside the core strategy count.
- Build the tax engine around multi-year household cash flows and effective-dated rules rather than one-year tax estimates or fixed constants.
- Treat Roth conversions, gain realization, and tax-loss harvesting as reversible planning scenarios; compare the current-year cost with cumulative after-tax effects on each timeline.
- Maintain separate measures for AGI, taxable income, and program-specific MAGI. This is essential because federal tax brackets, capital-gain bands, NIIT, the senior deduction, IRMAA, and ACA subsidies do not all use the same income measure.
- Cross-link to Categories 1, 3, 4, 5, 6, 7, and 8 rather than duplicating contribution, health-care, Social Security, withdrawal, or legacy strategies.
- Use Priority 1/2/3 above as the current implementation discussion baseline. Full state taxation and business-sale calculations should not be assumed in the first release.
- Each strategy record should contain effective tax year, eligibility rules, inputs, tax calculation capability, thresholds, trade-offs, interactions, primary sources, and last-verified date.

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

---

## 12. Category 3 — Retirement timing and transition (working pass complete)

**Objective:** Help users determine when and how to transition from employment into retirement, including whether to stop working entirely, reduce hours, accept an early-retirement offer, change work arrangements, or make a major household / housing transition. The category should compare different work-exit paths and their effects on income, benefits, savings, spending, and retirement readiness. It should not assume that stopping full-time work, claiming Social Security, starting a pension, and beginning portfolio withdrawals happen on the same date.

**Audience fit:**
- **Conventional pre-retirees:** compare working one or more additional years with retiring now; coordinate service milestones, vesting, pension eligibility, employer benefits, Social Security, and Medicare timing.
- **FIRE planners:** evaluate a hard stop, semi-retirement, consulting, seasonal work, or a temporary return to work; understand the income and benefit bridge before Social Security and Medicare.
- **Late starters / catch-up planners:** model whether a later retirement date, reduced hours, or a different work arrangement meaningfully improves the plan.
- **Couples with different ages or preferences:** coordinate one partner's exit with the other's continued earnings and employer coverage, and model distinct retirement dates.
- **Self-employed / small-business owners:** model a gradual wind-down, sale, succession, consulting transition, or cessation of business income; tax treatment of a sale remains a Category 2 cross-link.
- **Analytical DIY users:** compare exact dates, year-by-year cash flows, employment milestones, and the resulting changes in the household plan.

### 12.1 Category boundary — what belongs here and what does not

Category 3 owns the **decision and sequencing of the work-to-retirement transition**. It combines inputs and results from other categories but should not duplicate their specialist calculations.

- **Tax consequences of the transition** (final wages, severance, deferred compensation, Roth conversions, capital gains, business-sale proceeds, tax-year timing, and state residency) belong primarily in Category 2. Category 3 supplies the expected work-exit date and income events.
- **Early access to retirement money and funding the pre-59½ / pre-60 / pre-65 bridge** belong primarily in Category 4. Category 3 can identify the length and size of the bridge but should not duplicate Rule of 55, 72(t), Roth conversion ladder, or other early-access workflows.
- **Employer health coverage ending, COBRA, ACA coverage, Medicare enrollment, and HSA/medical spending** belong primarily in Category 5. Category 3 supplies the proposed work-exit dates, household coverage status, and ages to that category.
- **Social Security claiming, pension commencement, survivor options, and annuity elections** belong primarily in Category 6. Category 3 should allow separate stop-work and benefit-start dates and consume benefit estimates from Category 6; it should not duplicate claiming optimizers or pension payout comparisons.
- **Withdrawal sequencing, portfolio-income methods, and investment allocation** belong primarily in Category 7. Category 3 may show the household's transition cash-flow gap and the amount that must be funded, but Category 7 owns the strategy for sourcing ongoing withdrawals.
- **Survivor and estate consequences** belong primarily in Category 8, with household transition dates and beneficiary information passed across.
- **Contribution strategy and employer match optimization** belong primarily in Category 1. Category 3 should model the loss or continuation of future contributions / match after employment changes, without creating a second contribution optimizer.

A foundational modeling distinction is that **the age or date work stops is not the same as the age or date retirement benefits begin**. SSA says a retirement benefit is based on the highest 35 years of earnings and the age benefits begin. Stopping before 35 years of covered earnings can leave zero years in the computation; stopping after 35 years can still matter when additional earnings replace lower-earning years. The work timeline should therefore feed Category 6 rather than assume the Social Security estimate is fixed once the user selects a claiming age. Source: SSA, *Your Retirement Age and When You Stop Working*.

### 12.2 Strategy inventory

Retain the following 7 strategies in the broad catalog. This is catalog coverage, not a commitment to implement all related calculations in the first release.

| # | Strategy | What it addresses | Primary audience / fit |
|---|---|---|---|
| 1 | Retirement-date and work-exit optimization | Comparing alternative full-retirement dates and the financial / benefit consequences of working longer or stopping earlier | Both; especially 5–10-year pre-retirees and FIRE planners |
| 2 | Phased retirement, part-time work, and encore employment | Replacing an abrupt full-time-to-zero-income transition with reduced hours, consulting, seasonal work, or post-retirement employment | Both; especially FIRE, semi-retirement, and users who want flexibility |
| 3 | Household sequencing and staggered retirement | Coordinating different retirement dates for spouses / partners and the effect of one partner continuing to earn income | Couples; especially different-age households or households with employer coverage tied to one worker |
| 4 | Retirement transition-year cash flow and spending reset | Modeling the final employment year, one-time payments, initial retirement expenses, and the change from accumulation to retirement cash flow | Both; especially households close to leaving work |
| 5 | Employer exit benefits, vesting, and compensation timing | Identifying dates and plan-specific provisions affecting vesting, bonuses, equity awards, deferred compensation, leave payouts, and employer benefits | Workplace-plan participants; especially senior employees and employees with complex compensation |
| 6 | Early-retirement offers, severance, and voluntary separation incentives | Comparing a buyout / severance package with continued employment and alternative retirement dates | Conventional pre-retirees offered an incentive; event-triggered |
| 7 | Housing, debt, and location changes at retirement | Comparing staying, downsizing, renting, relocating, or changing debt obligations as part of the transition | Both; especially households whose housing cost or location is a major retirement lever |

### 12.3 Strategy notes and modeling implications

1. **Retirement-date and work-exit optimization:** Compare at least several candidate work-exit years (and, where plan rules matter, selected months / exact dates). For each path, model earned income, savings contributions, employer match, vesting, pension-service accrual where applicable, benefit-start assumptions supplied by Category 6, healthcare transition assumptions from Category 5, taxes from Category 2, and the years / amount of portfolio funding required. An additional year of work can improve the plan through salary, savings, employer benefits, and a shorter retirement horizon; it can also delay time away from work and may not be desirable for health, caregiving, or personal reasons. Show marginal effects of each additional year rather than labeling one date universally optimal. The user should be able to compare a preferred date with a financially stronger date and see the trade-off. 

   SSA-specific interaction: stopping work may change the worker's 35-year earnings record even when Social Security claiming is deferred. The model should pass revised earnings history / future earnings assumptions to Category 6, which owns the primary-benefit calculation. Do not use a simplistic assumption that each extra work year necessarily increases Social Security; it matters whether the additional year replaces a lower year in the applicable record.

2. **Phased retirement, part-time work, and encore employment:** Support scenarios such as 100% employment to 0%, 100% to 80% to 50% to 0%, a fixed part-time schedule, consulting / self-employment, seasonal work, or a return to work after a full stop. Include gross and net earned income, schedule, duration, benefit eligibility / accrual changes, employer contribution changes, and expenses associated with working. Check whether the employer offers a formal phased-retirement program; do not assume the employee has a right to reduce hours while retaining benefits. DOL describes phased-retirement options as plan-dependent. The federal OPM phased-retirement program is a specific example, not a general private-sector rule: participation is voluntary, requires agency agreement, and has federal service / eligibility conditions. 

   Interactions: continuing work may allow additional savings and may replace low Social Security earnings years. If Social Security is already being received before full retirement age, the SSA retirement earnings test can reduce current payments above the annual wage / net-self-employment earnings limit; the limits and recalculation rules are owned by Category 6 and must be tax-year effective-dated. Some defined-benefit plans can suspend payments under plan rules when a retiree continues working beyond normal retirement age. The user should be prompted to ask the plan administrator for a written determination before assuming that reemployment and a pension can coexist without a payment interruption. 

3. **Household sequencing and staggered retirement:** Allow each adult in a household to have an independent work-exit date, part-time-work schedule, benefit-start dates, and health-coverage role. Compare both partners stopping work together against one partner continuing for one or more years. Model the effect on earned income, savings, employer contributions, healthcare coverage / dependent eligibility (Category 5), tax filing and household income (Category 2), and each person's Social Security / pension assumptions (Category 6). This can reduce the size or duration of the household's income gap, but the result depends on the working partner's compensation, plan rules, health coverage, and preferences. Do not assume that the working partner's employer coverage automatically covers the other adult or that continued employment is always financially preferable. Survivor-income implications belong in Category 8.

4. **Retirement transition-year cash flow and spending reset:** Produce a monthly or quarterly view around the work-exit date when useful, then reconcile it to annual projections. Include final wages, bonus / commission timing, severance, paid-leave payout if applicable, deferred-compensation payments, business income wind-down, pension or Social Security start dates supplied by Category 6, employer contribution cutoff, insurance premium changes from Category 5, tax payments from Category 2, one-time move / setup costs, and recurring spending after retirement. Separate one-time transition costs from ongoing retirement spending. Spending should be editable by category; the app should not assume that retirees automatically spend less. This strategy is a transition cash-flow view, not a duplicate of Category 7's long-term withdrawal-sequencing engine. It should show the gap that other strategies must fund and the effect of changing the date or work schedule.

5. **Employer exit benefits, vesting, and compensation timing:** Provide a structured checklist that asks users to review their current Summary Plan Description (SPD), plan documents, benefit statements, employment agreement, award agreements, and HR exit materials. Important items may include the vesting date for employer contributions and pension service credit; unvested employer match / profit sharing; bonus and commission eligibility; equity awards and post-termination exercise windows; nonqualified deferred compensation; accrued leave / PTO treatment; retiree life-insurance or disability coverage; employee stock purchase plans; HSA / FSA rules; and deadlines to elect, transfer, or claim benefits. These terms vary by employer, plan, state, and contract, so the product should not infer entitlements from job title or years of service. IRS guidance states that an employee's own plan contributions are always 100% vested, while employer contributions can be subject to a vesting schedule; the user's plan documents govern the actual schedule. 

   Include a date comparison that lets a user test the difference between leaving just before versus just after a vesting milestone, service anniversary, bonus date, equity vest, plan-year end, or pension accrual milestone. This is a high-value checklist / alert capability, but the user must verify the plan-specific facts. Rollover, distribution, and account-consolidation choices are not modeled here: the checklist can surface the decision and send the user to Category 4 for early-access consequences and Category 7 for withdrawal / account-location strategy. 

6. **Early-retirement offers, severance, and voluntary separation incentives:** Compare the offered package with the counterfactual of continuing employment or leaving on a different date. Inputs may include lump-sum severance, salary continuation, bonus treatment, benefits subsidy / bridge (if offered), outplacement support, non-compete / release terms, forfeited compensation, equity vesting treatment, pension service credit, and any required decision deadline. Compare after-tax cash flows through Category 2 and health-coverage costs through Category 5. An offer can shorten the retirement runway if the household already has adequate resources, but can be harmful if the package is smaller than lost salary / benefits or if the work-exit date triggers benefit losses. 

   Severance is not generally required by the federal Fair Labor Standards Act; the Department of Labor describes it as a matter of agreement between employer and employee (or representative). Therefore, the app must model the written offer rather than assume any standard severance formula. Reviewing a release, age-discrimination waiver, non-compete, deferred compensation, or other contract term requires an employment attorney; a simple calculator cannot establish legal rights or whether an offer is fair.

7. **Housing, debt, and location changes at retirement:** Compare staying in the current home, downsizing, selling and renting, relocating, paying off or retaining a mortgage, or making other material housing changes. Capture estimated transaction / moving costs, sale price and mortgage payoff, replacement housing cost, property tax, insurance, HOA / maintenance, utilities, debt payment and interest, rent inflation, and any one-time renovations. Separate liquid proceeds from ongoing expense changes. A mortgage payoff can lower cash outflow but also consume assets that could remain liquid or invested; the app should compare user-supplied alternatives rather than recommend paying off all debt. A relocation scenario can affect state income taxes (Category 2), healthcare access / insurance costs (Category 5), and family / legacy considerations (Category 8). Residency and state tax conclusions require jurisdiction-specific rules and professional advice where facts are disputed.

### 12.4 Proposed first-release prioritization

**Priority 1 — foundational transition scenarios to support the core retirement planner**
- Compare candidate retirement / work-exit years and show year-by-year changes in earned income, savings, employer contributions, benefits inputs, cash-flow gaps, and projected retirement readiness.
- Model reduced-hours / part-time work and a simple continuing-work or consulting income stream, including duration and a return-to-work scenario.
- Support different work-exit dates for two adults in a household.
- Show a transition-year cash-flow view with one-time versus recurring income / expense items.

**Priority 2 — useful decision support with employer-specific or specialized inputs**
- Employer exit checklist for vesting, plan documents, compensation awards, service milestones, and benefit election deadlines.
- Severance / voluntary-retirement-offer comparison using user-entered offer terms.
- Housing, debt-payoff, downsizing, and relocation scenarios using user-entered values.

**Priority 3 — advanced or plan / jurisdiction-specific calculations**
- Automated interpretation of employer plan documents, stock-award agreements, or nonqualified deferred-compensation terms.
- Detailed employment-contract or severance legal review.
- Full state-specific residency and property transaction tax analysis.
- Detailed public-sector or union-specific pension / phased-retirement program rules beyond user-supplied estimates or links to official administrators.

These are proposed product priorities, not engineering estimates. Category 3 can deliver substantial value by coordinating assumptions and exposing date-sensitive choices even when a given pension, tax, or health-care calculation remains owned by another category.

### 12.5 Trigger and timing classification

- **Continuous / scenario-driven:** retirement-date selection, part-time work, consulting income, spending changes, housing costs, debt, and household work sequencing.
- **Age-triggered:** age-related retirement-plan or public-benefit milestones; detailed rules belong to Categories 4, 5, and 6.
- **Service-triggered:** vesting cliffs, service anniversaries, pension service-credit milestones, benefit eligibility, and employer award schedules.
- **Calendar / plan-year-triggered:** annual bonus dates, equity vesting dates, plan-year contribution / true-up provisions, vacation accrual or payout dates, and benefit election windows.
- **Event-triggered:** layoff, voluntary buyout, business sale / closure, caregiving change, disability, spouse retirement, relocation, or return to employment.
- **Household-triggered:** one spouse's retirement or job change changes the other's income, insurance options, tax picture, or timing choices.

A strategy may have several trigger types. For example, a retirement date can be continuous as a scenario input but also constrained by a pension service milestone or an employer's annual equity vesting date.

### 12.6 Key inputs and app calculation boundaries

**Core person / household inputs:**
- Date of birth, household composition, filing status, current age, desired retirement date / age, and separate work-exit and benefit-start dates for each adult.
- Current employment status, salary / hourly pay, bonus / commission, self-employment income, expected raises, part-time / consulting income, and expected end dates.
- Work schedule / hours, whether benefits continue at reduced hours, and employer plan eligibility rules supplied by the user.
- Current savings / account balances, annual contributions, employer match / profit-sharing assumptions, and future saving rate (Category 1 owns contribution calculations).
- Current and expected recurring spending, one-time transition costs, debt and housing payments, and proposed retirement housing / location changes.

**Employment and plan-specific inputs:**
- Employer name and plan types (as labels only), dates of hire / service, vesting schedules, pension benefit estimates, normal / early retirement milestones, plan year, bonus dates, equity award vesting / exercise dates, deferred-compensation schedules, severance terms, accrued leave, and benefit termination / election dates.
- Copies or user-entered summaries of the SPD, plan notices, pension estimates, award agreements, and offer letters; user confirmation required before the app treats their content as authoritative.
- Employer health coverage end date and dependent-coverage details for Category 5; expected pension / Social Security start dates and estimates for Category 6; intended account disposition for Categories 4 and 7.

**Reasonable app calculation / explanation scope:**
- Compare user-selected retirement dates, work schedules, earned-income profiles, savings assumptions, and household timing scenarios.
- Combine data supplied by the other category engines into a household cash-flow / retirement-readiness comparison.
- Calculate simple transition-year income and expense totals, including explicit one-time events and recurring expense changes.
- Run employer-specific date checks from facts entered by the user (e.g., vesting on a specified date, bonus paid only to employees active on a given date); display the source and confidence / verification status.
- Provide plain-language checklists for employer documents, offer terms, decision deadlines, and questions to ask HR / plan administrators.
- Show Social Security earnings-test and benefit-record effects only through Category 6's current rule set; show taxes through Category 2; healthcare premiums / coverage through Category 5.

**Defer or refer:**
- Legal interpretation of employment contracts, severance releases, non-competes, age-discrimination waivers, or ERISA plan disputes.
- Independent calculation of defined-benefit pension amounts or interpretation of complex pension elections (Category 6 / plan administrator / actuary).
- State-specific residency determinations and specialized property-tax / real-estate legal issues.
- Detailed stock-option, restricted-stock, or nonqualified deferred-compensation tax modeling without expert-reviewed rules; Category 2 owns tax treatment.
- Automatic ingestion or legal interpretation of employer documents unless the product later adds a reliable document workflow and user-verification controls.
- Portfolio trade, allocation, or withdrawal recommendations; Category 7 owns retirement-income and withdrawal approaches.

The strategy engine should distinguish **user-entered assumptions**, **employer-confirmed facts**, **government rule data**, and **app estimates**. A plan rule entered by the user should not be presented as a universal rule or as verified merely because a date was typed into the app.

### 12.7 Rule and source examples verified for this handoff (United States)

| Topic | Verified planning implication | Category ownership |
|---|---|---|
| Stop-work date and Social Security record | The SSA retirement benefit is based on the highest 35 years of earnings and the age benefits begin; stopping work before 35 covered years can leave zero years in the calculation, while later earnings can replace lower years | Category 6 calculates benefits; Category 3 supplies work / earnings timeline |
| Work while receiving Social Security | In 2026, the annual earnings-test limit is $24,480 for someone under FRA all year; in the year FRA is reached, the limit is $65,160 for earnings before the FRA month. The test applies to wages and net self-employment earnings; the rules change at FRA | Category 6 |
| Vesting when leaving work | Employee contributions to an employer retirement plan are immediately 100% vested; employer contributions can have plan-specific vesting schedules, within applicable legal limits | Category 1 models contributions; Category 3 flags work-exit dates and plan milestones |
| Employer-plan options after separation | IRS identifies leaving money in the plan, rolling to a new employer plan, taking a distribution, or rolling to an IRA as common options for a defined-contribution plan. Each has tax, access, fee, investment, and plan-rule consequences | Category 7 / Category 4; Category 3 flags the transition decision |
| Phased retirement | DOL notes that some plans may offer a phased-retirement option. OPM's federal program is voluntary, requires agency agreement, and has specific eligibility / service rules; it must not be generalized to all employers | Category 3, with employer / agency-specific eligibility |
| Pension payments after returning to work | Under some circumstances a defined-benefit plan may suspend payments when a retiree works beyond normal retirement age; the plan's SPD should explain rules and the retiree can request an advance determination | Category 6 calculates pension; Category 3 flags reemployment |
| Severance | Federal FLSA does not generally require severance pay; it is a matter of agreement between the employer and employee / representative | Category 3 models the written package; legal interpretation is external |

The 2026 Social Security earnings-test amounts above are examples only. All Social Security earnings-test limits and plan / employment rules must be maintained as effective-dated data. The figures are not a retirement-age threshold and should not be generalized to people already at or beyond FRA. The annual earnings test is separate from the income-tax treatment of benefits (Category 2).

### 12.8 Category 3 conclusions

- Keep 7 strategies in the broad Category 3 catalog. Category 3 is the transition orchestrator, not the owner of every pension, tax, health-insurance, Social Security, or withdrawal calculation triggered by leaving work.
- Treat work cessation, Social Security claiming, pension commencement, Medicare / healthcare transition, and portfolio withdrawals as distinct dates and decisions. Users should be able to set them independently for each adult.
- Make retirement-date comparison a core capability: show the incremental effect of another year of work, not just an age-based retirement target.
- Include phased / part-time work and staggered couple retirement among the foundational scenarios; they are not edge cases for a product serving both conventional pre-retirees and FIRE users.
- Build an employer exit checklist around vesting, plan documents, compensation events, and deadlines. Keep employer plan terms explicitly user-entered or verified; don't assume universal benefits or severance formulas.
- Treat housing, debt, and relocation as optional scenario levers with clear one-time and recurring cash-flow effects; state tax and healthcare impacts cross-link to Categories 2 and 5.
- Use Priority 1/2/3 as the working product sequence. Keep detailed plan interpretation, employment-law advice, pension actuarial work, and full state-specific calculations outside the initial calculation scope.
- Store every date-sensitive rule with source, effective date, jurisdiction, applicable plan / employment type, and last-verified date. Preserve the source's uncertainty and plan-specific qualifications in user-facing explanations.

**Sources consulted for Category 3 (checked November 14, 2026):**

- Social Security Administration, *Your Retirement Age and When You Stop Working*: https://www.ssa.gov/benefits/retirement/planner/stopwork.html
- Social Security Administration, *Receiving Benefits While Working* (2026 retirement earnings test limits): https://www.ssa.gov/benefits/retirement/planner/whileworking.html
- Social Security Administration, *You Can Receive Benefits Before Your Full Retirement Age*: https://www.ssa.gov/benefits/retirement/planner/applying2.html
- IRS, *Retirement Topics — Termination of Employment*: https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-termination-of-employment
- IRS, *Plan Disclosure Documents — Understanding Your Employer's Retirement Plan* (including vesting and in-service distribution terms): https://www.irs.gov/retirement-plans/plan-disclosure-documents-understanding-your-employers-retirement-plan
- IRS, *Rollovers of Retirement Plan and IRA Distributions*: https://www.irs.gov/retirement-plans/plan-participant-employee/rollovers-of-retirement-plan-and-ira-distributions
- IRS, *Significant Ages for Retirement Plan Participants*: https://www.irs.gov/retirement-plans/retirement-topics-significant-ages-for-retirement-plan-participants
- U.S. Department of Labor, Employee Benefits Security Administration, *FAQs about Retirement Plans and ERISA* (vesting, when benefits begin, reemployment / suspension, phased retirement): https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/faqs/retirement-plans-and-erisa
- U.S. Department of Labor, *Severance Pay*: https://www.dol.gov/general/topic/benefits-other/severancepay
- U.S. Office of Personnel Management, *Learn More About Phased Retirement Benefits* (federal employees only): https://www.opm.gov/support/retirement/faq/phased-retirement/

---

## 13. Category 4 — Early retirement and bridge funding (working pass complete)

**Objective:** Help users determine how to fund the period between leaving work and the arrival of other income or account-access milestones. The category focuses on liquidity, early access to retirement assets, and the eligibility / timing rules that affect whether a particular account can support spending before age 59½ or other milestones. It should quantify the bridge gap and explain viable access routes without duplicating tax optimization, healthcare planning, Social Security / pension decisions, or portfolio withdrawal strategy.

**Audience fit:**
- **FIRE planners:** especially people leaving full-time work years or decades before age 59½, Social Security, or Medicare; often need a deliberate taxable-asset / Roth / employer-plan access plan.
- **Conventional pre-retirees:** people retiring in their 50s or early 60s who need to bridge to age 59½, Medicare, pension commencement, Social Security, or another income source.
- **Public-sector employees:** people with governmental 457(b) plans, whose access and early-distribution-tax treatment differs from 401(k)/403(b) accounts.
- **Workplace-plan participants separating near age 55:** users who may qualify for the separation-from-service exception and need to avoid accidentally giving up access through an unsuitable rollover.
- **Couples / households:** where different work-exit dates, ages, account ownership, and income start dates create multiple overlapping bridge periods.
- **Analytical DIY users:** users who want to model each account's availability, distribution tax treatment, and the consequences of alternative access paths.

### 13.1 Category boundary — what belongs here and what does not

Category 4 owns **early access to assets and bridge sufficiency**. It determines which resources may be available in a given year, under what account / age / separation conditions, and whether those resources can fund the gap. It does not own every calculation affected by a withdrawal.

- **Work-exit timing, phased work, severance, and the decision to retire** belong in Category 3. Category 3 supplies the work-exit date, earned income, and any part-time / consulting income.
- **Ordinary income tax, Roth conversion tax sizing, capital gains, MAGI, withholding, and state tax** belong in Category 2. Category 4 supplies the proposed distribution / conversion amounts and dates, and consumes the tax results.
- **Employer coverage, COBRA, ACA premiums / premium tax credits, HSA use, and Medicare timing** belong in Category 5. Category 4 includes the required healthcare cash need in bridge spending but does not calculate coverage or subsidies.
- **Social Security and pension start dates / amounts** belong in Category 6. Those benefits reduce the bridge gap once they begin; Category 4 does not optimize their claiming or election.
- **Withdrawal sequencing across taxable, tax-deferred, Roth, and other portfolio accounts; asset allocation; cash buckets; and sustainable retirement-income methods** belong in Category 7. Category 4 identifies which accounts are accessible and the size / duration of the funding gap, then passes that information to Category 7.
- **Taxable-account accumulation** belongs in Category 1. Category 4 uses the resulting balance, cost basis, and liquidity as a potential bridge resource.
- **Survivor / estate consequences** belong in Category 8, though account ownership and beneficiary status may affect which resources are available to a surviving spouse or beneficiary.

A crucial distinction for the entire category: **avoiding the 10% additional tax on an early distribution does not necessarily make the distribution income-tax-free.** A traditional 401(k), 403(b), traditional IRA, or governmental 457(b) distribution may still be included in ordinary income even when a penalty exception applies. Roth IRA contribution basis has different treatment. The app must show income tax and additional-tax treatment as separate results. IRS Publication 575 and the IRS early-distribution guidance distinguish the additional tax from the taxable portion of a distribution. Sources: https://www.irs.gov/publications/p575 and https://www.irs.gov/taxtopics/tc558.

### 13.2 Strategy inventory

Retain the following 8 strategies in the broad catalog. This is catalog coverage, not a commitment to implement every calculation in the first release.

| # | Strategy | What it addresses | Primary audience / fit |
|---|---|---|---|
| 1 | Taxable-asset and cash bridge funding | Using cash and taxable investment assets to fund spending before other accounts / benefits become available, while tracking basis and liquidity | Both; especially FIRE and pre-59½ retirees |
| 2 | Rule of 55 and qualifying separation-from-service access | Accessing an eligible employer retirement plan after a qualifying separation in or after the year the participant reaches age 55; certain public-safety / firefighter rules use an earlier threshold | Workplace-plan participants separating near age 55; some public-safety employees |
| 3 | Governmental 457(b) early-access planning | Using eligible governmental deferred-compensation plan assets after a distributable event, generally without the 10% early-distribution additional tax | State / local government employees with governmental 457(b) balances |
| 4 | Substantially equal periodic payments (72(t) / SEPP) | Structuring a qualifying series of distributions from an IRA or, after separation, an eligible employer plan to avoid the 10% additional tax before age 59½ | Early retirees with substantial tax-deferred assets and insufficient accessible bridge assets; advanced |
| 5 | Roth IRA regular-contribution basis access | Understanding the Roth IRA ordering rules that generally treat regular contribution basis as distributed before conversion amounts and earnings | FIRE users with established Roth IRA contribution history; both audiences |
| 6 | Roth conversion ladder for early access | Converting tax-deferred assets to Roth over multiple years and accessing each taxable conversion amount after its separate five-tax-year early-distribution period | FIRE users with long horizons and enough assets to fund the initial waiting period; advanced |
| 7 | Plan-retention, rollover, and consolidation decisions that preserve access | Comparing whether to leave assets in an employer plan, roll to another plan, or roll to an IRA when those moves could change access exceptions or distribution flexibility | Anyone separating from employment before age 59½; especially Rule-of-55 and governmental 457(b) users |
| 8 | Event-based early-distribution exception screening | Identifying whether a specific life event or expense may qualify for an account-specific exception to the 10% additional tax | Users facing a qualifying medical, unemployment, disability, family, disaster, or other event; not a standard FIRE funding method |

### 13.3 Strategy notes and modeling implications

1. **Taxable-asset and cash bridge funding**

   **What it is / best fit:** A household uses cash, cash equivalents, and taxable brokerage assets to pay expenses after work stops and before it can or chooses to draw from retirement accounts or begin other income. This is a central FIRE planning path and can also be useful for someone retiring in their 50s.

   **Eligibility / inputs:** There is no retirement-account age gate. Capture the proposed bridge start and end dates; cash and taxable-account balances; cost basis by holding / tax lot where available; expected dividends, interest, and other taxable income; planned spending; other earned income; and dates / amounts of pension or Social Security income supplied by Category 6. Healthcare costs and coverage assumptions come from Category 5.

   **Potential benefit:** A sufficiently funded taxable bridge can provide flexible access without the 10% early-distribution additional tax and can give Roth conversions time to season through their five-year periods. It can also reduce the need to use a restrictive 72(t) schedule.

   **Trade-offs / interactions:** Selling appreciated assets can create capital gains; the amount realized is not automatically all taxable because basis matters. Interest, dividends, and realized gains can increase income / MAGI and may affect ACA premium tax credits. Market declines early in retirement can reduce the bridge's useful life. Category 2 owns gain and income-tax estimates; Category 5 owns ACA / healthcare calculations; Category 7 owns the ongoing portfolio withdrawal and investment approach. The app should not prescribe specific investments or asset allocations.

   **App scope:** A bridge-sufficiency calculation is a strong initial capability: show annual required cash, other income, accessible asset balances, estimated tax handoffs, and the first year a funding shortfall appears. Allow users to change assumptions and compare the result on separate timeline branches. For taxable sales, support user-entered basis / lot data and pass realized-gain assumptions to Category 2. IRS Publication 550 explains adjusted basis and the importance of identifying the shares sold: https://www.irs.gov/publications/p550.

2. **Rule of 55 and qualifying separation-from-service access**

   **What it is / best fit:** A 10% additional-tax exception may apply to distributions from a qualified employer retirement plan after separation from service when the separation occurs in or after the calendar year the employee reaches age 55. Certain qualified public-safety employees and private-sector firefighters may qualify under an earlier threshold: the year they reach age 50 or complete 25 years of service under the plan, whichever is earlier. This can be useful for a person retiring from an employer in their mid-50s.

   **Eligibility gates:** The account must be an eligible employer plan, such as a qualifying 401(k) or 403(b); an IRA is not eligible for the age-55 separation exception. The separation date must meet the relevant calendar-year test. The distribution must be from the relevant employer plan, and the plan's own terms must permit the requested distribution. The app must not assume that every plan allows immediate lump-sum or flexible installment access.

   **Potential benefit:** It can make a portion of employer-plan assets available before age 59½ without the 10% additional tax, reducing the taxable-account bridge requirement.

   **Trade-offs / common mistakes:** The distribution may still be taxable as ordinary income. The exception does not generally apply to an IRA. Rolling the relevant plan balance into an IRA before accessing it can therefore remove this route. A plan's distribution options, fees, investment menu, and other terms still matter. Do not assume that the age-55 rule applies to every former-employer plan or to every account in the household. IRS sources explicitly distinguish qualified-plan distributions from IRA distributions and require separation in or after the applicable age year. Sources: https://www.irs.gov/taxtopics/tc558 and https://www.irs.gov/instructions/i5329.

   **App scope:** Build an eligibility screen using date of birth, year of separation, exact separation date, plan sponsor / plan type, account ownership, public-safety / firefighter status and service years where relevant, and the plan's distribution terms. Present a “potentially eligible — confirm with plan administrator” result, not a blanket approval. Let the user model the effect of leaving the balance in the plan versus rolling it elsewhere.

3. **Governmental 457(b) early-access planning**

   **What it is / best fit:** An eligible state or local governmental 457(b) plan is a distinct bridge resource. Distributions from an eligible governmental 457(b) plan generally are not subject to the 10% additional tax on early distributions, even before age 59½. The important exception is the portion attributable to amounts transferred or rolled into the 457 plan from a qualified retirement plan; that portion can retain the 10% additional-tax exposure.

   **Eligibility gates:** Confirm that the account is a governmental 457(b), not a tax-exempt employer's non-governmental 457(b). Confirm that a distributable event has occurred and that the plan permits the proposed payout timing / form. Governmental 457(b) plans generally permit distribution after severance from employment; their plan document controls available elections. Track the source of each balance, including amounts rolled in from a 401(k), 403(b), or other qualified plan.

   **Potential benefit:** For eligible assets, this can be one of the most direct ways to bridge the period before age 59½ without the additional 10% tax or a five-year Roth-conversion wait.

   **Trade-offs / common mistakes:** Ordinary income tax may still apply. A participant should not assume that all 457(b) plans are the same. Non-governmental tax-exempt 457(b) plans have different eligibility, distribution, taxation, rollover, and funding characteristics; their assets are not equivalent to governmental 457(b) trust assets. Rolling governmental 457(b) money into an IRA or another plan can also change the early-access treatment. The app needs to distinguish governmental and tax-exempt plans and preserve rollover-source tracing. IRS Topic 558 states the governmental-plan early-distribution-tax rule and its rollover-origin exception; the IRS comparison page documents the important differences between governmental and tax-exempt 457(b) arrangements. Sources: https://www.irs.gov/taxtopics/tc558 and https://www.irs.gov/retirement-plans/comparison-of-tax-exempt-457b-plans-and-governmental-457b-plans.

   **App scope:** A relatively strong initial feature: ask plan type, employer type, separation date, balance, rollover-origin amount, and distribution election terms; then report the amount that may be available and whether the additional tax may apply. Avoid assuming a plan's payout election or distribution schedule without user-entered / plan-confirmed information.

4. **Substantially equal periodic payments (72(t) / SEPP)**

   **What it is / best fit:** Section 72(t) provides an exception to the 10% additional tax for a properly structured series of substantially equal periodic payments based on the individual's life expectancy or joint life expectancy. It may allow an early retiree to draw from an IRA before age 59½. If payments come from an employer plan, the participant generally must separate from service before payments begin.

   **Eligibility gates / methods:** Use the applicable rules for the start date and account type. IRS Notice 2022-6 describes three accepted calculation methods: required minimum distribution (RMD), fixed amortization, and fixed annuitization. The inputs include the account balance and valuation date, age / life-expectancy table, designated beneficiary where relevant, interest rate where applicable, selected method, first payment date, and plan / custodian distribution mechanics. Separate SEPPs must be maintained as separate arrangements for their respective accounts.

   **Potential benefit:** SEPP can unlock tax-deferred assets for a person who is too young for the age-55 exception and lacks enough taxable or Roth basis assets to cover the entire bridge.

   **Trade-offs / common mistakes:** It is a high-consequence commitment, not an ordinary flexible withdrawal plan. Once established, the account generally cannot receive additions or distributions outside the SEPP. Payments must continue without a disqualifying modification until the later of five years after the first payment or the date the taxpayer reaches age 59½. An impermissible modification can trigger the 10% additional tax that would have applied to prior distributions plus interest. The annual amount may be poorly matched to changing spending needs, and the account can be depleted earlier than desired. Distributions generally remain taxable income. IRS guidance describes the three methods and the later-of-five-years-or-age-59½ rule. Sources: https://www.irs.gov/retirement-plans/substantially-equal-periodic-payments and https://www.irs.gov/publications/p575.

   **App scope:** Include in the broad catalog and consider a guided estimator in a later release. The app must label the result as an estimate, expose the selected method and assumptions, and provide a prominent checklist for tax-professional / plan-administrator review before execution. Do not let a user casually change the annual amount or add other withdrawals to the same SEPP account in a scenario without showing that the modeled change may invalidate the exception. A complete tax opinion or execution workflow is out of scope.

5. **Roth IRA regular-contribution basis access**

   **What it is / best fit:** Roth IRA distributions follow ordering rules. Regular Roth IRA contributions are treated as distributed first; conversion / rollover contributions are next (generally first-in, first-out, with taxable portions before nontaxable portions); investment earnings are last. A return of regular contribution basis is not included in gross income. This can be a source of flexibility for FIRE users who have accumulated meaningful Roth IRA contribution history.

   **Eligibility gates / inputs:** This is a Roth IRA rule, not a generic rule for a designated Roth account inside a 401(k) or 403(b). The app needs the user's regular contribution history, prior distributions, conversion / rollover history, taxable and nontaxable conversion portions, and all Roth IRA balances / distributions needed to apply the aggregation and ordering rules.

   **Potential benefit:** Regular contribution basis can generally be accessed before age 59½ without the 10% additional tax, which can provide a limited bridge resource.

   **Trade-offs / common mistakes:** Withdrawing contribution basis permanently removes assets that otherwise could remain invested for tax-advantaged growth. Users often confuse regular contributions with conversions or earnings. A Roth IRA's separate qualified-distribution five-year test and the conversion-specific five-year early-distribution periods must not be collapsed into one clock. IRS Publication 590-B sets out both the qualified-distribution requirements and ordering rules. Source: https://www.irs.gov/publications/p590b.

   **App scope:** A basis ledger / estimator is reasonable if users can enter historical contributions and distributions. Clearly label the result as user-data dependent, require records where possible, and avoid inferring contribution basis from the account's current balance.

6. **Roth conversion ladder for early access**

   **What it is / best fit:** A user converts selected amounts from pre-tax retirement accounts to a Roth IRA over successive years. Each conversion has a separate five-tax-year period relevant to the 10% additional tax on a later distribution of the taxable portion. The period begins on the first day of the tax year in which that conversion occurs. After the applicable five-year period has run, the amount attributable to that taxable conversion can generally be withdrawn without the 10% additional tax even if the person is still under age 59½, assuming no other disqualifying facts.

   **Eligibility gates / inputs:** Track each conversion separately: tax year, gross amount, taxable / nontaxable portion, destination Roth IRA, and associated distribution history. Also track ordinary Roth IRA ordering rules and the separate five-year period used to determine whether a Roth distribution is a qualified distribution. A conversion ladder generally requires an initial funding source for the first five years, such as taxable assets, regular Roth contribution basis, eligible governmental 457(b) assets, or another applicable access route.

   **Potential benefit:** It can provide a predictable, staged route to access tax-deferred assets in a long early-retirement horizon without locking one account into a SEPP schedule.

   **Trade-offs / common mistakes:** Conversions generally create ordinary taxable income in the conversion year; Category 2 must size and model that tax. The five-year conversion period is separate for each conversion and is not the same as the Roth IRA five-year qualified-distribution period. A conversion can raise AGI / MAGI and affect ACA premium tax credits; Category 5 owns the healthcare estimate. A ladder is therefore not an immediate-access solution and should not be presented without the five-year funding bridge. IRS Publication 590-B explains the separate five-year conversion clocks and Roth IRA ordering rules; HealthCare.gov explains that Marketplace savings use household MAGI. Sources: https://www.irs.gov/publications/p590b and https://www.healthcare.gov/glossary/modified-adjusted-gross-income-magi/.

   **App scope:** A year-by-year conversion / availability schedule is appropriate for a strategy-discovery product. Category 4 should calculate the timing and potential availability of each ladder tranche; Category 2 owns tax sizing and future tax projections; Category 5 estimates Marketplace effects. Do not describe every Roth IRA distribution as tax-free merely because a conversion is more than five years old.

7. **Plan-retention, rollover, and consolidation decisions that preserve access**

   **What it is / best fit:** Before moving retirement-plan assets after leaving work, compare the access consequences of leaving assets in the current employer plan, rolling them to a new employer plan, or rolling them to an IRA. The objective is to avoid losing a useful exception or distribution option solely for administrative convenience.

   **Eligibility gates / inputs:** Capture plan type, employer, separation date, participant age in the separation year, plan distribution rules, whether the plan accepts roll-ins, fee / service information where the user supplies it, and the source of rollover amounts. For a Rule-of-55 path, the user may need to preserve the relevant balance in the plan associated with the qualifying separation. For a governmental 457(b), the app should flag that moving assets can change the 10% additional-tax treatment and that rollover-origin amounts need tracing.

   **Potential benefit:** A pre-rollover comparison can preserve access to assets that could otherwise become subject to a less favorable early-distribution rule, and can avoid irreversible decisions before a bridge plan has been tested.

   **Trade-offs / common mistakes:** Leaving money in a plan may involve limited distribution options, plan fees, investment choices, or administrative constraints; rolling to an IRA may provide other flexibility but can remove the Rule-of-55 exception. The app should not imply that one choice is universally best. Use the plan's summary plan description and written plan-administrator confirmation.

   **App scope:** A decision checklist and “access impact” comparison should be in the initial product. It can explain the federal access-rule implications but should not issue a buy / sell / rollover recommendation about securities, interpret complex plan documents as legal advice, or evaluate every fee / creditor / ERISA consequence. The IRS 401(k) distribution guide outlines common options and the tax / distribution context: https://www.irs.gov/retirement-plans/plan-participant-employee/401k-resource-guide-plan-participants-general-distribution-rules.

8. **Event-based early-distribution exception screening**

   **What it is / best fit:** Some specific events or expenses can create exceptions to the 10% additional tax. Examples across the rules include qualifying disability or terminal illness, eligible medical expenses, certain unemployment-related health-insurance premiums from an IRA, higher-education expenses and first-time-homebuyer distributions from an IRA, qualified birth / adoption distributions, qualified disasters, domestic-abuse victim distributions, and certain emergency personal expense distributions. The list and conditions differ between IRAs and employer plans.

   **Eligibility gates / inputs:** The user must select the account type first. Other inputs may include age, date of the distribution, unemployment benefits / duration, medical costs and AGI, education expense type, homebuyer history, date and nature of a qualifying event, plan type, and any required certification or documentation. The app must store the tax year because exception provisions and reporting rules can change.

   **Potential benefit:** A context-aware screen can surface an exception that the user may not know to investigate, especially after a life event. It may reduce an unnecessary 10% additional tax where a statutory exception actually applies.

   **Trade-offs / common mistakes:** These are generally event- or expense-specific exceptions, not a dependable long-term FIRE funding strategy. An exception to the additional tax does not necessarily eliminate ordinary income tax. Some exceptions apply only to IRAs; others apply only to employer plans. Repayment rights, distribution caps, timing windows, and documentation rules may apply. The IRS Topic 558 and Topic 557 materials distinguish plan and IRA exceptions; the IRS Form 5329 instructions provide the exception list and reporting codes. Sources: https://www.irs.gov/taxtopics/tc558, https://www.irs.gov/taxtopics/tc557, and https://www.irs.gov/instructions/i5329.

   **App scope:** Support an educational eligibility checklist and source links. Do not automatically mark an exception as legally satisfied based only on a user's high-level description, and do not replace a tax professional's review of unusual or high-value distributions.

### 13.4 Trigger and timing classification

- **Age-triggered:** age 55 in the applicable separation year for the general Rule-of-55 exception; earlier age / service combinations for certain public-safety employees and private-sector firefighters; age 59½ for the ordinary end of the 10% additional-tax period on most qualified-plan / IRA distributions.
- **Employment-event-triggered:** separation from service, severance, retirement, or another plan-defined distributable event for Rule of 55, governmental 457(b), and employer-plan SEPP access.
- **Conversion-date-triggered:** each Roth conversion starts its own five-tax-year early-distribution period on January 1 of the conversion tax year; the separate qualified-distribution five-year clock begins with the first tax year for which a contribution was made to a Roth IRA for the owner.
- **Account / plan-triggered:** governmental versus tax-exempt 457(b), IRA versus employer plan, rollover-origin amounts, plan distribution terms, and account source history.
- **Expense / life-event-triggered:** qualifying medical expenses, unemployment-related IRA health-insurance premiums, disability, terminal illness, higher education, first home, birth / adoption, domestic abuse, disaster, and emergency expenses.
- **Continuous / annual:** bridge sufficiency, available taxable assets, spending needs, realized gains, and the amount of accessible assets remaining before the next milestone.

A given user may have several access routes at once. The strategy engine should show which account / tranche is available, the reason, the earliest date, the tax treatment, and the conditions that could invalidate the result. Do not treat age 59½ as the only relevant access milestone.

### 13.5 Key inputs and cross-category data

**Core household / bridge inputs:**
- Date of birth for each adult; filing status; household composition; state; planned work-exit date; desired early-retirement start date; spending level and one-time costs by year.
- Earned income, consulting / part-time work, severance, and other cash flows supplied by Category 3.
- Social Security and pension start dates / estimates supplied by Category 6.
- Healthcare coverage, premiums, and expected out-of-pocket costs supplied by Category 5.
- Cash, taxable-account, traditional IRA, Roth IRA, employer-plan, governmental / non-governmental 457(b), and other retirement-account balances.
- Taxable account basis / tax lots and unrealized gains; Roth regular contribution basis; Roth conversion and rollover history by year and taxable / nontaxable portion; designated Roth plan account data kept distinct from Roth IRA records.
- Employer / plan identity, plan type, separation date, plan distribution options, rollover acceptance, and any plan-confirmed terms.
- Governmental 457(b) source-of-funds history, including amounts rolled in from qualified plans.
- For SEPP: account balance valuation date, age / life expectancy, beneficiary where relevant, chosen method, interest rate where applicable, payment date / frequency, and distribution history.
- For exception screening: the event-specific facts and supporting records required by the applicable rule.

**Cross-category values consumed or passed:**
- Category 1 supplies accumulation history and taxable / retirement-account balances.
- Category 2 calculates ordinary income tax, capital-gain tax, taxable conversion income, AGI / MAGI, withholding, and state tax effects.
- Category 3 supplies work-exit dates, continuing earned income, and transition cash flows.
- Category 5 supplies healthcare costs, ACA coverage assumptions, Marketplace premium-tax-credit estimates, and Medicare transition dates.
- Category 6 supplies pension / Social Security benefit start dates and amounts.
- Category 7 receives account-availability dates, bridge-gap estimates, and balances to determine ongoing portfolio withdrawal sequencing.
- Category 8 receives account-owner / beneficiary and survivor information where relevant.

### 13.6 Proposed first-release prioritization

**Priority 1 — essential bridge and access-rule awareness**
- Year-by-year bridge sufficiency model using cash and taxable assets, with explicit handoffs for taxable gains and healthcare / benefit cash flows.
- Rule-of-55 eligibility screen with exact separation-year logic and a warning that the exception does not apply to IRAs; capture plan-specific distribution terms.
- Governmental versus tax-exempt 457(b) classification, with rollover-origin amounts separately identified.
- Roth IRA contribution-basis and ordering-rule tracker, clearly separated from designated Roth plan accounts.
- Rollover / consolidation checklist that flags potential loss or alteration of early-access options before the user models a transfer.

**Priority 2 — advanced early-access workflows**
- Roth conversion ladder calendar showing separate five-year clocks and availability dates; Category 2 supplies conversion tax sizing and Category 5 supplies ACA impacts.
- SEPP / 72(t) educational calculator using the applicable IRS methods, with strict warnings about account restrictions, duration, and recapture.
- Basic event-based exception screening for common IRA and employer-plan cases.

**Priority 3 — specialized rules and professional-led situations**
- Full exception-by-exception eligibility and repayment logic, including less common SECURE 2.0 distribution provisions and disaster-specific rules.
- Complex governmental / non-governmental 457(b) arrangements, unusual rollover histories, multiple plan sources, and complicated employer-plan restrictions.
- Detailed state-specific tax treatment and individualized legal / tax opinions.

These are proposed product priorities, not final engineering estimates. Category 4 should explain and flag access routes even when it does not calculate every specialized tax result.

### 13.7 Modeling boundaries and safety controls

**Reasonable app calculation / explanation scope:**
- Identify the earliest potentially eligible distribution date from user-entered age, separation, account, and plan facts.
- Distinguish taxable income from the 10% additional-tax result; never show “penalty-free” as synonymous with “tax-free.”
- Trace retirement assets by account type and source, including rollover-origin dollars in governmental 457(b) and taxable / nontaxable Roth conversion portions.
- Calculate a bridge funding gap by year and show accessible balances / shortfall dates across user-created timelines.
- Track each Roth conversion's five-year period separately from the qualified-distribution clock.
- Provide SEPP method estimates with explicit assumptions and a compliance warning; do not represent the calculation as tax or legal advice.
- Maintain event-driven exception prompts with links to the applicable IRS rule and form.

**Defer or refer:**
- Legal interpretation of plan documents, ERISA rights, governmental / non-governmental 457(b) contracts, distribution elections, or contested eligibility.
- Tax-return preparation, individualized tax advice, complex Roth basis reconstruction, unusual employer-plan / IRA rollovers, and multi-account SEPP implementation.
- Any guaranteed retirement-income claim, individualized security selection, investment allocation, or portfolio withdrawal instruction; Category 7 owns those decisions.
- Automatic determination that a user qualifies for an exception without the required plan terms, dates, account details, and supporting documentation.

The app should label facts by provenance: user-entered, employer / plan-confirmed, government-rule data, or app estimate. A “potentially eligible” result is not the same as a confirmed plan distribution right or a tax professional's determination.

### 13.8 Rule and source examples verified for this handoff (United States)

| Topic | Verified planning implication | Category ownership |
|---|---|---|
| General early-distribution tax | The 10% additional tax generally applies to the taxable portion of many qualified-plan / IRA distributions before age 59½, unless an exception applies; regular income tax may still apply | Category 4 identifies access / penalty treatment; Category 2 estimates income tax |
| Rule of 55 | A qualified-plan distribution after separation may qualify when separation occurs in or after the year the participant reaches age 55; the exception does not apply to IRAs | Category 4 |
| Public-safety / firefighter separation rules | Certain qualified public-safety employees and private-sector firefighters can use an earlier age-50 or 25-years-of-service threshold, whichever is earlier, subject to statutory definitions and separation timing | Category 4 |
| Governmental 457(b) | Distributions from an eligible state / local governmental 457 plan generally are not subject to the 10% additional tax; amounts attributable to transfers / rollovers from qualified plans are treated differently | Category 4 |
| Non-governmental 457(b) | Tax-exempt employer 457(b) plans differ materially from governmental plans in eligibility, taxation, rollover options, and plan funding; do not apply governmental-plan access assumptions to them | Category 4 |
| SEPP / 72(t) | IRS guidance recognizes RMD, fixed-amortization, and fixed-annuitization methods; the required series generally cannot be modified before the later of five years or age 59½ without potential recapture | Category 4 |
| Roth IRA ordering | Regular contributions come out first, then conversion / rollover contributions (taxable portion first, first-in first-out), then earnings; each conversion has its own five-year early-distribution period | Category 4 tracks access; Category 2 models conversion tax |
| ACA premium tax credits | Marketplace savings use household MAGI, so taxable distributions and Roth conversions can affect coverage economics; Category 5 owns the subsidy calculation | Category 5 calculates; Category 2 supplies MAGI; Category 4 supplies modeled distribution / conversion events |
| Taxable-account bridge | Sale proceeds require adjusted-basis and holding-period information to estimate taxable gain; gross proceeds should not be treated as fully taxable income | Category 2 calculates; Category 4 uses the net bridge resource |

Sources establish these as federal planning rules; plan-specific provisions, detailed statutory definitions, tax-year amendments, and state taxation still require verification before product output. The IRS currently published sources used here include 2025 editions of Publications 575, 590-B, and 550 and the 2025 Instructions for Form 5329; verify the applicable edition and current law again before launch and for each tax year.

### 13.9 Category 4 conclusions

- Keep 8 strategies in the broad Category 4 catalog, but distinguish the core bridge plan from specialized account-access mechanisms and one-time exception screening.
- Treat account access as a structured, date-sensitive rule set, not a single “retirement account available at age X” property. Eligibility depends on account type, plan sponsor, date of separation, rollover source, conversion year, and plan terms.
- Show **income-tax treatment** and **early-distribution additional-tax treatment** separately in every estimate.
- Make taxable-asset bridge sufficiency, Rule-of-55 awareness, governmental 457(b) classification, Roth IRA basis tracking, and rollover-impact warnings the strongest first-release candidates.
- Treat 72(t) as an advanced, high-consequence strategy with a strict commitment and recapture model; do not make it a casual one-click optimization.
- Treat Roth conversion ladder planning as a coordinated Category 2 / 4 / 5 workflow: Category 4 tracks access clocks and the initial bridge, Category 2 estimates taxes, and Category 5 estimates healthcare / ACA effects.
- Do not consolidate governmental and non-governmental 457(b) accounts, Roth IRAs and designated Roth plan accounts, or regular Roth contributions and taxable conversions into one generic account type.
- Preserve the P0 multi-timeline requirement: each branch should be able to test different retirement years, plan-retention / rollover decisions, funding sources, conversion schedules, and access strategies, then compare yearly bridge gaps and balances.
- Store rule version, effective tax year, jurisdiction, account / plan type, employer / separation conditions, source of funds, required evidence, primary source, and last-verified date with each strategy rule.

**Sources consulted for Category 4 (checked November 14, 2026):**

- IRS, Topic No. 558, Additional Tax on Early Distributions from Retirement Plans Other Than IRAs: https://www.irs.gov/taxtopics/tc558
- IRS, Topic No. 557, Additional Tax on Early Distributions from Traditional and Roth IRAs: https://www.irs.gov/taxtopics/tc557
- IRS, Publication 575 (2025), Pension and Annuity Income: https://www.irs.gov/publications/p575
- IRS, Instructions for Form 5329 (2025): https://www.irs.gov/instructions/i5329
- IRS, Substantially Equal Periodic Payments (72(t) / SEPP) FAQs: https://www.irs.gov/retirement-plans/substantially-equal-periodic-payments
- IRS, Publication 590-B (2025), Distributions from Individual Retirement Arrangements (IRAs): https://www.irs.gov/publications/p590b
- IRS, Comparison of Tax-Exempt 457(b) Plans and Governmental 457(b) Plans: https://www.irs.gov/retirement-plans/comparison-of-tax-exempt-457b-plans-and-governmental-457b-plans
- IRS, 401(k) Resource Guide — Plan Participants — General Distribution Rules: https://www.irs.gov/retirement-plans/plan-participant-employee/401k-resource-guide-plan-participants-general-distribution-rules
- IRS, Publication 550 (2025), Investment Income and Expenses: https://www.irs.gov/publications/p550
- HealthCare.gov, Modified Adjusted Gross Income (MAGI): https://www.healthcare.gov/glossary/modified-adjusted-gross-income-magi/

---

## 14. Next-session starting point

Continue Phase 1 with **Category 5 — Healthcare planning**. Focus on employer coverage after leaving work, COBRA, ACA Marketplace coverage and premium tax credits, HSA / medical spending, and the transition to Medicare. Preserve the boundaries:
- Category 3 owns the work-exit date and employment transition.
- Category 4 owns the early-access rules and bridge-funding sufficiency.
- Category 2 owns tax / MAGI calculations and tax consequences.
- Category 5 owns coverage choices, premiums, ACA subsidy estimates, HSA / medical funding, and Medicare transition rules.
- Category 6 owns Social Security and pension commencement.
- Category 7 owns portfolio withdrawal sequencing and retirement-income approaches.

Keep the P0 year-stepped, recursively forkable multi-timeline experience in project context. After Categories 4–8, continue with personas, competitor feature comparisons, and a narrow, testable product wedge.
