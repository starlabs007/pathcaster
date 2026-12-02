# Category 3 — Retirement timing and transition

> Working-pass research extracted from the November 14, 2026 handoff. Rule values and sources are historical snapshots and must be reverified before product use.

**Status:** Working pass complete.

> **Decision status (November 23, 2026):** This research predates the recorded product decisions. Where they conflict, the decisions in [`decisions_and_hypotheses.md`](../../planning/decisions_and_hypotheses.md) govern. Most relevant here: **D2** (journey A, “Can I retire, and when?”), **D3** (independent dates for each of two adults) and **D5** (annual rows with month/day event precision). The Priority 1/2/3 lists below are pre-decision working recommendations; the current candidate launch boundary for this category is in [cross-category synthesis §5.2](../../planning/cross_category_synthesis.md#52-candidate-first-release-capability-boundary).

**Objective:** Help users determine when and how to transition from employment into retirement, including whether to stop working entirely, reduce hours, accept an early-retirement offer, change work arrangements, or make a major household / housing transition. The category should compare different work-exit paths and their effects on income, benefits, savings, spending, and retirement readiness. It should not assume that stopping full-time work, claiming Social Security, starting a pension, and beginning portfolio withdrawals happen on the same date.

**Audience fit:**
- **Conventional pre-retirees:** compare working one or more additional years with retiring now; coordinate service milestones, vesting, pension eligibility, employer benefits, Social Security, and Medicare timing.
- **FIRE planners:** evaluate a hard stop, semi-retirement, consulting, seasonal work, or a temporary return to work; understand the income and benefit bridge before Social Security and Medicare.
- **Late starters / catch-up planners:** model whether a later retirement date, reduced hours, or a different work arrangement meaningfully improves the plan.
- **Couples with different ages or preferences:** coordinate one partner's exit with the other's continued earnings and employer coverage, and model distinct retirement dates.
- **Self-employed / small-business owners:** model a gradual wind-down, sale, succession, consulting transition, or cessation of business income; tax treatment of a sale remains a Category 2 cross-link.
- **Analytical DIY users:** compare exact dates, year-by-year cash flows, employment milestones, and the resulting changes in the household plan.

## Category boundary — what belongs here and what does not

Category 3 owns the **decision and sequencing of the work-to-retirement transition**. It combines inputs and results from other categories but should not duplicate their specialist calculations.

- **Tax consequences of the transition** (final wages, severance, deferred compensation, Roth conversions, capital gains, business-sale proceeds, tax-year timing, and state residency) belong primarily in Category 2. Category 3 supplies the expected work-exit date and income events.
- **Early access to retirement money and funding the pre-59½ / pre-60 / pre-65 bridge** belong primarily in Category 4. Category 3 can identify the length and size of the bridge but should not duplicate Rule of 55, 72(t), Roth conversion ladder, or other early-access workflows.
- **Employer health coverage ending, COBRA, ACA coverage, Medicare enrollment, and HSA/medical spending** belong primarily in Category 5. Category 3 supplies the proposed work-exit dates, household coverage status, and ages to that category.
- **Social Security claiming, pension commencement, survivor options, and annuity elections** belong primarily in Category 6. Category 3 should allow separate stop-work and benefit-start dates and consume benefit estimates from Category 6; it should not duplicate claiming optimizers or pension payout comparisons.
- **Withdrawal sequencing, portfolio-income methods, and investment allocation** belong primarily in Category 7. Category 3 may show the household's transition cash-flow gap and the amount that must be funded, but Category 7 owns the strategy for sourcing ongoing withdrawals.
- **Survivor and estate consequences** belong primarily in Category 8, with household transition dates and beneficiary information passed across.
- **Contribution strategy and employer match optimization** belong primarily in Category 1. Category 3 should model the loss or continuation of future contributions / match after employment changes, without creating a second contribution optimizer.

A foundational modeling distinction is that **the age or date work stops is not the same as the age or date retirement benefits begin**. SSA says a retirement benefit is based on the highest years of earnings (C6-P20) and the age benefits begin. Stopping before a full record of covered years can leave zero years in the computation; stopping after a full record can still matter when additional earnings replace lower-earning years. The work timeline should therefore feed Category 6 rather than assume the Social Security estimate is fixed once the user selects a claiming age. Source: SSA, *Your Retirement Age and When You Stop Working*.

## Strategy inventory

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

## Strategy notes and modeling implications

1. **Retirement-date and work-exit optimization:** Compare at least several candidate work-exit years (and, where plan rules matter, selected months / exact dates). For each path, model earned income, savings contributions, employer match, vesting, pension-service accrual where applicable, benefit-start assumptions supplied by Category 6, healthcare transition assumptions from Category 5, taxes from Category 2, and the years / amount of portfolio funding required. An additional year of work can improve the plan through salary, savings, employer benefits, and a shorter retirement horizon; it can also delay time away from work and may not be desirable for health, caregiving, or personal reasons. Show marginal effects of each additional year rather than labeling one date universally optimal. The user should be able to compare a preferred date with a financially stronger date and see the trade-off. 

   SSA-specific interaction: stopping work may change the worker's earnings record (C6-P20) even when Social Security claiming is deferred. The model should pass revised earnings history / future earnings assumptions to Category 6, which owns the primary-benefit calculation. Do not use a simplistic assumption that each extra work year necessarily increases Social Security; it matters whether the additional year replaces a lower year in the applicable record.

2. **Phased retirement, part-time work, and encore employment:** Support scenarios such as 100% employment to 0%, 100% to 80% to 50% to 0%, a fixed part-time schedule, consulting / self-employment, seasonal work, or a return to work after a full stop. Include gross and net earned income, schedule, duration, benefit eligibility / accrual changes, employer contribution changes, and expenses associated with working. Check whether the employer offers a formal phased-retirement program; do not assume the employee has a right to reduce hours while retaining benefits. DOL describes phased-retirement options as plan-dependent. The federal OPM phased-retirement program is a specific example, not a general private-sector rule: participation is voluntary, requires agency agreement, and has federal service / eligibility conditions. 

   Interactions: continuing work may allow additional savings and may replace low Social Security earnings years. If Social Security is already being received before full retirement age, the SSA retirement earnings test can reduce current payments above the annual wage / net-self-employment earnings limit; the limits and recalculation rules are owned by Category 6 and must be tax-year effective-dated. Some defined-benefit plans can suspend payments under plan rules when a retiree continues working beyond normal retirement age. The user should be prompted to ask the plan administrator for a written determination before assuming that reemployment and a pension can coexist without a payment interruption. 

3. **Household sequencing and staggered retirement:** Allow each adult in a household to have an independent work-exit date, part-time-work schedule, benefit-start dates, and health-coverage role. Compare both partners stopping work together against one partner continuing for one or more years. Model the effect on earned income, savings, employer contributions, healthcare coverage / dependent eligibility (Category 5), tax filing and household income (Category 2), and each person's Social Security / pension assumptions (Category 6). This can reduce the size or duration of the household's income gap, but the result depends on the working partner's compensation, plan rules, health coverage, and preferences. Do not assume that the working partner's employer coverage automatically covers the other adult or that continued employment is always financially preferable. Survivor-income implications belong in Category 8.

4. **Retirement transition-year cash flow and spending reset:** Produce a monthly or quarterly view around the work-exit date when useful, then reconcile it to annual projections. Include final wages, bonus / commission timing, severance, paid-leave payout if applicable, deferred-compensation payments, business income wind-down, pension or Social Security start dates supplied by Category 6, employer contribution cutoff, insurance premium changes from Category 5, tax payments from Category 2, one-time move / setup costs, and recurring spending after retirement. Separate one-time transition costs from ongoing retirement spending. Spending should be editable by category; the app should not assume that retirees automatically spend less. This strategy is a transition cash-flow view, not a duplicate of Category 7's long-term withdrawal-sequencing engine. It should show the gap that other strategies must fund and the effect of changing the date or work schedule.

5. **Employer exit benefits, vesting, and compensation timing:** Provide a structured checklist that asks users to review their current Summary Plan Description (SPD), plan documents, benefit statements, employment agreement, award agreements, and HR exit materials. Important items may include the vesting date for employer contributions and pension service credit; unvested employer match / profit sharing; bonus and commission eligibility; equity awards and post-termination exercise windows; nonqualified deferred compensation; accrued leave / PTO treatment; retiree life-insurance or disability coverage; employee stock purchase plans; HSA / FSA rules; and deadlines to elect, transfer, or claim benefits. These terms vary by employer, plan, state, and contract, so the product should not infer entitlements from job title or years of service. IRS guidance states that an employee's own plan contributions are always fully vested, while employer contributions can be subject to a vesting schedule; the user's plan documents govern the actual schedule. 

   Include a date comparison that lets a user test the difference between leaving just before versus just after a vesting milestone, service anniversary, bonus date, equity vest, plan-year end, or pension accrual milestone. This is a high-value checklist / alert capability, but the user must verify the plan-specific facts. Rollover, distribution, and account-consolidation choices are not modeled here: the checklist can surface the decision and send the user to Category 4 for early-access consequences and Category 7 for withdrawal / account-location strategy. 

6. **Early-retirement offers, severance, and voluntary separation incentives:** Compare the offered package with the counterfactual of continuing employment or leaving on a different date. Inputs may include lump-sum severance, salary continuation, bonus treatment, benefits subsidy / bridge (if offered), outplacement support, non-compete / release terms, forfeited compensation, equity vesting treatment, pension service credit, and any required decision deadline. Compare after-tax cash flows through Category 2 and health-coverage costs through Category 5. An offer can shorten the retirement runway if the household already has adequate resources, but can be harmful if the package is smaller than lost salary / benefits or if the work-exit date triggers benefit losses. 

   Severance is not generally required by the federal Fair Labor Standards Act; the Department of Labor describes it as a matter of agreement between employer and employee (or representative). Therefore, the app must model the written offer rather than assume any standard severance formula. Reviewing a release, age-discrimination waiver, non-compete, deferred compensation, or other contract term requires an employment attorney; a simple calculator cannot establish legal rights or whether an offer is fair.

7. **Housing, debt, and location changes at retirement:** Compare staying in the current home, downsizing, selling and renting, relocating, paying off or retaining a mortgage, or making other material housing changes. Capture estimated transaction / moving costs, sale price and mortgage payoff, replacement housing cost, property tax, insurance, HOA / maintenance, utilities, debt payment and interest, rent inflation, and any one-time renovations. Separate liquid proceeds from ongoing expense changes. A mortgage payoff can lower cash outflow but also consume assets that could remain liquid or invested; the app should compare user-supplied alternatives rather than recommend paying off all debt. A relocation scenario can affect state income taxes (Category 2), healthcare access / insurance costs (Category 5), and family / legacy considerations (Category 8). Residency and state tax conclusions require jurisdiction-specific rules and professional advice where facts are disputed.

## Trigger and timing classification

Base trigger types are defined once in the [strategy catalog index](../strategy_catalog_index.md#trigger-types). Each label below shows its base type in brackets.

- **Continuous / scenario-driven:** [Continuous] retirement-date selection, part-time work, consulting income, spending changes, housing costs, debt, and household work sequencing.
- **Age-triggered:** [Age] age-related retirement-plan or public-benefit milestones; detailed rules belong to Categories 4, 5, and 6.
- **Service-triggered:** [Condition / threshold] vesting cliffs, service anniversaries, pension service-credit milestones, benefit eligibility, and employer award schedules.
- **Calendar / plan-year-triggered:** [Date / window] annual bonus dates, equity vesting dates, plan-year contribution / true-up provisions, vacation accrual or payout dates, and benefit election windows.
- **Event-triggered:** [Event] layoff, voluntary buyout, business sale / closure, caregiving change, disability, spouse retirement, relocation, or return to employment.
- **Household-triggered:** [Event] one spouse's retirement or job change changes the other's income, insurance options, tax picture, or timing choices.

A strategy may have several trigger types. For example, a retirement date can be continuous as a scenario input but also constrained by a pension service milestone or an employer's annual equity vesting date.

## Key inputs and calculation scope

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

The strategy engine should distinguish **user-entered assumptions**, **employer-confirmed facts**, **government rule data**, and **app estimates**. A plan rule entered by the user should not be presented as a universal rule or as verified merely because a date was typed into the app.

## Proposed first-release prioritization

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

## Modeling boundaries and safety controls

**Defer or refer:**
- Legal interpretation of employment contracts, severance releases, non-competes, age-discrimination waivers, or ERISA plan disputes.
- Independent calculation of defined-benefit pension amounts or interpretation of complex pension elections (Category 6 / plan administrator / actuary).
- State-specific residency determinations and specialized property-tax / real-estate legal issues.
- Detailed stock-option, restricted-stock, or nonqualified deferred-compensation tax modeling without expert-reviewed rules; Category 2 owns tax treatment.
- Automatic ingestion or legal interpretation of employer documents unless the product later adds a reliable document workflow and user-verification controls.
- Portfolio trade, allocation, or withdrawal recommendations; Category 7 owns retirement-income and withdrawal approaches.

## Rule concepts (United States)

| Topic | Verified planning implication | Category ownership |
|---|---|---|
| Stop-work date and Social Security record | The SSA retirement benefit is based on the highest years of earnings (C6-P20) and the age benefits begin; stopping work before a full record can leave zero years in the calculation, while later earnings can replace lower years | Category 6 calculates benefits; Category 3 supplies work / earnings timeline |
| Work while receiving Social Security | An annual earnings-test limit applies to someone under FRA all year (C6-P06), and a higher limit applies in the year FRA is reached, for earnings before the FRA month (C6-P07). The test applies to wages and net self-employment earnings; the rules change at FRA | Category 6 |
| Vesting when leaving work | Employee contributions to an employer retirement plan are immediately fully vested; employer contributions can have plan-specific vesting schedules, within applicable legal limits | Category 1 models contributions; Category 3 flags work-exit dates and plan milestones |
| Employer-plan options after separation | IRS identifies leaving money in the plan, rolling to a new employer plan, taking a distribution, or rolling to an IRA as common options for a defined-contribution plan. Each has tax, access, fee, investment, and plan-rule consequences | Category 7 / Category 4; Category 3 flags the transition decision |
| Phased retirement | DOL notes that some plans may offer a phased-retirement option. OPM's federal program is voluntary, requires agency agreement, and has specific eligibility / service rules; it must not be generalized to all employers | Category 3, with employer / agency-specific eligibility |
| Pension payments after returning to work | Under some circumstances a defined-benefit plan may suspend payments when a retiree works beyond normal retirement age; the plan's SPD should explain rules and the retiree can request an advance determination | Category 6 calculates pension; Category 3 flags reemployment |
| Severance | Federal FLSA does not generally require severance pay; it is a matter of agreement between the employer and employee / representative | Category 3 models the written package; legal interpretation is external |

## Parameters (United States)

Category 3 owns no dated parameters. It uses Category 6 values: the benefit computation years ([C6-P20](category_06_social_security_guaranteed_income.md#parameters-united-states)) and the retirement earnings test ([C6-P06, C6-P07](category_06_social_security_guaranteed_income.md#parameters-united-states)). Do not copy those values here.

All Social Security earnings-test limits and plan / employment rules must be maintained as effective-dated data. The earnings-test limits are not a retirement-age threshold and should not be generalized to people already at or beyond FRA. The annual earnings test is separate from the income-tax treatment of benefits (Category 2).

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

## Category 3 conclusions

- Keep 7 strategies in the broad Category 3 catalog. Category 3 is the transition orchestrator, not the owner of every pension, tax, health-insurance, Social Security, or withdrawal calculation triggered by leaving work.
- Treat work cessation, Social Security claiming, pension commencement, Medicare / healthcare transition, and portfolio withdrawals as distinct dates and decisions. Users should be able to set them independently for each adult.
- Make retirement-date comparison a core capability: show the incremental effect of another year of work, not just an age-based retirement target.
- Include phased / part-time work and staggered couple retirement among the foundational scenarios; they are not edge cases for a product serving both conventional pre-retirees and FIRE users.
- Build an employer exit checklist around vesting, plan documents, compensation events, and deadlines. Keep employer plan terms explicitly user-entered or verified; don't assume universal benefits or severance formulas.
- Treat housing, debt, and relocation as optional scenario levers with clear one-time and recurring cash-flow effects; state tax and healthcare impacts cross-link to Categories 2 and 5.
- Use Priority 1/2/3 as the working product sequence. Keep detailed plan interpretation, employment-law advice, pension actuarial work, and full state-specific calculations outside the initial calculation scope.
- Store every date-sensitive rule with source, effective date, jurisdiction, applicable plan / employment type, and last-verified date. Preserve the source's uncertainty and plan-specific qualifications in user-facing explanations.
