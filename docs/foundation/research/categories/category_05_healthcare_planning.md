# Category 5 — Healthcare planning

> Working-pass research prepared November 20, 2026. Rules, premiums, income thresholds, and coverage dates below are U.S. federal snapshots checked on the stated date. They are not permanent assumptions; reverify primary sources and applicable state rules before product use.

**Status:** Working pass complete.

> **Decision status (November 23, 2026):** This research predates the recorded product decisions. Where they conflict, the decisions in [`decisions_and_hypotheses.md`](../../planning/decisions_and_hypotheses.md) govern. Most relevant here: **D8** (user-entered plan costs; bounded federal PTC / Medicare / IRMAA estimates; no plan recommendations or state-assistance eligibility), **D11** (shared tax / healthcare / withdrawal coordination) and **D14** (no detailed diagnoses or health records). The Priority 1/2/3 lists below are pre-decision working recommendations; the current candidate launch boundary for this category is in [cross-category synthesis §5.2](../../planning/cross_category_synthesis.md#52-candidate-first-release-capability-boundary).

**Objective:** Help users plan health-insurance coverage and healthcare costs across the transition from employment to retirement and through Medicare eligibility. The category should make coverage gaps, eligibility windows, premiums, cost sharing, tax-credit effects, HSA-funded medical spending, and Medicare enrollment decisions visible across the household timeline. It should compare user-defined coverage paths and surface deadlines and uncertainties without acting as an insurance broker, benefits administrator, or medical provider.

**Audience fit:**
- **Conventional pre-retirees:** people leaving work before age 65, people continuing to work after 65, and households coordinating employer coverage with Medicare enrollment.
- **FIRE planners:** people who may need individual-market coverage for many years before Medicare, particularly when income varies or is intentionally managed to preserve Marketplace premium tax credits.
- **People retiring in their early-to-mid 60s:** users with a short but potentially expensive pre-Medicare coverage gap and time-sensitive decisions about COBRA, spouse coverage, and Marketplace enrollment.
- **Households with staggered retirement dates:** couples or families where one adult continues working, one becomes Medicare-eligible, or dependents need their own coverage path.
- **Self-employed people and small-business owners:** users moving from employer-sponsored coverage to individual coverage, or evaluating coverage while operating a business.
- **Medicare-age households:** users comparing Original Medicare, Medicare Advantage, Part D, Medigap, and the effect of income-related premium adjustments.
- **Analytical DIY users:** people who want to test healthcare cost assumptions, income scenarios, plan cost-sharing, and coverage start/end dates across multiple timelines.

## Category boundary — what belongs here and what does not

Category 5 owns **healthcare coverage planning and the projected household cost of that coverage**. It should model coverage source, eligibility timing, premiums, plan cost sharing, Marketplace premium tax credits, HSA use for qualified medical spending, Medicare transition timing, Medicare coverage paths, and Medicare income-related premiums. It should consume tax, employment, and account information from other categories rather than duplicating their calculations.

- **HSA contribution eligibility, contribution limits, employer contributions, and HSA accumulation** belong primarily in Category 1 (Accumulation and savings optimization). Category 5 owns the healthcare-side consequences of spending HSA funds, the qualified-medical-expense categories relevant to retirement coverage, and the Medicare transition that ends HSA contribution eligibility.
- **Federal and state income tax, AGI, tax-return MAGI, capital gains, taxable retirement distributions, and tax reconciliation** belong in Category 2 (Tax optimization). Category 2 supplies the relevant income measures and tax effects. Category 5 applies the specific Marketplace and Medicare rules to the income inputs it receives. Do not assume that all programs use the same MAGI definition.
- **Work-exit dates, phased work, severance, employment status, and the timing of a spouse's retirement** belong in Category 3 (Retirement timing and transition). Category 3 supplies the work and employment timeline, including whether an adult or spouse remains actively employed.
- **Early access to retirement assets and bridge sufficiency** belong in Category 4 (Early retirement and bridge funding). Category 4 includes healthcare costs as a required spending need; Category 5 supplies coverage assumptions, premiums, cost-sharing estimates, and Medicare transition dates.
- **Social Security and pension start dates and amounts** belong in Category 6. Category 5 may consume those amounts as part of the household income context, but does not optimize their commencement.
- **Portfolio withdrawal sequencing, asset allocation, and retirement-income methods** belong in Category 7. Category 5 does not recommend which investment or account should fund premiums; it provides expected healthcare cash needs and the tax/program effects of relevant income assumptions.
- **Long-term-care insurance, custodial care, longevity risk, survivor planning, and estate consequences** belong primarily in Category 8 (Risk, protection, and legacy). Medicare generally does not cover ongoing custodial long-term care; do not present Medicare as a substitute for a long-term-care plan.

Important distinctions:
- **Coverage eligibility is not the same as affordability.** An individual may be eligible to enroll in a Marketplace plan but not eligible for a premium tax credit because affordable employer coverage, Medicare, Medicaid, or other qualifying coverage is available.
- **A premium is not the total cost of care.** Model premiums separately from deductibles, copayments, coinsurance, prescription costs, and the plan's applicable out-of-pocket maximum.
- **An offer of COBRA is not the same as active-employment group coverage for Medicare enrollment timing.** The Medicare Part B Special Enrollment Period is generally tied to the end of active employment or the qualifying job-based coverage, not the end of COBRA.
- **Marketplace premium tax credits are reconciled on the federal tax return.** An estimate of advance credits is not a guaranteed final subsidy; Category 2 owns the tax return calculation and reconciliation.
- **HSA rules have distinct contribution and spending treatment.** Medicare entitlement stops HSA contribution eligibility, while certain Medicare premiums can be paid from HSA funds after age 65. These are separate rules with different dates and tax consequences.

## Strategy inventory

Retain the following 9 strategies in the broad catalog. This is catalog coverage, not a commitment to implement every calculation or plan comparison in the first release.

| # | Strategy | What it addresses | Primary audience / fit |
|---|---|---|---|
| 1 | Employer, spouse, and retiree coverage transition | Understanding when current coverage ends, continuation or dependent eligibility, retiree coverage, and coverage through a working spouse | Both; especially households with staggered retirement dates |
| 2 | COBRA continuation and transition comparison | Evaluating the temporary continuation option, premium cost, election/payment deadlines, and alternatives such as a spouse's plan or Marketplace coverage | People leaving employer coverage; typically a short bridge |
| 3 | ACA Marketplace coverage and premium tax credits | Estimating individual/family coverage and advance premium tax credits using household composition, location, coverage eligibility, and income | FIRE and pre-65 retirees; self-employed users |
| 4 | Pre-Medicare healthcare cost and coverage-gap planning | Modeling premiums and out-of-pocket spending from work exit until Medicare or another coverage source begins | FIRE users and conventional retirees under 65 |
| 5 | HSA-funded qualified medical spending | Projecting use of existing HSA assets for eligible medical expenses and certain premiums, including Medicare transition considerations | HSA holders; both audiences |
| 6 | Medicare eligibility, enrollment, and employer-coverage coordination | Tracking initial and special enrollment periods, active-employment coverage coordination, and late-enrollment risks | People approaching or past age 65; working spouses |
| 7 | Medicare coverage-path and prescription-drug planning | Comparing Original Medicare with supplemental coverage and Part D versus Medicare Advantage, using user-entered needs and plan features | Medicare-eligible users |
| 8 | Medicare IRMAA premium planning and income-change review | Estimating income-related Part B and Part D premiums and identifying when an SSA reconsideration may be relevant after a qualifying life-changing event | Higher-income Medicare households; users with Roth conversions or income changes |
| 9 | Public coverage and Medicare cost-assistance screening | Flagging possible Medicaid, Medicare Savings Program, and Part D Extra Help pathways for users whose income/assets may qualify | Lower-income retirees, FIRE users, and people with limited resources; state-specific |

## Strategy notes and modeling implications

1. **Employer, spouse, and retiree coverage transition**

   **What it is / best fit:** Employer-sponsored health coverage can be a major part of compensation and a central retirement-timing constraint. The app should capture the actual coverage end date and the coverage options available to each household member when employment changes. It should support the possibility that one spouse continues working and that a dependent has a different coverage path.

   **Eligibility / inputs:** Ask which people are covered by each plan; whether coverage is based on the user's current employment, a spouse's current employment, a former employer's retiree arrangement, or another source; the date active employment ends; the plan's coverage termination date; employee-only and family premiums; employer contribution; dependent eligibility; and the employer's plan year. Capture whether the plan is a group health plan based on current employment or retiree coverage. Plan documents and the benefits administrator control actual terms.

   **Potential benefit:** Coordinating one adult's work and benefit timeline with another adult's coverage can prevent an unnecessary individual-market gap and avoid assuming that all household members transition at the same time. Employer retiree coverage, where available, may also provide a bridge or supplement, but it is employer-specific and should not be assumed.

   **Trade-offs / common mistakes:** A spouse's continued employment does not prove that the plan covers the retiring adult or that family coverage is affordable. A former employer's retiree plan is not necessarily equivalent to active employee coverage for Medicare coordination. At age 65, the size and type of employer group can affect whether active-employment coverage or Medicare pays first. CMS generally applies the 20-employee threshold for age-based Medicare Secondary Payer rules and a 100-employee threshold for certain disability-based rules; the exact situation must be checked.

   **App scope:** Build a person-by-person coverage timeline with start/end dates, coverage source, covered household members, user-entered premium and plan cost-sharing assumptions, and a verification status. Provide a benefits-exit checklist: request the Summary Plan Description, confirmation of coverage end date, COBRA election packet, retiree-plan terms, dependent coverage terms, and the date Medicare should begin. Do not infer plan benefits from employer name, job title, or years of service.

2. **COBRA continuation and transition comparison**

   **What it is / best fit:** Federal COBRA can allow eligible employees and family members to temporarily continue the same group health coverage after certain qualifying events, including employment termination other than for gross misconduct or a reduction in hours. For an ordinary termination/reduction-in-hours event, continuation is generally available for up to 18 months; other qualifying events and qualifying disability extensions can change the maximum period. State continuation laws may cover some smaller employers or situations outside federal COBRA.

   **Eligibility / timing:** The app should capture employer/plan type, qualifying event, date the coverage would otherwise end, election-notice date, eligible covered people, and any qualifying disability or second event. For the usual federal COBRA election, the qualified beneficiary has an election window (C5-P11). After election, the initial premium is generally due within a set period (C5-P12). The premium can be up to a maximum share of the plan's total cost, which covers the active employee and employer shares plus an administrative charge (C5-P13); a disability extension can have a higher permitted charge. Confirm the election notice and administrator deadlines.

   **Potential benefit:** COBRA may preserve provider relationships and continuity of treatment for a temporary period, and can serve as a bridge while another coverage source is arranged. The election window can provide time to compare costs and alternatives, subject to the consequences of waiting and any retroactive premium obligations.

   **Trade-offs / common mistakes:** The employee may have to pay the full plan cost rather than the subsidized employee contribution, making COBRA materially more expensive. COBRA does not generally qualify as active-employment coverage for the Medicare Part B Special Enrollment Period. Electing COBRA does not extend the Medicare Part B clock (C5-P03). Voluntarily dropping COBRA before it is exhausted generally does not create a new Marketplace Special Enrollment Period; exhaustion of COBRA may. A person who elects COBRA should not assume that the plan's provider network, costs, or drug coverage are the best available alternative.

   **App scope:** Offer a date-and-cost comparison among COBRA, eligible spouse/employer coverage, and Marketplace coverage. Display the election period, initial payment deadline, projected COBRA end date, and any Medicare enrollment deadline as separate alerts. Make clear that state mini-COBRA rules vary and are not fully modeled unless the app has verified state-specific data. Source: U.S. Department of Labor COBRA worker FAQ and guides.

3. **ACA Marketplace coverage and premium tax credits**

   **What it is / best fit:** Individuals and families who are not covered by an eligible employer plan, Medicare, Medicaid, or another disqualifying source may be able to enroll in a qualified health plan through the federal or a state Marketplace. Eligible households may receive an advance premium tax credit (APTC) to reduce monthly premiums. Cost-sharing reductions (CSR) may also lower eligible enrollees' deductibles, copayments, and coinsurance when they enroll in an eligible Silver plan.

   **Eligibility / inputs:** Capture state, county or ZIP code, household size, tax family, filing status, ages, expected annual household income, employer coverage offers, whether the offered coverage meets minimum value, and coverage start/end dates. Household income for the credit uses a specific household MAGI definition; Category 2 must provide the appropriate value, including the required additions to AGI such as tax-exempt interest and nontaxable Social Security benefits. The app must also account for employer affordability tests, tax household rules, and eligibility for Medicare, Medicaid, CHIP, and other coverage. Do not equate ordinary federal AGI with Marketplace MAGI without applying the statutory definition.

   **Enrollment windows:** The federal Marketplace has an annual Open Enrollment period with a deadline for January 1 coverage (C5-P15). State-based Marketplaces can have different dates or procedures. A qualifying loss of employer coverage generally creates a Special Enrollment Period around the loss event; the app should track the window before and after coverage loss (C5-P14). Exhausting COBRA may create a qualifying event, while voluntarily ending COBRA early or missing premium payments generally does not.

   **Tax-credit calculation and reconciliation:** The credit is tied to the household's income as a percentage of the federal poverty level, family size, local benchmark Silver premium, and applicable contribution percentage. The benchmark and actual plan premium vary by location and age. The user may elect to take all, some, or none of the estimated credit in advance. Any advance credit must later be reconciled on the tax return using Form 8962. Under rules in effect for tax years beginning after 2025, the temporary enhanced-credit rules have expired: the general income ceiling has returned (C5-P18), and the former income-based cap on repayment of excess advance credits no longer applies (C5-P19). A material income underestimate can therefore create a significant tax repayment.

   **Potential benefit:** Marketplace coverage can make a retirement date before age 65 viable and provide a continuous individual-market alternative to COBRA. Income-aware scenario testing is especially important for FIRE users who may have low wage income but taxable investment income, retirement distributions, or Roth conversions.

   **Trade-offs / common mistakes:** Marketplace MAGI is not simply wages or cash withdrawals. Interest, dividends, capital gains, taxable retirement distributions, and Roth conversions may change the credit. Non-taxable Social Security benefits and tax-exempt interest are also included in the Marketplace MAGI calculation. A household's credit can change when a spouse starts work, a dependent's tax status changes, a capital gain occurs, or a conversion is added to a scenario. Do not present a projected credit as guaranteed or advise users to suppress income-producing activity solely to obtain a subsidy.

   **App scope:** Implement an estimate using effective-dated federal rules and user-entered household and plan inputs. At a minimum, show full premium, estimated APTC, net premium, deductible, out-of-pocket maximum, and the assumptions used. The model should support low / expected / high income cases and show the effect of a change in Category 2 MAGI. Clearly identify results as planning estimates and direct users to HealthCare.gov or the state Marketplace for enrollment, plan availability, and final eligibility. Do not select a specific insurer or plan on the user's behalf.

4. **Pre-Medicare healthcare cost and coverage-gap planning**

   **What it is / best fit:** A person who leaves employment before becoming Medicare-eligible may need individual coverage for months or years. The category should help estimate the total cost of coverage from the work-exit date until Medicare or another eligible plan begins, not just display a premium.

   **Inputs / assumptions:** Capture coverage months, household members and ages, location, premium after any subsidy, deductible, copayments, coinsurance, out-of-pocket maximum, prescription assumptions, and a user-selected utilization level. Allow users to represent expected care with broad annual spending assumptions rather than requiring detailed diagnoses or medical records. Use plan-specific data only when it is current, location-specific, and clearly attributed.

   **Potential benefit:** A year-by-year health-cost estimate can reveal how sensitive a retirement date or FIRE plan is to coverage premiums, subsidy eligibility, and unexpected out-of-pocket spending. It gives Category 4 a more realistic bridge-cost input and allows the user to compare a retirement date, part-time work, or a spouse continuing employment.

   **Trade-offs / common mistakes:** Premiums and deductibles alone do not describe every possible cost. A plan's out-of-pocket maximum generally limits only covered in-network cost sharing under the plan's rules; premiums, non-covered services, and some out-of-network expenses may not count. A low-premium plan may expose the household to a larger deductible or provider restrictions. Actual utilization is uncertain, and a one-number annual health expense assumption can disguise that uncertainty.

   **App scope:** Offer simple, transparent utilization scenarios such as lower, expected, and higher spending, with editable assumptions and a year-by-year cost band. For the first version, user-entered plan details and published benchmark assumptions are preferable to implying comprehensive plan selection or real-time claims prediction. Show premiums and out-of-pocket estimates separately and make the included / excluded cost categories visible.

5. **HSA-funded qualified medical spending**

   **What it is / best fit:** Existing HSA assets can be used for qualified medical expenses during working years and retirement. For retirement planning, HSA funds can help pay eligible out-of-pocket expenses and certain insurance premiums, but the permitted premium categories are limited.

   **Eligibility / spending rules:** Category 1 owns HSA eligibility and contribution modeling. Category 5 should track the user-entered HSA balance and planned qualified expenses. Qualified medical expenses can include COBRA premiums, health coverage premiums while the individual is receiving unemployment compensation, and Medicare Part A, Part B, Part C (Medicare Advantage), and Part D premiums for an individual who is age 65 or older. Medigap premiums generally are not qualified medical expenses. Certain qualified long-term-care premiums are subject to age-based annual limits, but detailed long-term-care planning belongs in Category 8.

   **Medicare interaction:** HSA contributions cannot be made for months in which an individual is enrolled in Medicare. If Part A enrollment is retroactive, it can create retroactive Medicare coverage and make contributions during those months excess contributions. The model must use the actual Medicare entitlement/enrollment effective date and not assume that HSA eligibility ends only on the day a Medicare card arrives. Users approaching 65 should verify the effective date with Medicare and their HSA administrator before making additional contributions.

   **Tax treatment / trade-offs:** Distributions for qualified medical expenses are generally tax-free. Before age 65, a nonqualified distribution is generally included in income and subject to an additional tax (C5-P20), unless an exception such as death or disability applies. After age 65, the additional tax generally no longer applies, but a nonqualified distribution remains taxable income. A person should not assume that every health-insurance premium is HSA-qualified.

   **App scope:** Include a qualified-expense classification reference and an HSA spending scenario that reduces the HSA balance when the user assigns expenses to it. Keep HSA contribution limits and eligibility calculations in Category 1. For ambiguous or unusually large expenses, link to IRS Publication 969 and recommend confirmation with a tax professional or HSA administrator. Do not determine whether a medical treatment is medically necessary or collect detailed health records.

6. **Medicare eligibility, enrollment, and employer-coverage coordination**

   **What it is / best fit:** Medicare eligibility is commonly tied to age 65, but the enrollment decision depends on employment status, the type of group coverage, disability-related eligibility, and the timing of other coverage. A user who continues working past 65 needs a distinct timeline from a person who retires at 64.

   **Eligibility / timing:** The Initial Enrollment Period for most people turning 65 covers months before, during and after the birthday month (C5-P02). People covered by a group health plan based on current employment (their own or a spouse's) may qualify for a Part B Special Enrollment Period. The standard period (C5-P03) runs after employment ends or the qualifying current-employment coverage ends, whichever occurs first under the applicable circumstances. If job-based coverage ends before employment ends, the coverage-loss date can start the period. Medicare.gov expressly warns that choosing COBRA or other non-Medicare coverage does not extend the period after work stops. Users should verify the correct path with Social Security / Medicare, including any forms proving active-employment coverage.

   **Employer-size coordination:** For age-based Medicare Secondary Payer rules, group health coverage based on current employment is generally primary to Medicare when the employer meets the size threshold (C5-P04); for smaller employers Medicare is generally primary. Different thresholds apply to certain disability cases. The model should ask about active employment and employer size rather than treating all employer plans as primary. Retiree coverage and COBRA are not the same as coverage based on current employment.

   **Potential benefit:** A deadline-aware enrollment plan can prevent a coverage gap and avoid Part B late-enrollment penalties. It can also surface when a person should enroll in Part B while still working because the employer plan is not primary.

   **Trade-offs / common mistakes:** Delaying Part B solely because a person has a health plan can be costly if the coverage is not based on current employment or the employer-size rules do not make it primary. COBRA is a common source of confusion because it may continue the same plan but does not extend the Part B Special Enrollment Period. HSA contributions also need to stop when Medicare entitlement begins, including any retroactive Part A period. People eligible for Medicare before age 65 due to disability or other statutory routes require separate rule handling.

   **App scope:** Build a per-person enrollment calendar and deadline alerts driven by date of birth, Medicare eligibility basis, employment and coverage end dates, employer size, active versus retiree status, and HSA status. Provide a clear “verify with Medicare / Social Security” flag where the inputs are incomplete or unusual. The product should not file an enrollment or represent that a user has been approved.

7. **Medicare coverage-path and prescription-drug planning**

   **What it is / best fit:** When Medicare-eligible, users generally compare Original Medicare (Parts A and B, often with a separate Part D drug plan and possibly Medigap) with Medicare Advantage (Part C). The appropriate comparison depends on the person's doctors, hospitals, prescriptions, travel, plan premiums, cost sharing, and preferences.

   **Comparison inputs:** Capture the user's preferred providers and facilities as optional self-entered checks, prescription needs at a high level, geographic service area, travel patterns, premium budget, and willingness to accept network limits or prior authorization. Compare Part A and B cost sharing, Part D premium and drug coverage, Medicare Advantage plan premium and covered-service out-of-pocket maximum, and any Medigap premium. Plan formularies, provider networks, and costs can change each year.

   **Potential benefit:** A structured comparison can help users understand the different trade-offs instead of treating “Medicare” as a single uniform policy. Original Medicare generally offers broad access to providers who accept Medicare but does not have a general annual out-of-pocket maximum for covered Part A/B services without supplemental coverage. Medicare Advantage plans typically use networks and may require referrals or prior authorization, but have an annual maximum for covered Part A/B services. Prescription-drug coverage may be included in many Medicare Advantage plans or purchased separately with Original Medicare.

   **Time-sensitive enrollment rules:** The one-time Medigap Open Enrollment Period (C5-P06) begins with the first month a person is both 65 or older and enrolled in Part B. During this period, federal protections generally provide access to Medigap policies sold in the state without medical underwriting. Later guaranteed-issue rights and underwriting rules depend on the situation and state law. For Part D, a person who goes longer than the allowed gap (C5-P05) after becoming eligible without Part D or other creditable prescription-drug coverage may face a late-enrollment penalty. Employer and retiree drug coverage should be confirmed as creditable and documented.

   **Trade-offs / common mistakes:** Original Medicare alone leaves exposure to cost sharing without a general Part A/B annual cap; Medigap and Part D add premiums. Medicare Advantage can have lower premiums or bundled benefits but may have provider-network limits, service-area restrictions, and prior authorization. Missing a Medigap or Part D window can have lasting consequences. Do not assume that a plan's marketing headline or premium is enough to compare coverage.

   **App scope:** Start with an educational comparison framework and user-supplied plan details. If published plan data is added later, label the source, geography, plan year, and retrieval date; do not imply that every provider, prescription, or service is covered. Direct final plan verification and enrollment to Medicare.gov or the plan. Avoid ranking specific insurers or recommending a plan based on personal health details in the initial release.

8. **Medicare IRMAA premium planning and income-change review**

   **What it is / best fit:** Higher-income Medicare beneficiaries pay income-related monthly adjustment amounts (IRMAA) in addition to standard Part B and Part D premiums. The determination generally uses tax-return information from an earlier year (C2-P20). A high-income year caused by wages, business income, capital gains, or Roth conversions can therefore affect Medicare premiums later.

   **Inputs / coordination:** Category 2 supplies tax-year-specific MAGI and filing status. Category 5 maps that income to the applicable Medicare premium-year thresholds and Part B / Part D amounts. Capture the Medicare premium year, tax-return year, filing status (including the special married-filing-separately rules), and any notice or updated SSA determination. Do not use ACA Marketplace MAGI as a substitute for Medicare IRMAA MAGI without checking the applicable definition.

   **Income-change review:** A retirement or work-stoppage event may reduce income relative to the tax return being used for IRMAA. Social Security allows a person to request a new determination after certain life-changing events, including work stoppage or reduction, using Form SSA-44 and supporting documentation. The app may flag a potentially relevant event and link to the official process; it should not promise approval or calculate the final SSA determination.

   **Potential benefit / trade-offs:** A multi-year timeline can reveal delayed premium effects of income decisions and show the possible value of checking whether a qualifying life-changing event applies. However, IRMAA brackets are threshold-based and can create step changes; a user should see the marginal income, tax, and premium consequences rather than be told to avoid a particular income action. Category 2 remains responsible for tax calculations and Category 5 for the premium-side estimate.

   **App scope:** Provide a basic effective-dated IRMAA estimate and show the tax-return year used for each premium year. Add a “review SSA-44 eligibility” reminder after a user-entered qualifying event. Treat appeal outcome and revised MAGI as user-confirmed inputs.

9. **Public coverage and Medicare cost-assistance screening**

   **What it is / best fit:** Users with lower income or limited resources may qualify for Medicaid before age 65, Medicaid after Medicare eligibility, a Medicare Savings Program, or Part D Extra Help. These programs can materially change the household's health-cost outlook.

   **Eligibility / inputs:** Rules vary by state, age, disability status, household composition, income, and—in some programs—assets. The app can collect state and broad household income/resource bands for an initial screening prompt. It should not attempt a nationwide, definitive eligibility ruling using a single federal threshold.

   **Potential benefit:** A simple screening prompt can help users who might otherwise omit public assistance from their retirement plan identify an official application path. It is especially relevant to lower-income FIRE households, people with disability-related eligibility, and people moving from Marketplace coverage to Medicare.

   **Trade-offs / common mistakes:** Medicaid eligibility and covered benefits vary by state and population. Medicare Savings Programs and Extra Help have their own eligibility and enrollment processes. A person can be eligible for both Medicare and Medicaid, but the resulting coverage and cost-sharing depend on the person's exact category. The product must not represent an estimate as an approval or encourage users to make asset transfers to qualify.

   **App scope:** Defer detailed calculations. Include educational prompts and official state/federal links, then direct the user to the state Medicaid agency, Medicare, or Social Security for an authoritative determination. Keep complex Medicaid planning, spend-down strategies, and asset-transfer advice out of scope.

## Trigger and timing classification

Base trigger types are defined once in the [strategy catalog index](../strategy_catalog_index.md#trigger-types). Each label below shows its base type in brackets.

Healthcare strategies require calendar, age, event, income, and coverage triggers. Do not rely on age alone.

- **Age-triggered:** [Age] Medicare initial enrollment at 65 for most people; disability-based Medicare eligibility may occur earlier; HSA contribution eligibility changes when Medicare entitlement begins; the Medigap Open Enrollment Period begins when the individual is both 65 or older and enrolled in Part B.
- **Employment / coverage-event-triggered:** [Event] retirement, termination, reduction in hours, spouse leaving work, employer plan termination, loss of dependent status, loss of other coverage, or a change from active employee to retiree coverage.
- **Election-window-triggered:** [Date / window] COBRA election and payment deadlines; Marketplace Open Enrollment; Marketplace Special Enrollment Periods; Medicare Part B Special Enrollment Period; Part D enrollment and creditable-coverage deadlines; Medigap enrollment protections.
- **Tax-year / income-triggered:** [Condition / threshold] Marketplace APTC estimates and tax-return reconciliation; annual federal poverty guidelines and applicable contribution percentages; annual plan premiums and deductibles; Medicare IRMAA lookback and thresholds.
- **Household-event-triggered:** [Event] marriage, divorce, birth/adoption, death of a covered household member, dependent aging out, spouse beginning or ending employment, and a change in tax-dependent status.
- **Continuous / scenario-triggered:** [Continuous] annual healthcare utilization, premiums, out-of-pocket expenses, employer contributions, HSA withdrawals, and changes in income assumptions.

A strategy may have more than one trigger. For example, leaving work at age 64 can trigger loss of employer coverage, a Marketplace Special Enrollment Period, an 8-month Part B enrollment clock if Medicare eligibility has already begun, and an HSA contribution stop date if Part A is retroactive.

## Key inputs and calculation scope

**Household and person-level information**
- Date of birth and Medicare eligibility basis for each person.
- Household and tax-family members, relationship, dependent status, and filing status.
- State, county or ZIP code, and planned residency changes. Marketplace premiums and plan availability are location-specific.
- Coverage source for each person: current employer, spouse's current employer, retiree plan, COBRA, Marketplace, Medicare, Medicaid, or other coverage.
- Dates on which employment ends, active coverage ends, continuation begins/ends, and replacement coverage begins.

**Employer and private coverage**
- Employer size where needed for Medicare Secondary Payer rules.
- Whether coverage is based on current employment or retiree status.
- Employee-only, employee-plus-spouse, and family premiums; employer subsidy; plan year.
- Whether an employer offer meets minimum value and the applicable affordability inputs.
- Deductible, copayments, coinsurance, out-of-pocket maximum, network, and prescription-drug assumptions.
- COBRA election notice date, election deadline, initial premium deadline, premium, and maximum continuation date.
- Spouse/dependent eligibility and any plan-specific restrictions.

**Marketplace and income**
- Expected annual household income and the relevant tax-year MAGI from Category 2.
- Household size and tax family, filing status, tax-dependent status, and relevant income adjustments/add-backs.
- Employer coverage offers and minimum-value / affordability information.
- Location, ages, coverage months, benchmark premium or a user-entered plan quote, and selected plan premium.
- APTC advance amount and whether the user intends to take all, some, or none in advance.
- Annual income scenarios for wages, self-employment, business sale, taxable interest/dividends, capital gains, Social Security, taxable retirement distributions, and Roth conversions, supplied by other categories.

**Healthcare spending and HSA**
- User-defined annual medical and prescription spending assumptions, utilization range, and known recurring costs.
- Plan deductible, copayment/coinsurance, and covered-service out-of-pocket maximum.
- HSA balance and planned qualified expenses; Category 1 supplies contribution and eligibility history.
- Medicare entitlement/enrollment effective date and any retroactive Part A period.
- Expense categories for HSA withdrawal classification, including limited qualifying premiums.

**Medicare**
- Part A and Part B effective dates, current or former employer coverage status, employer size, and employment end date.
- Medicare Advantage or Original Medicare assumptions; Medigap, Part D, and creditable drug coverage status.
- Part B and Part D premium year, IRMAA tax-return year, filing status, and income inputs from Category 2.
- Potential SSA-44 life-changing event, event date, current estimated income, and supporting documentation status.
- State and age details relevant to Medigap availability and public-assistance programs.

**Cross-category handoffs**

| Source category | Inputs supplied to Category 5 | Category 5 output / consumer |
|---|---|---|
| Category 1 — Accumulation | HSA eligibility/contribution history and current HSA balances | Qualified medical spending and HSA-funded healthcare cash-flow assumptions |
| Category 2 — Tax optimization | Tax filing status, household AGI/MAGI and tax-year income scenarios, taxable income events | ACA PTC estimate and Medicare IRMAA estimate; estimated tax-return reconciliation is passed back to Category 2 |
| Category 3 — Retirement timing | Work-exit date, active employment status, part-time income, spouse's work timeline, employer-benefit transition events | Coverage transition dates, premiums, enrollment windows, and household healthcare cost by year |
| Category 4 — Early retirement | Bridge years, cash-flow needs, and candidate withdrawal/conversion scenarios | Healthcare premiums, expected cost-sharing, subsidy assumptions, and Medicare transition costs |
| Category 6 — Social Security / guaranteed income | Benefit commencement dates and amounts where needed for household income context | Healthcare premium / subsidy scenarios that depend on relevant income, with tax treatment still owned by Category 2 |
| Category 7 — Withdrawal / portfolio | User-selected funding and withdrawal assumptions | Healthcare cost cash needs and income/MAGI effects; Category 5 does not select the withdrawal strategy |
| Category 8 — Risk / legacy | Long-term-care and survivor-planning context where appropriate | Medicare boundary notes and healthcare-cost assumptions; detailed LTC modeling remains in Category 8 |

## Proposed first-release prioritization

The following are working product priorities, not finalized engineering estimates or release commitments.

**Priority 1 — essential coverage timeline and retirement-cost estimates**
- Person-by-person healthcare coverage timeline with coverage source, effective dates, and transition gaps.
- Basic employer coverage / spouse coverage / COBRA / Marketplace comparison using user-entered plan premiums and cost-sharing.
- Marketplace PTC estimate using effective-dated rules, household size, location, filing status, and Category 2 MAGI inputs; clearly show uncertainty and tax reconciliation risk.
- Basic pre-Medicare healthcare cost projection, separating premiums from deductibles and out-of-pocket spending.
- Medicare eligibility, Initial Enrollment Period, Part B Special Enrollment Period, and COBRA deadline warnings.
- Basic Medicare premium and IRMAA estimate using annual CMS values and Category 2 income handoffs.
- HSA qualified-spending reference and simple HSA balance drawdown for qualified medical expenses; do not duplicate Category 1 contribution calculations.

**Priority 2 — deeper plan and assistance scenarios**
- More detailed user-entered comparison of Original Medicare + Medigap + Part D versus Medicare Advantage, including provider, prescription, network, and out-of-pocket assumptions.
- Enhanced IRMAA timeline and SSA-44 life-changing-event reminder workflow.
- More complete Cost-Sharing Reduction, Medicaid, Medicare Savings Program, and Part D Extra Help screening, with verified state rules and official application links.
- More detailed COBRA / state continuation coverage rules and plan-specific cost-sharing scenarios.

**Priority 3 — integrations and specialized state / plan detail**
- Verified Marketplace plan and premium data integration with clear locality, plan-year, and retrieval-date metadata.
- State-by-state continuation coverage, Medicaid, and Medigap guaranteed-issue rights.
- Automated plan-document extraction or benefit ingestion, with user verification of every extracted term.
- Enrollment transaction workflows or insurer-specific recommendations only after product scope, licensing, data agreements, and legal review. These are not required for a first release.

## Modeling boundaries and safety controls

- **Educational estimation, not eligibility adjudication:** the app may estimate potential eligibility and show relevant deadlines, but the Marketplace, insurer, employer plan administrator, Medicare, Social Security, and state Medicaid agency make authoritative eligibility and coverage determinations.
- **No medical advice:** do not diagnose, recommend treatment, or infer a person's medical condition. User-entered healthcare spending assumptions should be optional and support broad ranges without requiring diagnoses or medical records.
- **No insurer / plan endorsement:** compare user-entered or properly sourced plan terms and show trade-offs. Do not recommend a specific insurer or plan, guarantee provider access, or promise that a drug/service is covered. Networks, formularies, utilization management, and premiums can change.
- **No enrollment or brokerage activity in the initial product:** do not bind coverage, submit an application, choose a plan, or represent that the app is a licensed broker or benefits administrator.
- **Minimize sensitive data:** collect only the information needed for the chosen estimate. Prefer coarse utilization and cost assumptions over medical history, claims, or records. Healthcare and coverage data should receive appropriate privacy and security treatment.
- **Keep tax calculations separate:** Category 2 owns taxable income, AGI, Marketplace MAGI source calculation, Form 8962 reconciliation, capital gains, and tax effects. Category 5 must request the correct income measure for each program and should not silently substitute one MAGI definition for another.
- **Version every rule:** maintain effective-dated rule records for tax year, coverage year, premium year, jurisdiction, filing status, age, employer size, program, and plan type. Preserve both source publication date and last-verified date.
- **Use explicit assumptions and ranges:** show premiums, cost sharing, and expected utilization separately. Label missing or user-entered plan terms and do not present an annual health-cost estimate as a maximum liability unless it is actually constrained by the plan rules.
- **Respect category boundaries:** do not calculate HSA contribution eligibility in Category 5, optimize portfolio withdrawals, model long-term-care spend-down, or select Social Security/pension commencement.

## Rule concepts (United States)

The following rules illustrate why healthcare planning must use versioned data; they are not a complete benefit-rule specification. Values are in the Parameters table below.

| Topic | Verified planning implication | Category ownership / modeling note |
|---|---|---|
| Federal Marketplace Open Enrollment | Annual window with a deadline for January 1 coverage (C5-P15) | Category 5; state-based Marketplaces may use different dates |
| Marketplace Special Enrollment | Loss of qualifying job-based coverage generally opens a Special Enrollment Period before / after the loss (C5-P14); exhausting COBRA can qualify, while voluntarily ending COBRA early or failing to pay generally does not | Category 5; track actual coverage-loss and event dates |
| Employer affordability percentage | Annual percentage (C5-P16); apply the appropriate year and distinct tests for the employee and family members | Category 5 eligibility input; employer offer details must be verified |
| Premium tax credit income rules after 2025 | The general income ceiling returned for tax years after 2025 (C5-P18). The temporary limit on repayment of excess advance premium tax credits also expired (C5-P19) | Category 5 estimates the program credit; Category 2 owns Form 8962 and tax reconciliation |
| Marketplace applicable contribution percentage | IRS publishes an annual applicable-percentage table (C5-P17) | Store the full annual table as rule data; do not hard-code one percentage for every household |
| COBRA election and cost | The federal COBRA election window (C5-P11), initial premium due date (C5-P12) and maximum premium (C5-P13) are set by federal rules | DOL; employer/plan-specific notice and state continuation rules still matter |
| Medicare initial enrollment | Most people have an Initial Enrollment Period around age 65 (C5-P02) | Medicare; disability and other eligibility paths require separate logic |
| Medicare Part B Special Enrollment Period | For people covered through current employment (their own or spouse's), the standard Part B SEP (C5-P03) runs after work stops or the qualifying coverage ends, whichever happens first; COBRA does not extend it | Medicare; capture employment end and coverage end separately |
| Medicare Secondary Payer employer size | For age-based cases, current-employment group coverage is generally primary at employers above a size threshold (C5-P04); different thresholds apply to some disability cases | CMS; do not generalize to retiree or COBRA coverage |
| HSA and Medicare | HSA contributions cannot be made for months of Medicare enrollment; retroactive Part A entitlement can create excess contributions. Qualified HSA distributions may pay certain Medicare premiums after age 65, but generally not Medigap premiums | IRS Publication 969; Category 1 owns contribution eligibility, Category 5 owns spending / coverage effects |
| Part D creditable coverage | A gap (C5-P05) without Part D or other creditable prescription-drug coverage after eligibility can lead to a late-enrollment penalty | Medicare; annual employer/retiree creditable-coverage notice should be retained |
| Medigap initial protection | The federal Medigap Open Enrollment Period (C5-P06) begins when a person is 65 or older and enrolled in Part B | Medicare; later rights and underwriting rules can vary by situation and state |
| Medicare IRMAA lookback | Medicare premium determinations generally use tax information from an earlier year (C2-P20); a qualifying life-changing event such as work stoppage may support a request for a new determination using Form SSA-44 | SSA/CMS; Category 2 supplies MAGI, Category 5 calculates premium-side effects |
| Medicare Part B premium and IRMAA | Standard premium and deductible (C5-P07, C5-P08); IRMAA starts above filing-status thresholds (C5-P09) and rises in steps (C5-P10) | CMS annual fact sheet; use filing-status-specific brackets and annual data |
| Medicaid / Medicare cost support | Medicaid, Medicare Savings Programs, and Part D Extra Help have separate eligibility rules; Medicaid rules vary by state | Initial product should screen and refer, not determine eligibility nationwide |

## Parameters (United States)

Values as checked November 20, 2026. They are snapshots: reverify each value against its source before product use. Parameter IDs are permanent; other documents refer to them.

**Change risk:** *Annual* = indexed or reset each year. *Sunset YYYY* = ends by law after that year. *Pending* = legislation or a proposed rule may change it. *Stable* = set by law, not indexed.

| ID | Parameter | Value | Year | Source | Change risk |
|---|---|---|---|---|---|
| C5-P01 | Medicare eligibility age (most people) | 65; disability and other paths differ | 2026 | [Medicare.gov sign-up](https://www.medicare.gov/basics/get-started-with-medicare/sign-up/when-can-i-sign-up-for-medicare) | Stable |
| C5-P02 | Medicare Initial Enrollment Period | 7 months: the 3 months before the birthday month, the birthday month and the 3 months after | 2026 | [Medicare.gov sign-up](https://www.medicare.gov/basics/get-started-with-medicare/sign-up/when-can-i-sign-up-for-medicare) | Stable |
| C5-P03 | Part B Special Enrollment Period after current-employment coverage | Up to 8 months after the employment or the current-employment group health coverage ends, whichever happens first. COBRA and retiree coverage do not count as current-employment coverage and do not extend it | 2026 | [Medicare.gov sign-up](https://www.medicare.gov/basics/get-started-with-medicare/sign-up/when-can-i-sign-up-for-medicare); [Medicare.gov coverage start](https://www.medicare.gov/basics/get-started-with-medicare/sign-up/when-does-medicare-coverage-start) (opened December 2, 2026) | Stable |
| C5-P04 | Medicare Secondary Payer employer size (age-based cases) | Employer group coverage generally primary at 20 or more employees; other thresholds for some disability cases | 2026 | [CMS Medicare Secondary Payer](https://www.cms.gov/medicare/coordination-benefits-recovery/overview/secondary-payer) | Stable |
| C5-P05 | Part D creditable-coverage gap before a late-enrollment penalty | 63 or more consecutive days | 2026 | [Medicare.gov creditable coverage](https://www.medicare.gov/health-drug-plans/part-d/basics/creditable-coverage) | Stable |
| C5-P06 | Medigap Open Enrollment Period | 6 months, from the first month a person is 65 or older and enrolled in Part B | 2026 | [Medicare.gov Medigap](https://www.medicare.gov/basics/get-started-with-medicare/get-more-coverage/buying-a-medigap-policy) | Stable |
| C5-P07 | Part B standard monthly premium | $202.90 (2026); $209.40 (2027) | 2026, 2027 | [CMS 2026 fact sheet](https://www.cms.gov/newsroom/fact-sheets/2026-medicare-parts-b-premiums-deductibles); [CMS 2027 fact sheet](https://www.cms.gov/newsroom/fact-sheets/2027-medicare-parts-b-premiums-deductibles) | Annual |
| C5-P08 | Part B annual deductible | $283 (2026); $292 (2027) | 2026, 2027 | [CMS 2026 fact sheet](https://www.cms.gov/newsroom/fact-sheets/2026-medicare-parts-b-premiums-deductibles); [CMS 2027 fact sheet](https://www.cms.gov/newsroom/fact-sheets/2027-medicare-parts-b-premiums-deductibles) | Annual |
| C5-P09 | IRMAA starting MAGI thresholds (Part B) | Above $109,000 individual / $218,000 joint (2026); above $112,000 individual / $224,000 joint (2027) | 2026, 2027 | [CMS 2026 fact sheet](https://www.cms.gov/newsroom/fact-sheets/2026-medicare-parts-b-premiums-deductibles); [CMS 2027 fact sheet](https://www.cms.gov/newsroom/fact-sheets/2027-medicare-parts-b-premiums-deductibles) | Annual |
| C5-P10 | Full IRMAA bracket schedule (Part B and Part D, including married filing separately) | 2026, MAGI individual / joint → monthly Part B adjustment + Part D adjustment: ≤$109k / ≤$218k → $0 + $0; to $137k / $274k → $81.20 + $14.50; to $171k / $342k → $202.90 + $37.50; to $205k / $410k → $324.60 + $60.40; to <$500k / <$750k → $446.30 + $83.30; ≥$500k / ≥$750k → $487.00 + $91.00. MFS living with spouse: ≤$109k → $0 + $0; to <$391k → $446.30 + $83.30; ≥$391k → $487.00 + $91.00. 2027, same layout: ≤$112k / ≤$224k → $0 + $0; to $141k / $282k → $83.70 + $15.40; to $177k / $354k → $209.40 + $39.70; to $212k / $424k → $335.00 + $64.00; to <$500k / <$750k → $460.60 + $88.30; ≥$500k / ≥$750k → $502.40 + $96.40. MFS living with spouse: ≤$112k → $0 + $0; to <$388k → $460.60 + $88.30; ≥$388k → $502.40 + $96.40 | 2026, 2027 | [CMS 2026 fact sheet](https://www.cms.gov/newsroom/fact-sheets/2026-medicare-parts-b-premiums-deductibles); [CMS 2027 fact sheet](https://www.cms.gov/newsroom/fact-sheets/2027-medicare-parts-b-premiums-deductibles) | Annual |
| C5-P11 | COBRA election window | 60 days from the later of coverage loss or the election notice | 2026 | [DOL COBRA FAQs](https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/faqs/cobra-continuation-health-coverage-workers) | Stable |
| C5-P12 | COBRA initial premium due date | Within 45 days after election | 2026 | [DOL COBRA FAQs](https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/faqs/cobra-continuation-health-coverage-workers) | Stable |
| C5-P13 | COBRA maximum premium | 102% of the plan's total cost; higher during a disability extension | 2026 | [DOL COBRA worker's guide](https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/publications/workers-guide-health-benefits-cobra) | Stable |
| C5-P14 | Marketplace Special Enrollment Period for loss of job-based coverage | 60 days before or after the loss | 2026 | [HealthCare.gov SEP](https://www.healthcare.gov/coverage-outside-open-enrollment/special-enrollment-period/) | Stable |
| C5-P15 | Federal Marketplace Open Enrollment for 2027 coverage | November 1, 2026 – January 15, 2027; by December 15 for January 1 coverage; later enrollment generally starts February 1 | 2027 | [HealthCare.gov dates and deadlines](https://www.healthcare.gov/quick-guide/dates-and-deadlines/) | Annual |
| C5-P16 | Employer-coverage affordability percentage | 9.96% (2026); 10.22% (2027) | 2026, 2027 | [HealthCare.gov affordable coverage](https://www.healthcare.gov/glossary/affordable-coverage/) | Annual |
| C5-P17 | Marketplace applicable contribution percentage table | 2026, % FPL → initial–final %: below 133% → 2.10–2.10; 133% to <150% → 3.14–4.19; 150% to <200% → 4.19–6.60; 200% to <250% → 6.60–8.44; 250% to <300% → 8.44–9.96; 300% to 400% → 9.96–9.96. 2027: below 133% → 2.15–2.15; 133% to <150% → 3.23–4.30; 150% to <200% → 4.30–6.78; 200% to <250% → 6.78–8.66; 250% to <300% → 8.66–10.22; 300% to 400% → 10.22–10.22 | 2026, 2027 | [IRS Rev. Proc. 2025-25](https://www.irs.gov/pub/irs-drop/rp-25-25.pdf) §3.01; [IRS Rev. Proc. 2026-26](https://www.irs.gov/pub/irs-drop/rp-26-26.pdf) §3.01 | Annual |
| C5-P18 | Premium tax credit income ceiling | 400% of the federal poverty level, for tax years after 2025, subject to statutory exceptions. The temporary rule that removed the limit applied only to tax years 2021 to 2025 | 2026 onward | [26 U.S.C. 36B(c)(1)(A), (E)](https://www.law.cornell.edu/uscode/text/26/36B) (opened December 2, 2026); [IRS PTC Q&A](https://www.irs.gov/affordable-care-act/individuals-and-families/questions-and-answers-on-the-premium-tax-credit) (explanation) | Pending |
| C5-P19 | Repayment cap on excess advance premium tax credit | None for tax years after 2025: the limits were removed for tax years beginning after December 31, 2025 (IRS PTC Q&A, Q31, opened December 1, 2026) | 2026 onward | [P.L. 119-21 §71305](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) ("Eliminating limitation on recapture of advance payment of premium tax credit"; amends 26 U.S.C. 36B(f)(2)); [IRS PTC Q&A](https://www.irs.gov/affordable-care-act/individuals-and-families/questions-and-answers-on-the-premium-tax-credit) (explanation) | Stable |
| C5-P20 | HSA additional tax on nonqualified distributions | 20% before age 65; none from age 65 (the distribution is still taxable income) | 2026 | [IRS Pub 969](https://www.irs.gov/publications/p969) | Stable |
| C5-P21 | Federal poverty guidelines (48 contiguous states and DC), by premium-tax-credit coverage year | 2026 coverage (2025 guidelines): $15,650 for 1 person; $21,150 for 2; $5,500 for each added person. 2027 coverage (2026 guidelines): $15,960 for 1; $21,640 for 2; $5,680 for each added person | 2026, 2027 coverage | [HHS ASPE 2025 guidelines](https://aspe.hhs.gov/sites/default/files/documents/dd73d4f00d8a819d10b2fdb70d254f7b/detailed-guidelines-2025.pdf); [90 FR 5917](https://www.govinfo.gov/content/pkg/FR-2025-01-17/html/2025-01377.htm); [91 FR 1797](https://www.govinfo.gov/content/pkg/FR-2026-01-15/html/2026-00755.htm); year rule: [26 CFR 1.36B-1(h)](https://www.law.cornell.edu/cfr/text/26/1.36B-1) | Annual |
| C5-P22 | Medicare Part A / B start month at 65 (Initial Enrollment Period) | Coverage starts on the first of a month. Part B (and premium Part A): sign-up before the month of the 65th birthday → that month; sign-up in that month or the 3 months after → the next month. Premium-free Part A starts the month the person turns 65; birthday on the 1st → the month before | 2026 | [Medicare.gov, When does Medicare coverage start?](https://www.medicare.gov/basics/get-started-with-medicare/sign-up/when-does-medicare-coverage-start) | Stable |
| C5-P23 | Research reference: Medicare cost growth (2026 Medicare Trustees Report, intermediate) | Per capita SMI (Part B + Part D) expenditures: 6.3% a year, 2026–2035; 4.8% a year, 2036–2050 (Table II.F2). Total Part B costs: 8.5% a year, 2026–2030 (Table II.A2). No Part B-only per-enrollee 10-year rate is stated | 2026 report (transmittal June 9, 2026) | [2026 Medicare Trustees Report](https://www.cms.gov/oact/tr/2026) (opened December 1, 2026) | Annual |
| C5-P24 | Research reference: national health spending growth (CMS NHE Projections 2025–34) | Total national health expenditures 5.4% a year, 2025–2034; private health insurance and Medicaid 5.0% a year; Medicare 7.7% a year (totals, not per person; no per-enrollee average stated) | 2025–2034 projections (CMS page last modified June 24, 2026) | [CMS NHE Projections forecast summary](https://www.cms.gov/files/document/nhe-projections-forecast-summary.pdf) (opened December 1, 2026) | Annual |

### Concept notes for these parameters

- "Age 65" and "pre-65" stay in the prose as names of the Medicare milestone (C5-P01).
- Premium tax credit (C5-P17, C5-P18, C5-P21): within a band, the applicable percentage increases linearly from the initial to the final percentage. The credit uses the poverty guidelines in effect on the first day of the open enrollment period before the coverage year (26 CFR 1.36B-1(h)), so each coverage year uses the guidelines published in the prior year (C5-P21; verified November 30, 2026). Alaska and Hawaii have separate guidelines; if a household's members live in states with different guidelines, the higher one applies. The tax return (Form 8962) uses whole percentages of the poverty line (digits after the decimal point dropped), a 4-decimal applicable figure, and a required contribution rounded to the nearest whole dollar; the engine uses the same method (A2 in the calculation reference cases). Family size and household income use the whole tax family, but the benchmark premium covers only the coverage family. A person eligible for Medicare for the full month is not in the coverage family, even if not enrolled ([26 CFR 1.36B-3](https://www.law.cornell.edu/cfr/text/26/1.36B-3); [26 CFR 1.36B-2(c)(2)](https://www.law.cornell.edu/cfr/text/26/1.36B-2); verified November 30, 2026). The engine ends that person's credit months at their first full month of Medicare eligibility and warns if they keep the Marketplace plan. Worked examples are in [calculation reference cases](../../planning/calculation_reference_cases.md).
- C5-P09 replaces C2-P19. Category 2 supplies modeled MAGI. The IRMAA income lookback is [C2-P20](category_02_tax_optimization.md#parameters-united-states); a qualifying life-changing event, such as work stoppage, may support a new determination using Form SSA-44.
- Store the full IRMAA schedule (C5-P10) from the CMS source. Do not implement only the starting thresholds (C5-P09).
- Store the full applicable-percentage table (C5-P17) as rule data. Do not hard-code one percentage for every household.
- Premium tax credit sources (C5-P18, C5-P19): the statute is the authority. The IRS Q&A is a plain-English explanation; it says the IRS will not rely on it to resolve a case because it is not published in the Internal Revenue Bulletin. C5-P18 stays Pending because Congress debated restoring the enhanced credit in 2026; no law that changes it was found in the sources opened. C5-P19 is Stable: P.L. 119-21 removed the repayment limit for tax years beginning after December 31, 2025, with no end date.
- Apply the affordability percentage (C5-P16) for the correct year, with distinct tests for the employee and family members.
- State-based Marketplaces may use different enrollment dates (C5-P15). State continuation rules can differ from federal COBRA (C5-P11 to C5-P13).
- Medicaid, Medicare Savings Programs and Part D Extra Help have separate eligibility rules; Medicaid rules vary by state. The initial product should screen and refer, not determine eligibility nationwide.

**Sources consulted for Category 5 (checked November 20, 2026):**

- U.S. Department of Labor, Employee Benefits Security Administration, *FAQs on COBRA Continuation Health Coverage for Workers*: https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/faqs/cobra-continuation-health-coverage-workers
- U.S. Department of Labor, *A Worker’s Guide to Health Benefits Under COBRA* (including maximum premium): https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/publications/workers-guide-health-benefits-cobra
- HealthCare.gov, *Dates and Deadlines* (Open Enrollment; checked November 24, 2026): https://www.healthcare.gov/quick-guide/dates-and-deadlines/
- HealthCare.gov, *Affordable Coverage* (employer affordability percentage; checked November 24, 2026): https://www.healthcare.gov/glossary/affordable-coverage/
- HealthCare.gov, *Health Coverage for Retirees*: https://www.healthcare.gov/retirees/
- HealthCare.gov, *Special Enrollment Period*: https://www.healthcare.gov/coverage-outside-open-enrollment/special-enrollment-period/
- HealthCare.gov, *Modified Adjusted Gross Income (MAGI)*: https://www.healthcare.gov/glossary/modified-adjusted-gross-income-magi/
- Internal Revenue Service, *Questions and Answers on the Premium Tax Credit*: https://www.irs.gov/affordable-care-act/individuals-and-families/questions-and-answers-on-the-premium-tax-credit
- 26 U.S.C. 36B (premium tax credit; 400% limit in (c)(1)(A), temporary 2021–2025 rule in (c)(1)(E); Cornell LII copy, opened December 2, 2026): https://www.law.cornell.edu/uscode/text/26/36B
- Public Law 119-21, §71305 (eliminating the limitation on recapture of advance premium tax credit; table of contents read December 2, 2026, operative text not read word for word): https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm
- Internal Revenue Service, Revenue Procedure 2026-26 (2027 applicable-percentage table, §3.01; opened December 2, 2026): https://www.irs.gov/pub/irs-drop/rp-26-26.pdf
- Internal Revenue Service, *Publication 969 — Health Savings Accounts and Other Tax-Favored Health Plans*: https://www.irs.gov/publications/p969
- Medicare.gov, *When Can I Sign Up for Medicare?*: https://www.medicare.gov/basics/get-started-with-medicare/sign-up/when-can-i-sign-up-for-medicare
- Medicare.gov, *When Does Medicare Coverage Start?* (Part B Special Enrollment Period end, "whichever happens first"; COBRA; opened December 2, 2026): https://www.medicare.gov/basics/get-started-with-medicare/sign-up/when-does-medicare-coverage-start
- Medicare.gov, *Compare Original Medicare and Medicare Advantage*: https://www.medicare.gov/basics/get-started-with-medicare/get-more-coverage/your-coverage-options/compare-original-medicare-medicare-advantage
- Medicare.gov, *Buying a Medigap Policy*: https://www.medicare.gov/basics/get-started-with-medicare/get-more-coverage/buying-a-medigap-policy
- Medicare.gov, *Creditable Prescription Drug Coverage*: https://www.medicare.gov/health-drug-plans/part-d/basics/creditable-coverage
- Centers for Medicare & Medicaid Services, *Medicare Secondary Payer*: https://www.cms.gov/medicare/coordination-benefits-recovery/overview/secondary-payer
- Centers for Medicare & Medicaid Services, *2027 Medicare Parts A & B Premiums and Deductibles* (November 17, 2026): https://www.cms.gov/newsroom/fact-sheets/2027-medicare-parts-b-premiums-deductibles
- Social Security Administration, *Medicare Income-Related Monthly Adjustment Amount (IRMAA)* and life-changing-event requests: https://www.ssa.gov/medicare/lower-irmaa
- Medicare.gov, *Medicare Savings Programs*: https://www.medicare.gov/basics/costs/help/medicare-savings-programs

## Category 5 conclusions

- Keep all 9 strategies in the broad catalog. The category should treat healthcare coverage as a year-by-year household planning dependency, not a single retirement-age checkbox.
- Make coverage status person-specific. Each household member can have a different employer, Marketplace, Medicaid, or Medicare path and a different enrollment deadline.
- Treat the pre-Medicare coverage gap as a first-class retirement-planning cost. For FIRE users, coverage may be needed for many years; for conventional retirees, even a one-year gap can be material.
- Make ACA estimates responsive to Category 2's program-specific MAGI inputs. Wages, taxable interest/dividends, capital gains, retirement distributions, and Roth conversions can change projected credits. Show the potential repayment risk when advance credits are reconciled.
- Separate COBRA from active-employment coverage in the Medicare deadline model. A COBRA election should never silently pause or reset the Part B Special Enrollment Period.
- Separate HSA contributions from HSA spending. Category 1 handles contribution limits and eligibility; Category 5 handles qualified healthcare spending and the Medicare transition, including retroactive Part A risk.
- Treat Medicare as a set of enrollment and coverage decisions: Part A, Part B, Part D, Original Medicare, Medicare Advantage, Medigap, employer coordination, and IRMAA have distinct rules and deadlines.
- Use annually versioned Marketplace and Medicare rules, and state-specific data only where the product can verify it. Preserve the rule year, source, effective date, and last-verification date.
- First-release scope should emphasize coverage continuity, coverage-gap cost estimates, basic Marketplace credit estimates, HSA qualified spending, and Medicare deadline / premium awareness. Defer full plan recommendations, automated enrollment, and comprehensive state assistance determinations.
- Keep public coverage assistance in the catalog, but begin with educational screening and referral rather than complex nationwide eligibility calculations.
- Do not model long-term-care financing as a Medicare benefit. Cross-link it to Category 8 and state the boundary in the healthcare planning experience.
