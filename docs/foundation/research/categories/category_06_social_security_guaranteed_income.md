# Category 6 — Social Security and guaranteed income

> Working-pass research prepared November 20, 2026. Benefit rules, wage limits, premium limits, and plan protections below are U.S. federal snapshots checked on the stated date. They are not permanent assumptions; reverify primary sources and applicable plan terms before product use.

**Status:** Working pass complete.

> **Decision status (November 23, 2026):** This research predates the recorded product decisions. Where they conflict, the decisions in [`decisions_and_hypotheses.md`](../../planning/decisions_and_hypotheses.md) govern. Most relevant here: **D9** (user-entered SSA estimates and administrator pension quotes; no full SSA formula, live annuity quotes or QLAC calculator) and **D13** (survivor-benefit and pension-survivor calculations deferred to a later release). Statements below that make household survivor outcomes first-class describe the eventual scope, not the initial release. The Priority 1/2/3 lists below are pre-decision working recommendations; the current candidate launch boundary for this category is in [cross-category synthesis §5.2](../../planning/cross_category_synthesis.md#52-candidate-first-release-capability-boundary).

**Objective:** Help users understand and model the timing, amount, and household consequences of Social Security retirement and family benefits, employer pension commencement and payment elections, and private lifetime-income products. The category should show how these income sources interact across a household's retirement timeline, including survivor income and longevity protection. It should compare user-controlled scenarios without asserting that one claiming age, pension form, or annuity purchase is universally optimal.

**Audience fit:**
- **Conventional pre-retirees:** people deciding when to claim Social Security, when to commence a pension, and how to coordinate those dates with work exit and Medicare.
- **FIRE planners:** people who may stop working well before Social Security eligibility and need to model the eventual start of a guaranteed lifetime income floor.
- **Couples with different ages or earnings:** households coordinating two individual Social Security records, spousal eligibility, pension survivor elections, and the possibility of one adult outliving the other.
- **Divorced or widowed users:** people whose Social Security eligibility may depend on a former spouse's record or a deceased worker's record.
- **Public-sector and other pension participants:** people with defined-benefit, cash-balance, governmental, union, or other employer pension arrangements, including pensions based partly on work not covered by Social Security.
- **People with substantial tax-deferred or taxable assets:** users evaluating whether some assets might be exchanged for lifetime income through a private annuity or QLAC.
- **Analytical DIY users:** people who want to compare exact claiming months, income streams, pension payment forms, survivor outcomes, and the risks or trade-offs of guaranteed income.

## Category boundary — what belongs here and what does not

Category 6 owns **Social Security benefit estimation / claiming choices, employer pension benefit commencement and payout elections, and private annuity / guaranteed-income comparisons**. It determines projected benefit amounts and start dates, explains eligibility and payment-form rules, and passes the resulting guaranteed-income cash flows to the rest of the plan.

- **Federal and state income tax, taxable Social Security, pension / annuity income taxability, withholding, and tax-return calculations** belong primarily in Category 2 (Tax optimization). Category 6 supplies benefit and payment amounts, account / payment type, and dates. Category 2 determines taxable income and the applicable tax effects. Social Security benefits may be partly taxable; pension and annuity payments may contain taxable and tax-free components depending on the plan, contributions, and contract.
- **Work-exit dates, continued work, part-time work, and the employment transition** belong in Category 3 (Retirement timing and transition). Category 3 supplies work dates, earned income, and future-earnings assumptions. Category 6 calculates how covered earnings and benefit claiming interact with those dates.
- **Early access to assets and the pre-Social-Security bridge** belong in Category 4 (Early retirement and bridge funding). Category 4 identifies the funding gap before Social Security or pension income begins; Category 6 supplies selected start dates and estimated income amounts.
- **Healthcare coverage, Medicare enrollment, and IRMAA premium calculations** belong in Category 5 (Healthcare planning). Category 6 supplies benefit commencement and gross benefit amounts as household-income inputs. Category 5 owns Medicare timing / premiums and Category 2 owns the relevant tax-return income measure.
- **Savings accumulation, employer-plan contributions, and account balances** belong in Category 1. Category 6 may compare a pension or annuity quote and use user-supplied account values, but it does not own 401(k)/IRA accumulation.
- **Portfolio allocation, investment selection, withdrawal sequencing, cash buckets, and sustainable portfolio withdrawals** belong in Category 7 (Withdrawal and portfolio strategies). Category 6 supplies predictable income streams, dates, survivor options, and annuity contract assumptions. It does not choose which portfolio assets to sell or recommend a security, fund, or allocation.
- **Long-term-care planning, life insurance, broader longevity risk, survivor balance-sheet planning, estate distribution, and beneficiary strategy** belong primarily in Category 8 (Risk, protection, and legacy). Category 6 models statutory Social Security survivor benefits and pension/annuity survivor-payment options; Category 8 owns the wider survivor and legacy plan.

Important distinctions:
- **Stopping work is not the same as claiming Social Security.** The retirement benefit depends on the earnings record and the age/month benefits begin. The app must permit work cessation and benefit commencement to occur in different years.
- **The worker's delayed retirement credits and a spouse's benefit are not the same calculation.** A worker's retirement benefit can rise after full retirement age until delayed credits stop (C6-P03). A spousal benefit is generally based on a share of the worker's primary insurance amount (PIA) (C6-P10) and is not simply that share of the worker's delayed-claim check.
- **Survivor benefits have distinct eligibility and filing rules.** Deemed filing generally coordinates retirement and spousal benefits, but does not apply to survivor benefits. A surviving spouse may be able to start survivor benefits while allowing their own retirement benefit to grow, or may use the reverse sequence where the facts support it.
- **A pension promise, a lump-sum value, and a private insurance annuity are different instruments.** Employer plan rules and PBGC protections are not identical to an insurer's claims-paying ability and state guaranty-association arrangements.
- **A lifetime income payment is not the same as an inflation-adjusted payment.** A fixed nominal pension or annuity may lose purchasing power over a long retirement unless the contract or plan includes an inflation adjustment.
- **A survivor percentage changes both the participant's initial pension payment and the surviving spouse's later income.** Compare the household-level cash flows, not only the retiree's first monthly payment.

## Strategy inventory

Retain the following 10 strategies in the broad catalog. This is catalog coverage, not a commitment to implement all calculations or recommendations in the first release.

| # | Strategy | What it addresses | Primary audience / fit |
|---|---|---|---|
| 1 | Social Security retirement claiming-age optimization | Comparing benefit commencement before, at, or after full retirement age, including delayed retirement credits (C6-P03) | Both; especially couples and people with flexible retirement dates |
| 2 | Earnings-record and work-while-claiming analysis | Reviewing the earnings record (C6-P20), future covered earnings assumptions, and the retirement earnings test when benefits begin before full retirement age | Both; especially late-career workers, self-employed people, and phased retirees |
| 3 | Spousal benefits and dual-entitlement coordination | Estimating spousal benefits, own-versus-spousal amounts, deemed filing, and household claiming interactions | Married couples; especially one-earner or unequal-earnings households |
| 4 | Divorced-spouse retirement benefits | Screening eligibility on a former spouse's record and modeling the income effect without assuming the former spouse's claim date is required in all cases | Divorced users who meet the age and marriage-length tests (C6-P12) |
| 5 | Survivor benefits and retirement-benefit switching | Estimating widow(er) / surviving-divorced-spouse benefits and coordinating survivor and own retirement benefit start dates | Widowed users and households concerned about survivor income |
| 6 | Child, dependent, and family-maximum benefit coordination | Identifying potential child-in-care, dependent-child, and family-maximum effects on a worker's record | Households with qualifying children or dependents; specialized |
| 7 | Employer pension commencement and service-milestone planning | Comparing early, normal, and later pension commencement under plan-specific age, service, and benefit-formula rules | Defined-benefit and cash-balance plan participants |
| 8 | Pension payment-form and lump-sum election comparison | Comparing single-life, joint-and-survivor, period-certain, lump-sum, and other plan-offered forms, including spouse protection and PBGC coverage | Pension participants and spouses; high consequence |
| 9 | Private immediate and deferred lifetime-income annuities | Comparing insurer-provided lifetime-income options, joint-life / survivor features, inflation options, liquidity, costs, and insurer risk | Retirees with assets and a stated interest in guaranteed income |
| 10 | Qualified longevity annuity contracts (QLACs) | Evaluating a deferred income annuity purchased with eligible retirement-plan / IRA assets as a later-life income floor and RMD-planning feature | Higher-balance tax-deferred account holders; advanced |

## Strategy notes and modeling implications

1. **Social Security retirement claiming-age optimization**

   **What it is / best fit:** A worker can generally start Social Security retirement benefits as early as the earliest eligibility age (C6-P01), receive an unreduced benefit at full retirement age (FRA; C6-P02), or delay beyond FRA to earn delayed retirement credits until they stop (C6-P03). A later start produces a higher monthly worker benefit but forgoes payments during the delay. The choice affects not only the worker's lifetime payments but also the potential survivor benefit available to a spouse.

   **Eligibility / inputs:** Capture each person's date of birth (including the January 1 birth-date convention used by SSA), covered earnings record or current SSA estimate, intended work-exit date, future covered earnings assumption, desired benefit start month, filing status for tax handoff, marital / former-marital status, and other eligible household records. Claiming age must be stored at month-level precision rather than rounded to whole years. FRA depends on birth year (C6-P02).

   **Potential benefit:** The comparison can show the trade-off between earlier cash flow and a higher later monthly payment, and how delaying a higher earner's benefit may increase the amount available to the surviving spouse. A scenario engine can compare claiming dates without presenting the result as a guaranteed lifetime return or a universal break-even age.

   **Trade-offs / common mistakes:** Delaying is not automatically better. A user may need the income earlier, have health or longevity considerations, be supporting a spouse or dependent, or have other liquidity needs. The value of delaying depends on survival duration, inflation adjustments, tax effects, household composition, and whether another family member's benefit is affected. Do not call delayed credits an investment return. The credit increases the Social Security benefit formula; it does not represent a liquid or inheritable account balance.

   **App scope:** Priority 1 should allow users to enter SSA estimates for selected start ages/months (ideally 62, FRA, and 70) and compare the resulting cash flows by timeline. If the app calculates a benefit itself, it needs the complete covered-earnings history or SSA-supplied PIA, birth date, yearly wage-indexing factors, and effective-dated bend points / reduction / credit rules. Clearly distinguish an SSA estimate based on assumed future earnings from an estimate based on the user's proposed stop-work date. SSA's own online estimate should remain the source of record for official benefits.

2. **Earnings-record and work-while-claiming analysis**

   **What it is / best fit:** SSA generally bases a worker's retirement benefit on the highest years of wage-indexed covered earnings (C6-P20). A person with fewer than that number of covered years has zero years included in the missing slots. A person with a full record may still increase the benefit by adding a year that replaces a lower year. Stopping work can therefore affect the eventual benefit even if the person waits until the last delayed-credit age to claim.

   **Retirement earnings test:** If a person receives retirement benefits before FRA and continues working, SSA may temporarily withhold some benefits when wages or net self-employment earnings exceed the annual exempt amount. One limit and withholding ratio applies to a person who remains below FRA all year (C6-P06). A higher limit and a lower ratio apply to earnings in the months before FRA in the calendar year the person reaches FRA (C6-P07). Starting with the month FRA is reached, there is no earnings limit. Pensions, annuities, interest, dividends, and investment gains are not counted as earnings for this test.

   **Potential benefit / trade-offs:** The feature can show whether additional covered work may replace a low earnings year and can flag temporary benefit withholding when someone claims and continues working. Benefits withheld under the earnings test are not simply forfeited; SSA adjusts the benefit at FRA to account for months in which benefits were withheld. The earnings test is not the same as income tax, the ACA MAGI test, or Medicare IRMAA.

   **App scope:** Capture actual annual covered earnings, future earnings assumptions, work type (employee / self-employed), selected claim month, FRA, and the year-specific earnings-test limits. Show a separate line for benefits paid, benefits withheld, and post-FRA adjustment. Include an SSA earnings-record review reminder because inaccurate or missing wage records can change estimates. For an initial version, accept the user's SSA earnings record / statement rather than attempting automatic payroll-record retrieval.

3. **Spousal benefits and dual-entitlement coordination**

   **What it is / best fit:** A spouse may be eligible for a benefit on a worker's record, generally up to a share of the worker's PIA at the spouse's FRA (C6-P10). The spouse's own retirement benefit is also evaluated. If the spouse qualifies on both records, the payment is not simply both full benefits added together; SSA generally pays the person's own benefit plus any applicable spousal excess, subject to the relevant filing rules.

   **Eligibility / inputs:** Capture marriage status and date, both birth dates, both workers' records / PIA or SSA estimates, each person's intended claiming month, whether the worker has filed for retirement benefits, and whether a qualifying child is in the spouse's care. The spouse's minimum age, the child-in-care alternative and the ordinary marriage-duration rule are in C6-P10, subject to exceptions.

   **Deemed filing:** For people in the deemed-filing birth cohort (C6-P11), if they are eligible for both their own retirement and a spouse's or divorced-spouse benefit when benefits begin, filing for one generally counts as filing for the other. The rule applies from the earliest claiming age through and beyond FRA. People born before that cohort may still be able to use a restricted application for spousal benefits after reaching FRA, if they meet the applicable rules. This is a birth-cohort exception, not a general strategy for younger retirees. Survivor benefits are different and are not subject to deemed filing; see Strategy 5.

   **Potential benefit / trade-offs:** Household scenarios can compare the two workers' claiming dates and the effect of a larger worker benefit on current and survivor income. A spousal benefit can be reduced when started before the spouse's FRA. Delaying the worker's retirement benefit beyond FRA increases that worker's benefit, but should not be presented as an automatic increase to the spousal benefit's ceiling (C6-P10).

   **App scope:** Build a household eligibility and benefit comparison, not a file-and-suspend optimization. Store the applicable birth-cohort deemed-filing rule and exceptions as versioned rules. Include a warning that a worker generally must be entitled to retirement benefits before a current spouse can receive a spousal benefit. A qualifying divorced spouse may be independently entitled after the required divorce period, covered in Strategy 4.

4. **Divorced-spouse retirement benefits**

   **What it is / best fit:** An eligible divorced person may receive a benefit based on a former spouse's Social Security record. The former spouse's current spouse or other eligible family members are not necessarily affected by the divorced spouse's claim.

   **Eligibility / inputs:** Generally, the divorced person must meet the age, unmarried and marriage-length tests in C6-P12, counting the marriage until the divorce became final. The former spouse generally must be entitled to retirement or disability benefits. If the former spouse meets the age and insured tests and the divorce has been final for the required period (C6-P12), an independently entitled divorced spouse may qualify even when the former spouse has not filed. The claimant's own retirement entitlement is compared with the divorced-spouse amount; the claimant does not receive two full benefits added together.

   **Remarriage / edge cases:** Remarriage generally ends entitlement on a living former spouse's record while the claimant is currently married, subject to specific exceptions. Survivor benefits based on a deceased former spouse have different remarriage and duration-of-marriage rules. Do not reuse the living divorced-spouse rules for a surviving divorced spouse.

   **Potential benefit / trade-offs:** This can be a material source of retirement income for a person with a shorter or lower-paid earnings record. The product can help the user discover an eligibility path they might otherwise overlook.

   **App scope:** Start with an educational screening checklist and a place to enter an SSA-confirmed estimate. Do not require or collect the former spouse's Social Security number in the app. SSA determines entitlement and payment; the app should not infer an ex-spouse's benefit amount from incomplete facts or encourage users to contact an ex-spouse for private financial data.

5. **Survivor benefits and retirement-benefit switching**

   **What it is / best fit:** A surviving spouse or qualifying former spouse may receive a benefit based on a deceased worker's Social Security record. The eligibility ages for surviving spouses, disabled surviving spouses and child-in-care cases, and the marriage-duration tests for surviving spouses and surviving divorced spouses, are in C6-P13, subject to statutory exceptions.

   **Amount / timing:** Survivor FRA is not always the same as retirement FRA. A surviving spouse who claims at the earliest survivor age receives a reduced share of the deceased worker's benefit, rising with age to the full amount at survivor FRA (C6-P14). The actual amount depends on the deceased worker's benefit entitlement and claiming history, including any delayed retirement credits and applicable early-claim reductions. A deceased worker who delayed retirement beyond FRA may leave a higher survivor benefit; a worker who claimed early may leave a lower survivor amount under the applicable rules.

   **Benefit switching:** A person eligible for both their own retirement benefit and a survivor benefit may be able to claim one first and switch later to the other. Deemed filing does not apply between survivor and retirement benefits in the same way it applies to retirement and spousal benefits. SSA examples include starting survivor benefits first and letting the person's own retirement benefit grow until delayed credits stop (C6-P03). The reverse sequence may be relevant in other circumstances.

   **Trade-offs / common mistakes:** The survivor does not simply receive the deceased person's benefit plus their own full retirement benefit. The family maximum, the survivor's age, the deceased worker's claim timing, and the survivor's own record may all affect the payable amount. Survivor-benefit early reductions can affect later entitlement; the model must not apply worker retirement reduction tables to survivor benefits.

   **App scope:** Treat this as a high-priority household scenario, even if the first release uses SSA-provided survivor estimates rather than a full survivor calculation engine. Allow each adult to have independent retirement and survivor claim dates, store the deceased worker's actual benefit / claiming record, and compare the surviving household's income before and after death. Keep the broader estate, life-insurance, and long-term-care analysis in Category 8.

6. **Child, dependent, and family-maximum benefit coordination**

   **What it is / best fit:** Certain children, a spouse caring for an eligible child, and in some cases dependent parents may qualify for benefits on a worker's record. Children of a retired worker may generally receive up to a share of the worker's PIA (C6-P15); survivor child benefits are generally higher, subject to the family maximum and eligibility conditions. A spouse caring for a qualifying child may qualify without the ordinary minimum age (C6-P10).

   **Family maximum:** SSA limits the total monthly benefits payable to eligible family members on one worker's record. The formula is based on the worker's PIA and year of eligibility, and eligible spouse / child payments may be reduced to stay within the cap. The family maximum does not generally reduce the worker's own retirement benefit. Divorced-spouse benefits are excluded from the family-maximum calculation. The family-maximum formula and bend points (C6-P09) are adjusted by year.

   **Potential benefit / trade-offs:** These rules can affect a couple with minor or disabled children, a surviving family, or certain dependent parents. They are unlikely to be central to every retirement-planning user but should be visible when household facts indicate possible eligibility.

   **App scope:** First release should provide eligibility prompts and official SSA links rather than a full auxiliary-benefit claims engine. More advanced calculation must model all potentially entitled family members, each entitlement month, each person's own record, survivor status, and the family maximum for the applicable eligibility year. Avoid implying that every child or dependent qualifies.

7. **Employer pension commencement and service-milestone planning**

   **What it is / best fit:** A defined-benefit or cash-balance plan may provide an employer-sponsored benefit based on age, service, compensation, contributions / credits, and plan-specific actuarial terms. The date a participant starts the pension may be independent of the date employment ends. Some plans offer early-retirement subsidies, service milestones, temporary supplements, or delayed commencement adjustments.

   **Eligibility / inputs:** Capture plan type, normal retirement age/date, earliest commencement date, credited service, vesting, benefit formula, compensation history where relevant, benefit statement estimates at several start dates, and any written plan-specific early-retirement or subsidy provisions. For a cash-balance plan, collect the stated account balance and the plan's annuity-conversion / interest-credit terms where needed. The Summary Plan Description, benefit statement, and administrator's formal estimates control; a generic formula should not replace them.

   **Potential benefit:** Comparing pension commencement dates can reveal the trade-off between starting a smaller monthly payment earlier and waiting for a larger monthly payment later. If the pension has a temporary bridge supplement or service milestone, the start date may also change the household's Social Security or portfolio-income needs.

   **Trade-offs / common mistakes:** Do not assume the pension begins automatically when work ends. Do not infer a benefit from years of service alone. Early retirement subsidies, salary averaging, service-credit definitions, payment forms, and commencement deadlines vary by plan. A pension election may be difficult or impossible to change after payments start.

   **App scope:** Make the plan administrator's estimates for alternative start dates and payment forms first-class user inputs. Store the estimate date, plan year, participant age, spouse age, service assumptions, and payment option. The app can compare the supplied values over time, but complex actuarial calculations, disputed service credit, and plan-document interpretation should be referred to the plan administrator or an actuary.

8. **Pension payment-form and lump-sum election comparison**

   **What it is / best fit:** A pension may offer a single-life annuity, qualified joint-and-survivor annuity (QJSA), optional survivor percentages, period-certain payments, a lump sum, or other plan-specific forms. A single-life option may pay more while the participant is alive but stop at death; a joint-and-survivor option generally pays less initially and continues a stated percentage to the surviving spouse.

   **Spouse protection:** Under federal qualified-plan rules, a QJSA is generally the default form for married participants in defined-benefit and money-purchase plans unless the participant and spouse properly waive it. The surviving spouse's annuity must be at least a minimum share of the amount paid during the participant's life (C6-P17). A plan may offer a qualified optional survivor annuity at a different percentage. A waiver generally requires written spouse consent, witnessed by a notary or plan representative, within the applicable election window. Other defined-contribution plans may have different default protections and exceptions.

   **Lump sum versus lifetime pension:** A lump sum provides control, portability, liquidity, and the potential to leave remaining assets to beneficiaries. It also transfers investment, longevity, withdrawal, and sequence-of-returns risk to the household. A lifetime pension annuity transfers much of the individual longevity / investment-management risk to the plan, subject to the plan's financial backing and any PBGC guarantee, but can provide less liquidity and may lose purchasing power if it has no COLA. Joint-survivor protection reduces the initial monthly payment in exchange for continued income to the survivor.

   **PBGC / plan security:** PBGC generally insures eligible private-sector defined-benefit plans, not 401(k) or other defined-contribution account balances. Single-employer and multiemployer plans have separate guarantee programs and formulas. State / local government, federal government, church, and other exempt plans may not be PBGC-insured. PBGC guarantees (C6-P21) are subject to age, payment-form, plan-termination-date, service, benefit, and statutory limits; they should not be equated with a blanket guarantee of every promised dollar.

   **Potential benefit / trade-offs:** A structured comparison can show first-year and lifetime household income, the survivor's later income, the effect of inflation assumptions, and the liquidity / bequest trade-off. The best form depends on household needs, ages, health / longevity assumptions, other guaranteed income, liquid resources, and preferences—none of which creates a universal answer.

   **App scope:** Accept administrator-provided quotes for each offered payment form and compare them under consistent household survival and inflation assumptions. Show the survivor's income separately. Include a checklist to verify PBGC coverage, plan funding / termination status, COLA provisions, reemployment impact, beneficiary rules, and election deadlines. For a lump sum rolled into an IRA or another plan, Category 2 owns rollover tax treatment and Category 7 owns subsequent investment / withdrawal choices. Do not recommend rolling over or taking a lump sum.

9. **Private immediate and deferred lifetime-income annuities**

   **What it is / best fit:** An individual can purchase an annuity contract from an insurance company with a lump sum or a series of payments. A single-premium immediate annuity (SPIA) generally starts income soon after purchase; a deferred income annuity (DIA) starts payments at a selected future date. Payment options may include single life, joint life, period certain, cash refund, or other contract-specific guarantees.

   **Potential benefit:** A lifetime payout can reduce the risk that an individual outlives the assets allocated to that contract. A deferred income annuity may create a later-life income floor while leaving other assets available for earlier retirement years. A joint-life option can provide continued income to a spouse, usually in exchange for a lower initial payment.

   **Trade-offs / common risks:** The purchase is generally illiquid once annuitized. A single-life contract may stop at the annuitant's death; a joint or refund option changes the payment amount. A fixed nominal payment loses real purchasing power when prices rise unless the contract includes an inflation adjustment or step-up. The insurer's financial strength and claims-paying ability back the contract; an annuity is not a bank deposit or a federal-government guarantee. State guaranty-association protection, where applicable, is subject to state law and limits and is not a substitute for evaluating the insurer. Deferred accumulation annuities can include surrender charges, market-value adjustments, participation-rate / cap / spread limits, mortality-and-expense charges, rider fees, and commissions or other embedded costs.

   **Product types:** Distinguish fixed annuities, fixed indexed annuities, registered index-linked annuities (RILAs), and variable annuities. Fixed and fixed-indexed contracts have different guarantees and crediting limits; RILAs and variable annuities expose the contract value to investment loss and are securities subject to securities regulation. Some products include income riders or living benefits whose guaranteed withdrawal base is not the same as the cash surrender value. The product must not present a rider's income base as liquid account value.

   **App scope:** Use educational comparisons and user-entered quotes from licensed providers, with source date, issuer, state, age, premium, payout option, start date, guaranteed amount, survivor percentage, inflation adjustment, refund / period-certain feature, fees, surrender period, and insurer information. Do not request live quotes or recommend an insurer / contract in the initial product. Do not imply that tax deferral is an additional benefit when an annuity is held inside an already tax-deferred IRA or employer plan. Category 2 owns qualified / nonqualified tax treatment.

10. **Qualified longevity annuity contracts (QLACs)**

   **What it is / best fit:** A QLAC is a special form of deferred annuity purchased inside certain eligible retirement plans or IRAs (not a Roth IRA) to provide income beginning later in life. Before the annuity starting date, the QLAC value is excluded from the account balance used to calculate required minimum distributions, subject to statutory and contract requirements. Payments must begin no later than the latest start date (C6-P19).

   **Current limit:** The QLAC premium limit is indexed (C6-P18). This is a tax-year / effective-date rule and must be maintained as versioned data rather than embedded as a constant. The contract must satisfy the QLAC requirements; not every deferred annuity qualifies.

   **Potential benefit / trade-offs:** A QLAC may provide longevity income at an advanced age and can reduce the retirement-plan balance counted for RMD calculations before its annuity starting date. The trade-off is reduced liquidity and the possibility that the purchaser dies before receiving many payments. Survivor / return-of-premium features, payment escalation, and pricing affect the amount of income and must be read from the actual contract.

   **App scope:** Keep QLACs in the broad catalog and include a plain-language eligibility / feature checklist. A later calculation feature would need account type, premium amount, applicable-year dollar limit (C6-P18), contract form, start date, latest-start deadline (C6-P19), survivor provisions, and coordinated RMD inputs. Category 2 owns RMD tax amounts and overall tax calculations. Do not imply that a QLAC automatically improves every retirement plan or that all deferred annuities receive QLAC RMD treatment.

## Trigger and timing classification

Base trigger types are defined once in the [strategy catalog index](../strategy_catalog_index.md#trigger-types). Each label below shows its base type in brackets.

Use age, service, calendar, income, and household-event triggers. A fixed age alone is not enough.

- **Age / birth-cohort-triggered:** [Age] Social Security earliest retirement eligibility (C6-P01); FRA by birth year (C6-P02); delayed retirement credits (C6-P03); survivor eligibility ages (C6-P13); Medicare eligibility at 65 (Category 5); pension plan normal / early retirement ages; QLAC latest start date (C6-P19).
- **Earnings / work-event-triggered:** [Event] adding a covered earnings year, leaving work, phased employment, self-employment income, claiming Social Security while continuing work, or reaching the annual retirement earnings test limit.
- **Service / plan-year-triggered:** [Condition / threshold; Date / window] pension vesting, credited-service milestones, early-retirement windows, benefit accrual changes, actuarial commencement factors, QJSA election windows, and plan termination / PBGC events.
- **Marriage / divorce / survivor-event-triggered:** [Event] marriage, divorce, a former spouse reaching eligibility age, death of a spouse or former spouse, remarriage, a qualifying child entering or leaving care, and household changes affecting the family maximum.
- **Income / tax-year-triggered:** [Condition / threshold] annual Social Security COLA (C6-P04), taxable maximum (C6-P05), earnings-test limits (C6-P06, C6-P07), family maximum bend points (C6-P09), pension tax reporting, and QLAC premium limit (C6-P18). Tax calculations remain in Category 2.
- **Longevity / scenario-triggered:** [Continuous] alternative survival ages, first-death timing, joint-life versus single-life payment duration, survivor income gap, and the start of a deferred lifetime annuity.

A strategy may have multiple triggers. For example, a person retiring at 63 may stop work immediately, claim Social Security at 67, start a pension at 65, become Medicare-eligible at 65, and elect a joint-survivor pension. The app must represent these as independent dates and decisions.

## Key inputs and calculation scope

**Person / household information**
- Date of birth, exact age in months, sex only where a source or actuarial estimate legitimately requires it, marriage / divorce dates, current marital status, and spouse / former-spouse relationship.
- Each adult's expected longevity assumption or scenario age; keep this user-controlled and show sensitivity rather than infer a medical prognosis.
- Qualifying child / dependent status and dates of birth only when the user requests an auxiliary-benefit screen.
- Survivor scenario date and the identity of the deceased worker's benefit record.

**Social Security**
- SSA benefit estimates at 62, FRA, 70, or selected months; estimate creation date and future earnings assumption used by SSA.
- SSA-covered earnings history or user-entered earnings-history (C6-P20) / PIA data for an advanced calculation.
- Work-exit date, expected covered wages / net self-employment income, selected claiming month, and annual earnings-test limits.
- Current benefit amount, actual entitlement / filing date, COLA adjustments, and months of benefits withheld under the earnings test.
- Spouse / former-spouse / deceased-worker PIA or official estimate, claiming date, and any delayed retirement credits or early-claim reduction known to the user.
- Birth year, benefit type, family members potentially entitled, and the applicable family-maximum year.
- Whether any pension is based on work not covered by Social Security; use current WEP/GPO repeal rules (C6-P16) rather than obsolete reduction formulas.

**Employer pension**
- Plan type, sponsor, plan year, Summary Plan Description, vesting date, credited service, normal retirement date, earliest commencement date, and benefit formula.
- Plan administrator estimates at multiple retirement / commencement dates and for each available payment form.
- Single-life amount, joint-and-survivor percentage and amount, spouse age, COLA, period-certain / refund provisions, temporary supplements, lump-sum value, and election deadline.
- Plan funding / termination status and whether the plan is covered by PBGC; distinguish single-employer, multiemployer, government, and exempt plan categories.
- For cash-balance plans, account value and the plan's conversion method / interest-crediting terms.

**Private annuity / QLAC**
- Contract type, issuer, jurisdiction / state, quote date, premium, issue age, income start date, payout duration, single / joint-life selection, survivor percentage, refund / period-certain features, inflation adjustment, fees, rider costs, surrender schedule, and insurer ratings / financial-strength information from user-entered or licensed sources.
- QLAC-specific eligible account type, premium amount, contract certification, annuity starting date, survivor terms, and the relevant annual premium limit.
- Whether the annuity is qualified (inside an eligible retirement plan / IRA) or nonqualified (purchased with after-tax assets); Category 2 owns tax treatment.

**Cross-category handoffs**

| Source category | Inputs supplied to Category 6 | Category 6 output / consumer |
|---|---|---|
| Category 1 — Accumulation | Retirement-account balances, contribution history, pension plan contributions / account values where relevant | Pension and annuity income assumptions; no duplicate accumulation engine |
| Category 2 — Tax optimization | Filing status, tax-year income, taxable income, tax treatment of Social Security / pensions / annuities, AGI / MAGI | Gross Social Security, pension and annuity amounts / dates for tax projection; Category 2 calculates tax and withholding |
| Category 3 — Retirement timing | Work-exit dates, wages, future covered earnings, part-time / self-employment schedules, employer pension milestones | Revised claiming estimates, retirement earnings-test scenarios, and selected benefit commencement cash flows |
| Category 4 — Early retirement | Bridge funding need, years before Social Security / pension income starts, early-access assumptions | Selected benefit / pension start dates and amounts that reduce the bridge gap |
| Category 5 — Healthcare planning | Medicare eligibility and premium context, IRMAA timing, survivor health coverage assumptions | Gross benefit dates / amounts and household status for healthcare scenarios; Category 5 calculates healthcare premiums |
| Category 7 — Withdrawal / portfolio | Portfolio balance, withdrawal assumptions, asset-return and spending scenarios | Guaranteed-income streams, pension / annuity cash flows, and survivor income for portfolio withdrawal planning |
| Category 8 — Risk / legacy | Survivor household assumptions, longevity / long-term-care / estate context, beneficiary planning | Statutory Social Security survivor benefit and pension / annuity survivor cash flows; Category 8 owns broader risk / estate strategy |

## Proposed first-release prioritization

The following are working product priorities, not finalized engineering estimates or release commitments.

**Priority 1 — core benefit inputs and independent income timelines**
- Per-person Social Security estimate inputs, including SSA estimates at selected start ages/months and clear recording of the estimate date and assumed future earnings.
- Basic worker claiming comparison (62 / FRA / 70 or selected months), with correct birth-cohort FRA, early-claim reduction, delayed-credit end (C6-P03), and annual COLA assumptions.
- Work-exit / future covered earnings inputs and a basic earnings-test warning for users who claim before FRA and continue working.
- Basic household view for current-spouse benefit eligibility and deemed-filing warnings.
- User-entered employer pension estimates for alternate commencement dates and payment forms, including initial and survivor payment amounts.
- Annual gross guaranteed-income cash flows that feed Category 2 tax projections, Category 4 bridge needs, Category 5 IRMAA / coverage scenarios, and Category 7 withdrawal projections.

**Priority 2 — household complexity and pension / annuity comparison**
- Survivor benefit scenarios, independent survivor / own-retirement claim dates, and surviving-household income projections.
- Divorced-spouse eligibility screening and family / child-benefit prompts; detailed claims calculations can follow.
- Pension lump-sum versus lifetime payment-form comparison, QJSA spouse-protection alerts, and a basic PBGC coverage / guarantee-limit screen.
- Educational comparison of user-entered SPIA / DIA quotes, with single / joint-life, survivor, refund, inflation, liquidity, and insurer-credit assumptions.
- Social Security Fairness Act screening for users with non-covered government / public employment pensions.

**Priority 3 — specialized data and advanced calculations**
- Full SSA benefit recomputation from an imported or manually entered lifetime earnings record, including wage indexing, PIA bend points, family maximum, dual entitlement, and complex survivor rules.
- State- and employer-specific pension plan integrations, automated plan-document extraction, and full actuarial pension estimates.
- Detailed annuity quote data, contract illustrations, and product comparisons, subject to licensing, data agreements, and legal review.
- QLAC-specific RMD integration and advanced deferred-income / longevity scenario modeling.
- Full auxiliary child / dependent benefit and family-maximum calculations.

## Modeling boundaries and safety controls

- **Official benefit amount versus estimate:** an SSA statement or SSA award notice is the authoritative starting point. App estimates must be labeled as estimates and show the earnings assumptions, birth date, claiming month, and rule version. Do not imply SSA approval or a guaranteed future benefit amount.
- **No universal optimal claiming age:** do not label 62, FRA, or 70 as the best age. Show cash flows, survivor effects, tax / Medicare interactions, and user-controlled longevity scenarios without turning a heuristic break-even calculation into a recommendation.
- **No SSA application / representation:** do not file claims, represent a user before SSA, or guarantee a benefit decision. Link users to SSA for official estimates, earnings-record corrections, and applications.
- **Household and survivor privacy:** do not require a former spouse's Social Security number or collect unnecessary identifying information. Use user-entered estimates for former-spouse and deceased-worker records. Handle death / survivor assumptions with care and show household members separately.
- **Pension terms are plan-specific:** use the Summary Plan Description, formal benefit statement, and administrator quotes. Never infer eligibility, vesting, service credit, a subsidy, a QJSA waiver, or a payout form from employer name or job title.
- **PBGC is not a blanket guarantee:** check plan coverage and the separate single-employer / multiemployer program. Do not describe PBGC as guaranteeing every accrued or promised dollar. Government and certain other plans are generally outside PBGC insurance.
- **Annuity education, not sales:** compare user-supplied quotes and contract terms. Do not recommend a carrier, product, premium allocation, or purchase. Clearly show insurer credit risk, liquidity limits, surrender fees, costs, inflation, death-benefit options, and whether any payment is guaranteed by contract.
- **No portfolio / investment advice:** do not select securities, annuity issuers, investments, or an allocation to fund guaranteed income. Category 7 owns the portfolio strategy; product/legal counsel must review any personalized product recommendation or compensated referral.
- **Keep tax calculations separate:** Category 2 owns taxable Social Security, pension / annuity taxability, withholding, RMD taxation, and any state tax. Do not treat the percentage of Social Security benefits that may be taxable as a tax rate.
- **Version the rules:** Social Security FRA, annual COLA, taxable maximum, earnings-test exempt amounts, family-maximum bend points, WEP/GPO effective dates, PBGC guarantee limits, and QLAC limits must be effective-dated and sourced. Pension / annuity quotes must retain quote date and plan / contract version.
- **Longevity is uncertain:** show more than one user-selected survival age / scenario where relevant. Avoid using deterministic mortality assumptions as predictions of an individual user's lifespan.

## Parameters (United States)

Values as checked November 20, 2026. They are snapshots: reverify each value against its source before product use. Parameter IDs are permanent; other documents refer to them.

**Change risk:** *Annual* = indexed or reset each year. *Sunset YYYY* = ends by law after that year. *Pending* = legislation or a proposed rule may change it. *Stable* = set by law, not indexed.

| ID | Parameter | Value | Year | Source | Change risk |
|---|---|---|---|---|---|
| C6-P01 | Earliest Social Security retirement-benefit age | 62; the benefit is reduced for each month before FRA | 2026 | [SSA retirement age and reduction](https://www.ssa.gov/benefits/retirement/planner/agereduction.html) | Stable |
| C6-P02 | Full retirement age (FRA) by birth year | 66 for 1943–1954; rises 2 months per birth year for 1955–1959; 67 for 1960 and later | 2026 | [SSA retirement age and reduction](https://www.ssa.gov/benefits/retirement/planner/agereduction.html) | Stable |
| C6-P03 | Delayed retirement credit | 8% of the worker's benefit per year of delay after FRA (birth year 1943 or later); credits stop at age 70 | 2026 | [SSA delayed retirement credits](https://www.ssa.gov/benefits/retirement/planner/delayret.html) | Stable |
| C6-P04 | Cost-of-living adjustment (COLA) | 3.6%, for benefits payable from January 2027 | 2027 | [SSA 2027 COLA fact sheet](https://www.ssa.gov/cola/factsheets/2027.html) | Annual |
| C6-P05 | OASDI taxable maximum | $184,500 (2026); $192,300 (2027) | 2026, 2027 | [SSA 2027 COLA fact sheet](https://www.ssa.gov/cola/factsheets/2027.html) | Annual |
| C6-P06 | Retirement earnings test — below FRA all year | $24,480 (2026); $25,560 (2027); $1 withheld per $2 above the limit | 2026, 2027 | [SSA receiving benefits while working](https://www.ssa.gov/benefits/retirement/planner/whileworking.html); [SSA 2027 COLA fact sheet](https://www.ssa.gov/cola/factsheets/2027.html) | Annual |
| C6-P07 | Retirement earnings test — year FRA is reached | $65,160 (2026); $67,920 (2027), for earnings before the FRA month; $1 withheld per $3 above the limit; no limit from the FRA month | 2026, 2027 | [SSA receiving benefits while working](https://www.ssa.gov/benefits/retirement/planner/whileworking.html); [SSA 2027 COLA fact sheet](https://www.ssa.gov/cola/factsheets/2027.html) | Annual |
| C6-P08 | Maximum worker benefit at FRA | $4,152 per month (2026); $4,188 per month (2027) | 2026, 2027 | [SSA 2027 COLA fact sheet](https://www.ssa.gov/cola/factsheets/2027.html) | Annual |
| C6-P09 | Family-maximum bend points | $1,712, $2,471 and $3,223, for a worker who turns 62 or dies before 62 in 2027 | 2027 | [SSA family maximum formula](https://www.ssa.gov/oact/COLA/familymax.html) | Annual |
| C6-P10 | Spousal benefit ceiling and basic eligibility | Up to 50% of the worker's PIA at the spouse's FRA; spouse at least 62 or caring for a qualifying child; marriage generally at least 1 year | 2026 | [SSA family benefits](https://www.ssa.gov/family/amount) | Stable |
| C6-P11 | Deemed-filing birth cohort | Born on or after January 2, 1954 (age 62 on or after January 2, 2016); restricted application possible only for earlier cohorts | 2026 | [SSA filing rules (deemed filing)](https://www.ssa.gov/benefits/retirement/planner/claiming.html) | Stable |
| C6-P12 | Divorced-spouse eligibility tests | Claimant at least 62 and unmarried; marriage at least 10 years; independent entitlement after 2 continuous years of divorce when the former spouse is at least 62 and insured | 2026 | [SSA POMS RS 00202.005](https://secure.ssa.gov/apps10/poms.nsf/lnx/0300202005) | Stable |
| C6-P13 | Survivor eligibility ages and marriage duration | Age 60 (50 if disabled; any age in some child-in-care cases); marriage generally at least 9 months; surviving divorced spouse: marriage at least 10 years | 2026 | [SSA survivor eligibility](https://www.ssa.gov/survivor/eligibility) | Stable |
| C6-P14 | Survivor benefit range | About 71.5% of the deceased worker's benefit at age 60, up to 100% at survivor FRA | 2026 | [SSA survivor amount](https://www.ssa.gov/survivor/amount) | Stable |
| C6-P15 | Child benefit on a retired worker's record | Up to 50% of the worker's PIA, subject to the family maximum | 2026 | [SSA family benefits](https://www.ssa.gov/family/amount) | Stable |
| C6-P16 | WEP / GPO repeal effective date | Benefits payable for January 2024 and later (Social Security Fairness Act) | 2024 onward | [SSA Social Security Fairness Act](https://www.ssa.gov/benefits/retirement/social-security-fairness-act.html) | Stable |
| C6-P17 | QJSA minimum survivor percentage | At least 50% of the participant's annuity | 2026 | [DOL EBSA ERISA FAQs](https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/faqs/retirement-plans-and-erisa); [IRS QJSA](https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-qualified-joint-and-survivor-annuity) | Stable |
| C6-P18 | QLAC premium limit | $210,000 (2026); $220,000 (2027) | 2026, 2027 | [IRS Notice 2025-67](https://www.irs.gov/pub/irs-drop/n-25-67.pdf) (2026); [IRS Notice 2026-66](https://www.irs.gov/pub/irs-drop/n-26-66.pdf) (2027) | Annual |
| C6-P19 | QLAC latest payment start | First day of the month after the employee's 85th birthday | 2026 | [IRS Form 1098-Q instructions](https://www.irs.gov/instructions/i1098q) | Stable |
| C6-P20 | Benefit computation years | Highest 35 years of wage-indexed covered earnings; missing years count as zero | 2026 | [SSA when you stop working](https://www.ssa.gov/benefits/retirement/planner/stopwork.html) | Stable |
| C6-P21 | PBGC maximum monthly guarantee | Single-employer plans terminating in 2027: $8,113.64 a month for a straight-life annuity starting at age 65 ($7,302.28 joint and 50% survivor). The amount changes with age at start and payment form; use the full table. Does not apply to multiemployer plans | 2027 | [PBGC maximum monthly guarantee](https://www.pbgc.gov/workers-retirees/learn/guaranteed-benefits/monthly-maximum) | Annual |
| C6-P22 | Age attainment, first month at 62, and payment timing | A person attains an age on the day before the birthday. Retirement benefits can start in the first month the person is 62 throughout the whole month (birthday on the 1st or 2nd: the birthday month; otherwise the next month). Benefits are paid in the month after they are due. The SSA-1099 shows the benefits received in the year | 2026 | [SSA POMS RS 00615.015](https://secure.ssa.gov/POMS.NSF/LNX/0300615015); [SSA iClaim help](https://www.ssa.gov/help/iClaim_startBenefits.html); [SSA blog, SSA-1099 (January 30, 2025)](https://www.ssa.gov/blog/en/posts/2025-01-30.html) | Stable |
| C6-P23 | Retirement earnings test — grace-year monthly rule | In the grace year (the first year with benefits that has a non-service month before FRA; usually the first year of retirement, [SSA Handbook 1807](https://www.ssa.gov/OP_Home/handbook/handbook.18/handbook-1807.html), opened December 1, 2026), a full benefit is paid for any whole month the person is "retired": earnings in the month at or below $2,040 (under FRA all of 2026) or $5,430 (reaching FRA in 2026), and no substantial services in self-employment (more than 45 hours a month, or 15 to 45 hours in a highly skilled business) | 2026 | [SSA special earnings limit rule](https://www.ssa.gov/benefits/retirement/planner/rule.html) (opened December 1, 2026) | Annual |

### Concept notes for these parameters

- Delayed retirement credits (C6-P03) increase the benefit formula. They are not a guaranteed investment return and not a liquid or inheritable balance.
- The COLA (C6-P04) does not replace the claiming-age reduction or the delayed-credit calculation.
- The OASDI taxable maximum (C6-P05) affects covered earnings for the benefit calculation. It is not the Medicare HI wage cap.
- The earnings test (C6-P06, C6-P07) counts wages and net self-employment earnings only. It is a temporary withholding, not a tax; SSA adjusts the benefit at FRA for withheld months.
- The maximum worker benefit (C6-P08) is not a typical estimate; it requires a maximum covered-earnings history.
- The full family maximum depends on PIA and year of eligibility, not only on C6-P09. Divorced-spouse benefits are outside the family-maximum calculation.
- Do not apply the worker's delayed credits as a simple multiplier to the spousal ceiling (C6-P10).
- Living divorced-spouse rules (C6-P12) and surviving divorced-spouse rules (C6-P13) differ. Remarriage rules also differ.
- The survivor amount (C6-P14) depends on the deceased worker's entitlement and claim history. Do not apply worker retirement reduction tables to survivor benefits.
- Do not use old WEP / GPO reductions for benefit months on or after C6-P16; keep the effective-date history for earlier months.
- Plan type, waiver and spouse consent matter for the QJSA (C6-P17).
- Before the annuity starting date, QLAC value is excluded from the RMD account balance if the contract requirements are met (C6-P18, C6-P19).
- PBGC (C6-P21) insures eligible private defined-benefit plans only, not 401(k) balances. Single-employer and multiemployer programs differ. Use the applicable year, age and payment-form limits, not a universal cap.
- Taxable Social Security (up to the share in C2-P17) and pension / annuity taxability belong to Category 2. Category 6 supplies gross amounts and payment type.

These parameters are not a substitute for an official estimate, and not a complete benefit-calculator specification. Social Security family benefits, survivor benefits, and the family maximum require separate rules and may not be estimated accurately by applying a single percentage to one household benefit.

**Sources consulted for Category 6 (checked November 20, 2026):**

- Social Security Administration, *Your Retirement Age and When You Stop Working*: https://www.ssa.gov/benefits/retirement/planner/stopwork.html
- Social Security Administration, *Retirement Age and Benefit Reduction*: https://www.ssa.gov/benefits/retirement/planner/agereduction.html
- Social Security Administration, *Delayed Retirement Credits*: https://www.ssa.gov/benefits/retirement/planner/delayret.html
- Social Security Administration, *Receiving Benefits While Working*: https://www.ssa.gov/benefits/retirement/planner/whileworking.html
- Social Security Administration, *2027 Cost-of-Living Adjustment (COLA) Fact Sheet*: https://www.ssa.gov/cola/factsheets/2027.html
- Social Security Administration, *What You Could Get from Family Benefits* (including spouse eligibility and family maximum): https://www.ssa.gov/family/amount
- Social Security Administration, *Spouse's Benefit Estimates*: https://www.ssa.gov/myaccount/spousal-benefits.html
- Social Security Administration, *Filing Rules for Retirement and Spouses Benefits (Deemed Filing)* (including divorced-spouse coverage and the survivor-benefit exception): https://www.ssa.gov/benefits/retirement/planner/claiming.html
- Social Security Administration, *Benefits for Divorced Spouses* (October 27, 2026): https://www.ssa.gov/blog/en/posts/2026-10-27.html
- Social Security Administration, POMS RS 00202.005, *Divorced Spouse*: https://secure.ssa.gov/apps10/poms.nsf/lnx/0300202005
- Social Security Administration, *Who Can Get Survivor Benefits*: https://www.ssa.gov/survivor/eligibility
- Social Security Administration, *What You Could Get from Survivor Benefits*: https://www.ssa.gov/survivor/amount
- Social Security Administration, *Full Retirement Age for Survivor Benefits*: https://www.ssa.gov/survivor/full-retirement-age-survivor
- Social Security Administration, *Formula for Family Maximum Benefit*: https://www.ssa.gov/oact/COLA/familymax.html
- Social Security Administration, *Social Security Fairness Act: WEP and GPO Update*: https://www.ssa.gov/benefits/retirement/social-security-fairness-act.html
- U.S. Department of Labor, Employee Benefits Security Administration, *FAQs about Retirement Plans and ERISA* (QJSA and spouse protection): https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/faqs/retirement-plans-and-erisa
- Internal Revenue Service, *Retirement Topics — Qualified Joint and Survivor Annuity*: https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-qualified-joint-and-survivor-annuity
- Pension Benefit Guaranty Corporation, *Understanding Your Pension and PBGC Coverage*: https://www.pbgc.gov/workers-retirees/learn/understanding-your-pension-pbgc-coverage
- Pension Benefit Guaranty Corporation, *Maximum Monthly Guarantee Tables* (2027 schedule updated October 19, 2026): https://www.pbgc.gov/workers-retirees/learn/guaranteed-benefits/monthly-maximum
- Internal Revenue Service, *Publication 575 — Pension and Annuity Income*: https://www.irs.gov/publications/p575
- U.S. Securities and Exchange Commission / Investor.gov, *Annuities* (types, insurer claims-paying ability, costs, surrender charges, tax treatment in retirement plans): https://www.investor.gov/introduction-investing/investing-basics/investment-products/annuities
- U.S. Securities and Exchange Commission / Investor.gov, *Variable Annuities*: https://www.investor.gov/introduction-investing/investing-basics/investment-products/annuities/variable-annuities
- U.S. Securities and Exchange Commission / Investor.gov, *Indexed Annuities* (fixed indexed versus registered index-linked annuities): https://www.investor.gov/introduction-investing/investing-basics/glossary/indexed-annuities
- National Association of Insurance Commissioners, *Annuity Buyer's Guide* (liquidity, surrender periods, commissions, illustrations, and contract trade-offs): https://content.naic.org/sites/default/files/call_materials/lvb-formatted-naic-annuity-buyers-guide.pdf
- Internal Revenue Service, *Instructions for Form 1098-Q — Qualifying Longevity Annuity Contract Information*: https://www.irs.gov/instructions/i1098q
- Internal Revenue Service, Notice 2025-67 (2026 QLAC premium limit; opened December 2, 2026): https://www.irs.gov/pub/irs-drop/n-25-67.pdf
- Internal Revenue Service, Notice 2026-66, published in Internal Revenue Bulletin 2026-48 (2027 QLAC premium limit; opened December 2, 2026): https://www.irs.gov/pub/irs-drop/n-26-66.pdf
- Internal Revenue Service, *Publication 915 — Social Security and Equivalent Railroad Retirement Benefits*: https://www.irs.gov/publications/p915

## Category 6 conclusions

- Keep all 10 strategies in the broad catalog. Social Security claiming, spouse / survivor benefits, pension elections, and guaranteed-income products have different eligibility rules and should remain distinct catalog records.
- Allow work exit, Social Security start, pension start, annuity income start, and Medicare start to occur independently for every adult in the household.
- Make household and survivor outcomes first-class. The higher earner's claim timing, a spouse's own benefit, survivor benefit eligibility, and pension survivor percentage can change the income of the surviving household materially.
- Use SSA-provided benefit estimates as the initial source of truth, with clear date and future-earnings assumptions. A full internal SSA formula implementation is a later, specialized calculation project.
- Treat the retirement earnings test as a temporary benefit-withholding rule based on wages / net self-employment earnings before FRA, not as an income tax or a permanent loss of the withheld amount.
- Include the Social Security Fairness Act repeal of WEP/GPO (C6-P16). Remove obsolete WEP/GPO calculations from current rule logic, while preserving the effective-date history for prior benefit months.
- Treat pension administrator quotes as plan-specific facts. Compare all offered payment forms and survivor amounts before any election; do not use generic formulas as if they were a plan's official benefit calculation.
- Distinguish a pension plan's payment promise and PBGC backstop from a private insurance annuity's insurer-backed guarantee. Show the actual applicable protection and its limits.
- Include private annuities and QLACs in the broad catalog, but prioritize neutral comparison and education over recommendations or quote integrations. The contract's liquidity, inflation, fees, survivor terms, and insurer credit risk need as much visibility as the headline income amount.
- Keep Social Security, pension, and annuity tax treatment in Category 2; Medicare / IRMAA in Category 5; portfolio withdrawal choices in Category 7; and broader survivor / estate / long-term-care planning in Category 8.
- Store all benefit percentages, age rules, wage limits, COLAs, PBGC guarantee tables, and QLAC limits as effective-dated source data. Reverify them annually and after legislation or regulatory changes.
