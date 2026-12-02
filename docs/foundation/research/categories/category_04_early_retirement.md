# Category 4 — Early retirement and bridge funding

> Working-pass research extracted from the November 14, 2026 handoff. Rule values and sources are historical snapshots and must be reverified before product use.

**Status:** Working pass complete.

> **Decision status (November 23, 2026):** This research predates the recorded product decisions. Where they conflict, the decisions in [`decisions_and_hypotheses.md`](../../planning/decisions_and_hypotheses.md) govern. Most relevant here: **D5** (month/day precision for separation dates and Roth clocks), **D6** (account / plan distinctions, Roth basis and rollover tracking) and **D10** (user-selected withdrawals; no automatic optimization). The Priority 1/2/3 lists below are pre-decision working recommendations; the current candidate launch boundary for this category is in [cross-category synthesis §5.2](../../planning/cross_category_synthesis.md#52-candidate-first-release-capability-boundary).

**Objective:** Help users determine how to fund the period between leaving work and the arrival of other income or account-access milestones. The category focuses on liquidity, early access to retirement assets, and the eligibility / timing rules that affect whether a particular account can support spending before age 59½ or other milestones. It should quantify the bridge gap and explain viable access routes without duplicating tax optimization, healthcare planning, Social Security / pension decisions, or portfolio withdrawal strategy.

**Audience fit:**
- **FIRE planners:** especially people leaving full-time work years or decades before age 59½, Social Security, or Medicare; often need a deliberate taxable-asset / Roth / employer-plan access plan.
- **Conventional pre-retirees:** people retiring in their 50s or early 60s who need to bridge to age 59½, Medicare, pension commencement, Social Security, or another income source.
- **Public-sector employees:** people with governmental 457(b) plans, whose access and early-distribution-tax treatment differs from 401(k)/403(b) accounts.
- **Workplace-plan participants separating near age 55:** users who may qualify for the separation-from-service exception and need to avoid accidentally giving up access through an unsuitable rollover.
- **Couples / households:** where different work-exit dates, ages, account ownership, and income start dates create multiple overlapping bridge periods.
- **Analytical DIY users:** users who want to model each account's availability, distribution tax treatment, and the consequences of alternative access paths.

## Category boundary — what belongs here and what does not

Category 4 owns **early access to assets and bridge sufficiency**. It determines which resources may be available in a given year, under what account / age / separation conditions, and whether those resources can fund the gap. It does not own every calculation affected by a withdrawal.

- **Work-exit timing, phased work, severance, and the decision to retire** belong in Category 3. Category 3 supplies the work-exit date, earned income, and any part-time / consulting income.
- **Ordinary income tax, Roth conversion tax sizing, capital gains, MAGI, withholding, and state tax** belong in Category 2. Category 4 supplies the proposed distribution / conversion amounts and dates, and consumes the tax results.
- **Employer coverage, COBRA, ACA premiums / premium tax credits, HSA use, and Medicare timing** belong in Category 5. Category 4 includes the required healthcare cash need in bridge spending but does not calculate coverage or subsidies.
- **Social Security and pension start dates / amounts** belong in Category 6. Those benefits reduce the bridge gap once they begin; Category 4 does not optimize their claiming or election.
- **Withdrawal sequencing across taxable, tax-deferred, Roth, and other portfolio accounts; asset allocation; cash buckets; and sustainable retirement-income methods** belong in Category 7. Category 4 identifies which accounts are accessible and the size / duration of the funding gap, then passes that information to Category 7.
- **Taxable-account accumulation** belongs in Category 1. Category 4 uses the resulting balance, cost basis, and liquidity as a potential bridge resource.
- **Survivor / estate consequences** belong in Category 8, though account ownership and beneficiary status may affect which resources are available to a surviving spouse or beneficiary.

A crucial distinction for the entire category: **avoiding the 10% additional tax on an early distribution does not necessarily make the distribution income-tax-free.** A traditional 401(k), 403(b), traditional IRA, or governmental 457(b) distribution may still be included in ordinary income even when a penalty exception applies. Roth IRA contribution basis has different treatment. The app must show income tax and additional-tax treatment as separate results. IRS Publication 575 and the IRS early-distribution guidance distinguish the additional tax from the taxable portion of a distribution. Sources: https://www.irs.gov/publications/p575 and https://www.irs.gov/taxtopics/tc558.

## Strategy inventory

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

## Strategy notes and modeling implications

1. **Taxable-asset and cash bridge funding**

   **What it is / best fit:** A household uses cash, cash equivalents, and taxable brokerage assets to pay expenses after work stops and before it can or chooses to draw from retirement accounts or begin other income. This is a central FIRE planning path and can also be useful for someone retiring in their 50s.

   **Eligibility / inputs:** There is no retirement-account age gate. Capture the proposed bridge start and end dates; cash and taxable-account balances; cost basis by holding / tax lot where available; expected dividends, interest, and other taxable income; planned spending; other earned income; and dates / amounts of pension or Social Security income supplied by Category 6. Healthcare costs and coverage assumptions come from Category 5.

   **Potential benefit:** A sufficiently funded taxable bridge can provide flexible access without the 10% early-distribution additional tax and can give Roth conversions time to season through their five-year periods. It can also reduce the need to use a restrictive 72(t) schedule.

   **Trade-offs / interactions:** Selling appreciated assets can create capital gains; the amount realized is not automatically all taxable because basis matters. Interest, dividends, and realized gains can increase income / MAGI and may affect ACA premium tax credits. Market declines early in retirement can reduce the bridge's useful life. Category 2 owns gain and income-tax estimates; Category 5 owns ACA / healthcare calculations; Category 7 owns the ongoing portfolio withdrawal and investment approach. The app should not prescribe specific investments or asset allocations.

   **App scope:** A bridge-sufficiency calculation is a strong initial capability: show annual required cash, other income, accessible asset balances, estimated tax handoffs, and the first year a funding shortfall appears. Allow users to change assumptions and compare the result on separate timeline branches. For taxable sales, support user-entered basis / lot data and pass realized-gain assumptions to Category 2. IRS Publication 550 explains adjusted basis and the importance of identifying the shares sold: https://www.irs.gov/publications/p550.

2. **Rule of 55 and qualifying separation-from-service access**

   **What it is / best fit:** A 10% additional-tax exception may apply to distributions from a qualified employer retirement plan after separation from service when the separation meets the calendar-year age test (C4-P03). Certain qualified public-safety employees and private-sector firefighters may qualify under an earlier threshold (C4-P04). This can be useful for a person retiring from an employer in their mid-50s.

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

   **What it is / best fit:** Section 72(t) provides an exception to the additional tax (C4-P01) for a properly structured series of substantially equal periodic payments based on the individual's life expectancy or joint life expectancy. It may allow an early retiree to draw from an IRA before age 59½. If payments come from an employer plan, the participant generally must separate from service before payments begin.

   **Eligibility gates / methods:** Use the applicable rules for the start date and account type. [IRS Notice 2022-6](https://www.irs.gov/pub/irs-drop/n-22-06.pdf) describes three accepted calculation methods: required minimum distribution (RMD), fixed amortization, and fixed annuitization. The inputs include the account balance and valuation date, age / life-expectancy table, designated beneficiary where relevant, interest rate where applicable, selected method, first payment date, and plan / custodian distribution mechanics. Separate SEPPs must be maintained as separate arrangements for their respective accounts.

   **Potential benefit:** SEPP can unlock tax-deferred assets for a person who is too young for the age-55 exception and lacks enough taxable or Roth basis assets to cover the entire bridge.

   **Trade-offs / common mistakes:** It is a high-consequence commitment, not an ordinary flexible withdrawal plan. Once established, the account generally cannot receive additions or distributions outside the SEPP. Payments must continue without a disqualifying modification until the minimum duration ends (C4-P05). An impermissible modification can trigger the 10% additional tax that would have applied to prior distributions plus interest. The annual amount may be poorly matched to changing spending needs, and the account can be depleted earlier than desired. Distributions generally remain taxable income. IRS guidance describes the three methods and the minimum-duration rule. Sources: https://www.irs.gov/retirement-plans/substantially-equal-periodic-payments and https://www.irs.gov/publications/p575.

   **App scope:** Include in the broad catalog and consider a guided estimator in a later release. The app must label the result as an estimate, expose the selected method and assumptions, and provide a prominent checklist for tax-professional / plan-administrator review before execution. Do not let a user casually change the annual amount or add other withdrawals to the same SEPP account in a scenario without showing that the modeled change may invalidate the exception. A complete tax opinion or execution workflow is out of scope.

5. **Roth IRA regular-contribution basis access**

   **What it is / best fit:** Roth IRA distributions follow ordering rules. Regular Roth IRA contributions are treated as distributed first; conversion / rollover contributions are next (generally first-in, first-out, with taxable portions before nontaxable portions); investment earnings are last. A return of regular contribution basis is not included in gross income. This can be a source of flexibility for FIRE users who have accumulated meaningful Roth IRA contribution history.

   **Eligibility gates / inputs:** This is a Roth IRA rule, not a generic rule for a designated Roth account inside a 401(k) or 403(b). The app needs the user's regular contribution history, prior distributions, conversion / rollover history, taxable and nontaxable conversion portions, and all Roth IRA balances / distributions needed to apply the aggregation and ordering rules.

   **Potential benefit:** Regular contribution basis can generally be accessed before age 59½ without the 10% additional tax, which can provide a limited bridge resource.

   **Trade-offs / common mistakes:** Withdrawing contribution basis permanently removes assets that otherwise could remain invested for tax-advantaged growth. Users often confuse regular contributions with conversions or earnings. A Roth IRA's separate qualified-distribution five-year test and the conversion-specific five-year early-distribution periods must not be collapsed into one clock. IRS Publication 590-B sets out both the qualified-distribution requirements and ordering rules. Source: https://www.irs.gov/publications/p590b.

   **App scope:** A basis ledger / estimator is reasonable if users can enter historical contributions and distributions. Clearly label the result as user-data dependent, require records where possible, and avoid inferring contribution basis from the account's current balance.

6. **Roth conversion ladder for early access**

   **What it is / best fit:** A user converts selected amounts from pre-tax retirement accounts to a Roth IRA over successive years. Each conversion has a separate early-distribution period (C4-P06) relevant to the additional tax on a later distribution of the taxable portion. After the applicable five-year period has run, the amount attributable to that taxable conversion can generally be withdrawn without the 10% additional tax even if the person is still under age 59½, assuming no other disqualifying facts.

   **Eligibility gates / inputs:** Track each conversion separately: tax year, gross amount, taxable / nontaxable portion (Category 2 calculates it with the [pro rata rule](category_02_tax_optimization.md#ira-basis-and-the-pro-rata-rule)), destination Roth IRA, and associated distribution history. Also track ordinary Roth IRA ordering rules and the separate period used to determine whether a Roth distribution is a qualified distribution (C4-P07). A conversion ladder generally requires an initial funding source for the first five years, such as taxable assets, regular Roth contribution basis, eligible governmental 457(b) assets, or another applicable access route.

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

## Trigger and timing classification

Base trigger types are defined once in the [strategy catalog index](../strategy_catalog_index.md#trigger-types). Each label below shows its base type in brackets.

- **Age-triggered:** [Age] the separation-year age for the general Rule-of-55 exception (C4-P03); earlier age / service combinations for certain public-safety employees and private-sector firefighters (C4-P04); the ordinary end of the additional-tax period (C4-P02) on most qualified-plan / IRA distributions.
- **Employment-event-triggered:** [Event] separation from service, severance, retirement, or another plan-defined distributable event for Rule of 55, governmental 457(b), and employer-plan SEPP access.
- **Conversion-date-triggered:** [Date / window] each Roth conversion starts its own early-distribution period (C4-P06); the separate qualified-distribution clock (C4-P07) runs from the owner's first Roth IRA contribution year.
- **Account / plan-triggered:** [Condition / threshold] governmental versus tax-exempt 457(b), IRA versus employer plan, rollover-origin amounts, plan distribution terms, and account source history.
- **Expense / life-event-triggered:** [Event] qualifying medical expenses, unemployment-related IRA health-insurance premiums, disability, terminal illness, higher education, first home, birth / adoption, domestic abuse, disaster, and emergency expenses.
- **Continuous / annual:** [Continuous] bridge sufficiency, available taxable assets, spending needs, realized gains, and the amount of accessible assets remaining before the next milestone.

A given user may have several access routes at once. The strategy engine should show which account / tranche is available, the reason, the earliest date, the tax treatment, and the conditions that could invalidate the result. Do not treat age 59½ as the only relevant access milestone.

## Key inputs and calculation scope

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

## Proposed first-release prioritization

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

## Modeling boundaries and safety controls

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

## Rule concepts (United States)

| Topic | Verified planning implication | Category ownership |
|---|---|---|
| General early-distribution tax | The additional tax (C4-P01) generally applies to the taxable portion of many qualified-plan / IRA distributions before the age in C4-P02, unless an exception applies; regular income tax may still apply | Category 4 identifies access / penalty treatment; Category 2 estimates income tax |
| Rule of 55 | A qualified-plan distribution after separation may qualify when separation meets the age test (C4-P03); the exception does not apply to IRAs | Category 4 |
| Public-safety / firefighter separation rules | Certain qualified public-safety employees and private-sector firefighters can use an earlier age or years-of-service threshold (C4-P04), subject to statutory definitions and separation timing | Category 4 |
| Governmental 457(b) | Distributions from an eligible state / local governmental 457 plan generally are not subject to the additional tax (C4-P01); amounts attributable to transfers / rollovers from qualified plans are treated differently | Category 4 |
| Non-governmental 457(b) | Tax-exempt employer 457(b) plans differ materially from governmental plans in eligibility, taxation, rollover options, and plan funding; do not apply governmental-plan access assumptions to them | Category 4 |
| SEPP / 72(t) | IRS guidance recognizes RMD, fixed-amortization, and fixed-annuitization methods; the required series generally cannot be modified before the minimum duration ends (C4-P05) without potential recapture | Category 4 |
| Roth IRA ordering | Regular contributions come out first, then conversion / rollover contributions (taxable portion first, first-in first-out), then earnings; each conversion has its own early-distribution period (C4-P06) | Category 4 tracks access; Category 2 models conversion tax |
| ACA premium tax credits | Marketplace savings use household MAGI, so taxable distributions and Roth conversions can affect coverage economics; Category 5 owns the subsidy calculation | Category 5 calculates; Category 2 supplies MAGI; Category 4 supplies modeled distribution / conversion events |
| Taxable-account bridge | Sale proceeds require adjusted-basis and holding-period information to estimate taxable gain; gross proceeds should not be treated as fully taxable income | Category 2 calculates; Category 4 uses the net bridge resource |

Sources establish these as federal planning rules; plan-specific provisions, detailed statutory definitions, tax-year amendments, and state taxation still require verification before product output. The IRS currently published sources used here include 2025 editions of Publications 575, 590-B, and 550 and the 2025 Instructions for Form 5329; verify the applicable edition and current law again before launch and for each tax year.

## Parameters (United States)

Values as checked November 14, 2026. They are snapshots: reverify each value against its source before product use. Parameter IDs are permanent; other documents refer to them.

**Change risk:** *Annual* = indexed or reset each year. *Sunset YYYY* = ends by law after that year. *Pending* = legislation or a proposed rule may change it. *Stable* = set by law, not indexed.

| ID | Parameter | Value | Year | Source | Change risk |
|---|---|---|---|---|---|
| C4-P01 | Additional tax on early distributions | 10% of the taxable portion, unless an exception applies; regular income tax may still apply | 2026 | [IRS Topic 558](https://www.irs.gov/taxtopics/tc558); [IRS Topic 557](https://www.irs.gov/taxtopics/tc557) | Stable |
| C4-P02 | Age at which the additional tax generally stops applying | 59½ | 2026 | [IRS Topic 558](https://www.irs.gov/taxtopics/tc558); [IRS Topic 557](https://www.irs.gov/taxtopics/tc557) | Stable |
| C4-P03 | Separation-from-service exception (Rule of 55) age | Separation in or after the calendar year the employee reaches 55; qualified employer plans only, not IRAs | 2026 | [IRS Topic 558](https://www.irs.gov/taxtopics/tc558); [IRS Pub 575](https://www.irs.gov/publications/p575) | Stable |
| C4-P04 | Public-safety / firefighter separation threshold | Year of reaching age 50 or completing 25 years of service under the plan, whichever is earlier | 2026 | [IRS Pub 575](https://www.irs.gov/publications/p575); [IRS Form 5329 instructions](https://www.irs.gov/instructions/i5329) | Stable |
| C4-P05 | SEPP / 72(t) minimum duration | Later of 5 years after the first payment or reaching age 59½ | 2026 | [IRS SEPP FAQs](https://www.irs.gov/retirement-plans/substantially-equal-periodic-payments); [IRS Pub 575](https://www.irs.gov/publications/p575) | Stable |
| C4-P06 | Roth conversion early-distribution period | 5 tax years per conversion, starting January 1 of the conversion tax year | 2026 | [IRS Pub 590-B](https://www.irs.gov/publications/p590b) | Stable |
| C4-P07 | Roth IRA qualified-distribution period | 5 tax years, starting with the first tax year for which any Roth IRA contribution was made for the owner | 2026 | [IRS Pub 590-B](https://www.irs.gov/publications/p590b) | Stable |
| C4-P08 | Designated Roth qualified-distribution period | 5-taxable-year period of participation in the plan, starting the first day of the taxable year of the first designated Roth contribution to that plan (counting that year); not carried to a Roth IRA by a rollover | 2026 | [IRS FAQs on designated Roth accounts](https://www.irs.gov/retirement-plans/retirement-plans-faqs-on-designated-roth-accounts) (opened December 1, 2026) | Stable |

### Concept notes for these parameters

- Rule names that contain numbers ("Rule of 55", "72(t)", "the 10% additional tax", "before age 59½") stay in the prose as names. The values are C4-P01 to C4-P03.
- The conversion period (C4-P06) and the qualified-distribution period (C4-P07) are separate clocks. Track them separately.
- A disqualifying SEPP modification before C4-P05 ends can trigger recapture of the additional tax on earlier distributions, plus interest.
- Distributions from an eligible governmental 457(b) plan generally are not subject to C4-P01. Amounts rolled in from qualified plans are treated differently.

**Sources consulted for Category 4 (checked November 14, 2026):**

- IRS, Topic No. 558, Additional Tax on Early Distributions from Retirement Plans Other Than IRAs: https://www.irs.gov/taxtopics/tc558
- IRS, Topic No. 557, Additional Tax on Early Distributions from Traditional and Roth IRAs: https://www.irs.gov/taxtopics/tc557
- IRS, Publication 575 (2025), Pension and Annuity Income: https://www.irs.gov/publications/p575
- IRS, Instructions for Form 5329 (2025): https://www.irs.gov/instructions/i5329
- IRS, Substantially Equal Periodic Payments (72(t) / SEPP) FAQs: https://www.irs.gov/retirement-plans/substantially-equal-periodic-payments
- IRS, Notice 2022-6 (SEPP methods; supersedes Rev. Rul. 2002-62 and Notice 2004-15; opened December 2, 2026): https://www.irs.gov/pub/irs-drop/n-22-06.pdf
- IRS, Publication 590-B (2025), Distributions from Individual Retirement Arrangements (IRAs): https://www.irs.gov/publications/p590b
- IRS, Comparison of Tax-Exempt 457(b) Plans and Governmental 457(b) Plans: https://www.irs.gov/retirement-plans/comparison-of-tax-exempt-457b-plans-and-governmental-457b-plans
- IRS, 401(k) Resource Guide — Plan Participants — General Distribution Rules: https://www.irs.gov/retirement-plans/plan-participant-employee/401k-resource-guide-plan-participants-general-distribution-rules
- IRS, Publication 550 (2025), Investment Income and Expenses: https://www.irs.gov/publications/p550
- HealthCare.gov, Modified Adjusted Gross Income (MAGI): https://www.healthcare.gov/glossary/modified-adjusted-gross-income-magi/

## Category 4 conclusions

- Keep 8 strategies in the broad Category 4 catalog, but distinguish the core bridge plan from specialized account-access mechanisms and one-time exception screening.
- Treat account access as a structured, date-sensitive rule set, not a single “retirement account available at age X” property. Eligibility depends on account type, plan sponsor, date of separation, rollover source, conversion year, and plan terms.
- Show **income-tax treatment** and **early-distribution additional-tax treatment** separately in every estimate.
- Make taxable-asset bridge sufficiency, Rule-of-55 awareness, governmental 457(b) classification, Roth IRA basis tracking, and rollover-impact warnings the strongest first-release candidates.
- Treat 72(t) as an advanced, high-consequence strategy with a strict commitment and recapture model; do not make it a casual one-click optimization.
- Treat Roth conversion ladder planning as a coordinated Category 2 / 4 / 5 workflow: Category 4 tracks access clocks and the initial bridge, Category 2 estimates taxes, and Category 5 estimates healthcare / ACA effects.
- Do not consolidate governmental and non-governmental 457(b) accounts, Roth IRAs and designated Roth plan accounts, or regular Roth contributions and taxable conversions into one generic account type.
- Preserve the P0 multi-timeline requirement: each branch should be able to test different retirement years, plan-retention / rollover decisions, funding sources, conversion schedules, and access strategies, then compare yearly bridge gaps and balances.
- Store rule version, effective tax year, jurisdiction, account / plan type, employer / separation conditions, source of funds, required evidence, primary source, and last-verified date with each strategy rule.
