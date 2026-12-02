# Category 8 — Risk, protection, and legacy

> Working-pass research prepared November 20, 2026. The federal rules and source examples below are U.S. snapshots checked on the stated date. Insurance contracts, estate documents, probate, Medicaid eligibility, property rights, and many inheritance rules depend on state law and individual circumstances. Reverify primary sources and obtain qualified legal, tax, insurance, and care-planning advice before product use.

**Status:** Working pass complete.

> **Decision status (November 23, 2026):** This research predates the recorded product decisions. Where they conflict, the decisions in [`decisions_and_hypotheses.md`](../../planning/decisions_and_hypotheses.md) govern. Most relevant here: **D13** (first-death / survivor projections, modeled longevity scenarios and care-cost shocks deferred to a later release; at most a lightweight educational readiness / beneficiary checklist), **D14** (no account credentials, full account numbers or beneficiary tax identifiers), **D15** (no legal drafting, insurance recommendations, beneficiary changes or Medicaid determinations) and **D19** (when specialist legal review is required). The notes to revisit the priorities after scope, household model and legal boundaries are decided are closed by D2, D3 and D15. The taxonomy duplicate review was done in the cross-category synthesis (§2). The Priority 1 first-death scenario and the conclusion making it a core capability are superseded by D13 for the initial release. The Priority 1/2/3 lists below are pre-decision working recommendations; the current candidate launch boundary for this category is in [cross-category synthesis §5.2](../../planning/cross_category_synthesis.md#52-candidate-first-release-capability-boundary).

**Objective:** Help users identify major risks to retirement security and household continuity, model the financial consequences of longevity, care needs, incapacity, and loss of a household member, and organize protection and legacy-planning decisions. The category should make the consequences of a major life event visible on the household's year-stepped timelines, including changes in income, spending, care costs, liquidity, control of assets, and intended transfers. It should support informed preparation and scenario comparison without drafting legal documents, determining legal eligibility, underwriting insurance, or recommending a specific insurance or estate-planning product.

**Audience fit:**
- **Conventional pre-retirees:** people reviewing life insurance, disability protection, long-term-care exposure, beneficiary designations, and estate documents before leaving work.
- **FIRE planners:** households relying on accumulated assets for a long period and needing to test longevity, care-cost, survivor, and financial-continuity risks.
- **Couples and families:** people with dependents, different ages, different retirement dates, unequal income or assets, and exposure to a first-death or incapacity event.
- **Single retirees:** people who may not have a spouse available to act as caregiver, fiduciary, executor, or emergency contact.
- **Homeowners and asset owners:** people whose home, business, investments, or other property may need protection, management, or transfer.
- **Family caregivers and intended beneficiaries:** people who need to understand potential care responsibilities, fiduciary roles, and the practical steps that may follow a death or incapacity.
- **Analytical DIY users:** people who want to see how alternative care, survivor, insurance, and legacy assumptions change a household's projected financial position.

## Category boundary — what belongs here and what does not

Category 8 owns **risk exposure, protection-gap analysis, care-needs and longevity assumptions, incapacity / household-continuity preparation, survivor balance-sheet scenarios, and estate / beneficiary planning**. It establishes the event assumptions and identifies the protection or transfer choices a household may want to investigate. Other categories calculate the tax, benefit, healthcare, and portfolio consequences.

- **Social Security survivor eligibility and benefit amounts, pension survivor elections / payment amounts, and annuity survivor contract payments** belong in Category 6. Category 8 defines the household event and consumes the selected survivor cash flows from Category 6; it must not recreate statutory benefit or plan-specific contract calculations.
- **Portfolio balances, gross withdrawals, asset allocation, withdrawal sequencing, and portfolio sustainability** belong in Category 7. Category 8 supplies longevity horizons, care-cost shocks, survivor spending assumptions, insurance proceeds, and legacy goals; Category 7 projects how portfolio assets respond.
- **Federal / state income tax, taxable retirement distributions, inherited-account tax calculations, capital gains, estate / gift / generation-skipping transfer tax calculations, and tax-return filing** belong in Category 2. Category 8 identifies the transfer, ownership, and beneficiary scenario and passes the relevant facts to Category 2. Category 2 remains the tax calculation owner.
- **Healthcare coverage, Medicare benefits, medical premiums, and ordinary medical cost-sharing** belong in Category 5. Category 8 owns long-term services and supports (LTSS) planning, custodial care exposure, and care-funding assumptions, while recognizing that Category 5 handles covered acute / skilled care and Medicare details.
- **Work-exit timing, earned income, and employment transitions** belong in Category 3. Category 8 may model a disability or death event's impact on household resources, but consumes wage and work timelines from Category 3.
- **Early access to retirement assets and account-specific distribution access restrictions** belong in Category 4. Category 8 may flag that a survivor or beneficiary needs to investigate an account distribution or legal access issue, but does not decide eligibility.
- **Gross RMD and inherited retirement-account distribution schedule mechanics** are owned by Category 7 where supported; Category 2 calculates taxable distributions. Category 8 owns the beneficiary designation / inheritance context and flags the need to identify the applicable beneficiary class and account terms.
- **Charitable contribution deductions and income-tax treatment of gifts** belong in Category 2. Category 8 captures charitable intent, intended recipient, and the assets the household may want to transfer.
- **Home sale, downsizing, relocation, and retirement transition choices** belong primarily in Category 3. Category 8 may model a care-related or survivor-related housing need as an event and pass the selected housing scenario to Category 3 / Category 7.

Important distinctions:

- **Longevity is not a prediction.** Use user-selected planning ages and alternative horizons. Do not present an individual's lifespan or a survival probability as known.
- **Medicare coverage is not long-term-care coverage.** Medicare generally does not pay for ongoing custodial care; limited skilled nursing coverage is a different benefit with separate conditions.
- **Medicaid is not a universal retirement asset-protection program.** LTSS eligibility, covered services, financial rules, spousal protections, liens, estate recovery, and procedures require state-specific review. Do not recommend transfers or trusts as a shortcut to qualification.
- **An insurance face amount is not the same as an adequate protection plan.** Coverage needs depend on household cash flows, existing assets, debts, dependents, survivor income, policy terms, and the time period the risk exists.
- **A beneficiary form can control who receives an asset.** A will does not automatically override a retirement-plan or insurance beneficiary designation, and jointly owned or transfer-on-death assets may pass outside probate under applicable law.
- **A financial power of attorney and a healthcare proxy are different authorities.** A trusted contact generally is not authorized to transact or control an account solely by being named as a trusted contact.
- **A revocable living trust is not a universal substitute for a will or a general asset-protection / Medicaid-planning device.** Funding, title, state law, incapacity provisions, tax consequences, and beneficiary coordination must be reviewed by counsel.

## Strategy inventory

Retain the following 10 strategies in the broad catalog. This is catalog coverage, not a commitment to implement every calculation, legal workflow, or insurance comparison in the first release.

| # | Strategy | What it addresses | Primary audience / fit |
|---|---|---|---|
| 1 | Longevity and extended-horizon planning | Testing alternative planning ages and the effect of one or more household members living longer than the baseline assumption | Both; especially couples and FIRE households |
| 2 | Long-term-care needs and cost-shock planning | Modeling possible care settings, duration, paid care, family caregiving, and the effect of care costs on household assets | Both; especially older households and people with limited family-care support |
| 3 | Long-term-care insurance and hybrid coverage review | Comparing user-provided traditional LTC policy or linked-benefit life / annuity terms with self-funding assumptions | Households considering or already holding LTC coverage |
| 4 | Life, disability, and personal-risk protection gap review | Reviewing whether household income, dependents, debt, and assets are exposed to premature death, disability, or major liability events | Working households, dependents, homeowners, and business owners |
| 5 | Survivor household and first-death resilience planning | Modeling a death event, changed survivor household spending, income, liquidity, insurance proceeds, and the portfolio funding gap | Couples and families; particularly households with unequal earnings or assets |
| 6 | Incapacity, financial continuity, and caregiver readiness | Organizing decision-maker roles, access / continuity information, caregiving assumptions, and financial-exploitation safeguards | Both; especially single retirees and older households |
| 7 | Estate-planning and advance-directive readiness | Tracking whether core legal and healthcare documents exist, are current, and identify willing decision-makers | Both; households with assets, dependents, or complex family circumstances |
| 8 | Beneficiary designation, ownership, and transfer coordination | Reviewing primary / contingent beneficiaries, account titling, transfer-on-death arrangements, and coordination with wills / trusts | Both; especially users with retirement accounts, insurance, and jointly owned property |
| 9 | Estate, lifetime-gift, and legacy-transfer planning | Capturing intended recipients, charitable bequests, lifetime gifts, and potential federal / state transfer-tax review needs | Households with substantial assets, family-business interests, or specific legacy goals |
| 10 | Inheritance, estate administration, and beneficiary readiness | Preparing for executor / trustee responsibilities, inherited assets, retirement-account deadlines, documentation, and post-death financial tasks | Both; people who may administer or inherit an estate |

## Strategy notes and modeling implications

1. **Longevity and extended-horizon planning**

   **What it is / best fit:** A retirement plan should be tested for the possibility that one or more household members live materially longer than the baseline planning age. Couples can have different longevity horizons; a surviving spouse or partner may face a long period with a changed income and spending profile. This strategy establishes the horizon used by the portfolio and income models rather than estimating an individual's exact lifespan.

   **Inputs:** Dates of birth, household members, user-selected planning ages, alternative horizon scenarios, retirement dates, survivor status, and any user-selected legacy objective. Do not require health diagnoses or medical records to create a useful baseline.

   **Potential benefit:** Users can see how a 30-, 35-, 40-, or longer-year plan changes as assumptions shift, and identify years when portfolio depletion, guaranteed-income coverage, or survivor needs become more sensitive.

   **Trade-offs / common mistakes:** A long horizon can materially increase the resources a plan appears to require, while a short horizon can understate risk. A deterministic planning age is not an actuarial prediction. Category 6 models lifetime benefits and annuity cash flows; Category 7 models portfolio sustainability at the selected horizon.

   **App scope:** Offer transparent baseline / shorter / longer horizon scenarios and allow different end ages for household members. Keep the age assumptions visible on each timeline. Defer individualized mortality estimates or health-based lifespan prediction.

2. **Long-term-care needs and cost-shock planning**

   **What it is / best fit:** Long-term services and supports may include assistance with activities of daily living, supervision for cognitive impairment, home care, adult day services, assisted living, and nursing-facility care. The plan should show that care can occur at home, in a community setting, or in a facility, and that care needs and funding sources can change over time.

   **Inputs:** User-selected care-start age / year, type and intensity of care, location, estimated monthly cost, expected duration, inflation assumption, public or private funding assumptions, family-caregiver availability, and whether the care need applies to one or more household members. Capture a range rather than asking for diagnoses.

   **Potential benefit:** A care-cost event can expose the effect of an extended period of paid support on retirement assets, survivor liquidity, housing choices, and intended bequests. It can also help users compare a home-care preference with facility-based alternatives.

   **Trade-offs / common mistakes:** Care costs vary significantly by geography, service intensity, provider, and setting. Family caregiving can reduce paid costs but may reduce another household member's work income and increase stress. Do not assume Medicare or Medigap will fund ongoing custodial care. Medicare coverage for limited skilled nursing services is not the same as long-term custodial coverage.

   **App scope:** Start with user-entered ranges or verified location-level cost assumptions clearly dated and sourced. Show paid-care costs, assumed family-care support, duration, and inflation separately. Pass ordinary covered medical / Medicare assumptions to Category 5 and portfolio consequences to Category 7.

3. **Long-term-care insurance and hybrid coverage review**

   **What it is / best fit:** Traditional long-term-care insurance may reimburse or pay for specified eligible care after policy conditions are met. Some life insurance and annuity contracts include accelerated death benefits or riders that can provide a pool of funds for qualifying long-term-care expenses. These linked-benefit contracts are not interchangeable with traditional LTC insurance.

   **Eligibility / inputs:** Capture policy / quote date, insurer, insured person, premium, payment schedule, benefit amount (daily / monthly), total benefit pool or benefit period, elimination period, inflation protection, covered care settings, claims triggers, nonforfeiture features, shared-care options, exclusions, premium-adjustment provisions, and any cash / death benefit consequences. Use the actual contract and insurer illustration rather than a generic product label.

   **Potential benefit:** A policy may transfer some of the financial risk of eligible care and preserve other assets for a spouse or legacy goal. Hybrid coverage may combine a death benefit with access to qualifying care benefits, subject to its contract terms and costs.

   **Trade-offs / common mistakes:** Premiums may change where the policy permits increases; coverage may have limits, exclusions, elimination periods, benefit caps, and eligibility triggers. A linked-benefit policy can consume or reduce the death benefit and may have surrender / liquidity consequences. A policy's illustrated benefit is not the same as a guaranteed claim payment in every circumstance. Insurer financial strength and claims-paying ability matter.

   **App scope:** Provide a neutral term comparison using user-entered contract data and the NAIC shopper's guide. Do not recommend a carrier, policy, rider, premium, or purchase. Do not assume a claim trigger is satisfied; show the policy's definition and refer to the insurer / qualified insurance professional.

4. **Life, disability, and personal-risk protection gap review**

   **What it is / best fit:** Death or disability before or during retirement can reduce household income, change care needs, and create immediate liquidity requirements. Life insurance may replace income or fund obligations for dependents. Disability coverage may replace part of earned income during working years. Personal liability coverage, including an umbrella policy, may protect against certain large claims subject to exclusions and limits.

   **Inputs:** Household members and dependents, wages and expected work end dates from Category 3, survivor income from Category 6, current assets from Categories 1 / 7, liabilities, education or dependent-care commitments, existing policy face amounts, benefit periods, waiting periods, premiums, exclusions, and policy end dates.

   **Potential benefit:** A simple protection-gap screen can show whether current liquid assets, survivor income, and user-entered coverage might be materially below a selected household obligation or income-replacement target.

   **Trade-offs / common mistakes:** Life insurance needs often decline as dependents become self-supporting and assets grow, but they do not necessarily reach zero at retirement. Disability protection is most relevant while earned income remains important. Policy terms, underwriting, exclusions, renewability, inflation, and insurer strength can change actual protection. An illustrative gap is not an insurance recommendation.

   **App scope:** Offer an educational needs worksheet and scenario calculation based on user-entered inputs. Do not quote, sell, rank, or recommend insurance products. Do not infer eligibility or premiums from age, occupation, or health.

5. **Survivor household and first-death resilience planning**

   **What it is / best fit:** The death of one household member can reduce wages, Social Security, pension or annuity payments, and can change taxes, healthcare coverage, spending, housing, debt responsibility, and account access. The survivor may need to manage assets while grieving and may face deadlines for benefit claims, plan elections, estate administration, or tax filings.

   **Inputs:** User-selected first-death year / age for scenario testing; current household income and expenses; insurance proceeds; debt; ownership and account titling; survivor spending changes; dependent needs; housing assumptions; and survivor cash flows supplied by Category 6.

   **Potential benefit:** A household can test whether a survivor could continue the preferred housing and spending plan, cover immediate expenses, and maintain essential financial security. It can identify reliance on a benefit or asset that may not continue in the same form after the first death.

   **Trade-offs / common mistakes:** Do not assume that household spending falls by half when one person dies. Some costs are shared, others remain, and some increase. Filing status and tax treatment can change; Category 2 owns the tax calculation. Social Security survivor eligibility and pension / annuity survivor payment terms are not generic percentages; Category 6 owns those calculations. A survivor's health coverage and Medicare premiums are Category 5 inputs.

   **App scope:** Allow a first-death scenario to fork a timeline and change household membership, spending, income, coverage, insurance proceeds, and asset ownership. Category 6 supplies benefit amounts, Category 5 supplies healthcare effects, Category 2 supplies taxes, and Category 7 recalculates withdrawals / portfolio outcomes. Include a short-term liquidity checklist, but do not provide legal advice on marital property, probate, or inheritance rights.

6. **Incapacity, financial continuity, and caregiver readiness**

   **What it is / best fit:** A person may be alive but unable to manage finances or make healthcare decisions. Planning can identify a financial agent, healthcare agent, trustee, successor fiduciary, trusted contact, and family / professional contacts before a crisis. A caregiver may also need information on recurring bills, insurance policies, pension and benefit sources, account locations, and professional contacts.

   **Inputs:** Names / roles of intended decision-makers (preferably stored in a user's private document vault rather than in a broad financial model), whether a durable financial power of attorney or trust is in place, healthcare proxy / advance directive status, successor roles, emergency contacts, trusted contacts, and whether key records can be located. Avoid collecting sensitive identity numbers or account credentials.

   **Potential benefit:** A continuity checklist can reduce the chance that bills, claims, or essential decisions are delayed when a person loses capacity. It can make explicit that a trusted contact, financial agent, trustee, guardian, and healthcare proxy have different authorities.

   **Trade-offs / common mistakes:** A document's validity and scope depend on state law and how it was executed. Financial institutions may have their own review procedures. A trusted contact is not automatically an agent with legal authority to transact. Family members should not assume they can access accounts or make decisions without the required authority.

   **App scope:** Provide a private checklist, role directory, and review dates; link to CFPB and state resources. Do not draft powers of attorney, determine capacity, appoint guardians, or collect signed legal documents unless a separately designed secure document-management capability is approved.

7. **Estate-planning and advance-directive readiness**

   **What it is / best fit:** An estate plan commonly coordinates a will, potentially a revocable trust, financial power of attorney, healthcare power of attorney / proxy, advance directive or living will, and other state-specific documents. These instruments address different questions: who manages assets, who receives property, who makes healthcare decisions, and what happens to dependents or property that does not pass by beneficiary form.

   **Inputs:** State of domicile, marital / household status, minor or dependent children, intended executor / trustee / agents, whether documents exist, date last reviewed, major life changes since execution, and whether owned assets have been titled consistently with the plan.

   **Potential benefit:** A readiness review can surface missing or stale documents and encourage review after marriage, divorce, birth, relocation, death, major asset change, or a change in intended fiduciaries.

   **Trade-offs / common mistakes:** A will generally does not control every asset that passes by contract or operation of law. A trust generally must be properly funded and coordinated with beneficiary designations. State execution requirements, community-property rules, elective-share rights, guardianship law, and probate procedures vary. An advance directive is not the same as a last will and testament.

   **App scope:** Offer a document inventory and review checklist, not legal forms or automated document generation. Refer users to a licensed estate-planning attorney for drafting, execution, interpretation, and complex family / asset circumstances. Medicare's advance-care-planning resource and MedlinePlus explain the role of advance directives but do not replace state legal advice.

8. **Beneficiary designation, ownership, and transfer coordination**

   **What it is / best fit:** Retirement plans, IRAs, life insurance, annuities, bank accounts, brokerage accounts, real estate, business interests, and jointly owned property may pass under different beneficiary, title, contract, or state-law rules. Primary and contingent beneficiaries should be reviewed after major family or asset changes.

   **Inputs:** Asset type, legal owner, account / policy institution, primary and contingent beneficiaries, percentage allocations, date last confirmed, applicable plan / contract restrictions, trust status, joint ownership form, and relevant spousal-consent or community-property facts. Do not store Social Security numbers or full account credentials in a general planning profile.

   **Potential benefit:** A coordinated inventory can reveal blank, outdated, conflicting, or unintended designations and help users ask the plan administrator, insurer, bank, broker, and attorney the right questions.

   **Trade-offs / common mistakes:** A beneficiary form may control retirement-plan or insurance proceeds even when a will says something different. Some plans require spousal consent for a nonspouse beneficiary. A trust named as beneficiary can create tax, administration, and distribution consequences. Naming a minor directly can create legal and custodial complications. Joint title, POD / TOD registrations, and community-property rules vary by state.

   **App scope:** Use a checklist and status tracking only. Do not change beneficiary forms, make title recommendations, infer the legal owner, or declare that a document controls without review of governing plan terms and state law. Link to the actual institution's beneficiary process.

9. **Estate, lifetime-gift, and legacy-transfer planning**

   **What it is / best fit:** Households may want to transfer assets during life, provide for family, make charitable bequests, preserve a family business, or manage potential estate, gift, and generation-skipping transfer tax exposure. The planning objective may be family support, simplicity, charitable impact, control, or tax efficiency; these goals are not interchangeable.

   **Inputs:** Approximate asset values and ownership, life insurance death benefits, prior taxable gifts, intended recipients, charitable goals, state domicile / property locations, business interests, and whether a spouse may have an unused exclusion amount. Values should be estimates and need not require account numbers.

   **Potential benefit:** A high-level balance-sheet and legacy view can help users identify when a qualified estate attorney and tax professional should review lifetime gifts, trusts, charitable transfers, business succession, or portability.

   **Trade-offs / common mistakes:** Gift and estate-tax rules change and interact with income-tax basis, ownership, state tax, and family circumstances. A transfer can affect control, liquidity, eligibility for benefits, creditor exposure, and the recipient's tax position. The federal estate-tax exclusion is not a threshold below which estate documents are unnecessary. State estate or inheritance taxes may apply at different levels.

   **App scope:** Provide an educational federal / state issue screen using effective-dated rules supplied by Category 2, with a clear professional-referral threshold. Do not recommend a gifting strategy, draft a trust, value complex property, make a gift-tax determination, or calculate a customized estate-tax return in Category 8.

10. **Inheritance, estate administration, and beneficiary readiness**

   **What it is / best fit:** Executors, trustees, and beneficiaries may need to identify assets, preserve records, contact financial institutions, obtain valuations, file tax forms, claim benefits, manage inherited retirement accounts, and distribute property. Different assets have different transfer processes and time limits.

   **Inputs:** Intended executor / personal representative and successor trustee roles, approximate asset inventory, location of core records, contact list, known insurance / benefit / plan institutions, and whether beneficiaries know where to locate professional advice. For an inherited-account scenario, Category 7 needs the account type, owner / beneficiary facts, date of death, and applicable distribution rules.

   **Potential benefit:** A plain-language post-death checklist can reduce missed accounts and deadlines and help family members know who to contact. It can also prepare a beneficiary to distinguish an inherited asset from cash available to spend immediately.

   **Trade-offs / common mistakes:** Probate and executor authority are state-specific. Inherited retirement accounts have special distribution rules that depend on the beneficiary class, owner date of death, account type, and plan document. Inherited assets may have special basis rules; not every asset receives identical tax treatment. The administrator's inventory is not a substitute for professional accounting or legal advice.

   **App scope:** Provide an educational readiness checklist and links to IRS / plan administrator resources. Category 8 tracks the intended transfer / responsible person; Category 7 calculates supported inherited-account gross distributions, and Category 2 calculates taxable amounts and filing consequences. Refer probate, trust administration, valuations, and disputed claims to qualified professionals.

## Trigger and timing classification

Base trigger types are defined once in the [strategy catalog index](../strategy_catalog_index.md#trigger-types). Each label below shows its base type in brackets.

- **Continuous / periodic review:** [Continuous] longevity horizon, policy coverage, beneficiary forms, ownership, estate documents, emergency contacts, and fiduciary roles should be reviewed periodically and after material changes.
- **Age- and life-stage-triggered:** [Age] approaching retirement, loss of earned income, dependents becoming independent, Medicare age, or a change in a person's ability to manage finances can change protection needs.
- **Care-need-triggered:** [Event] a change in ability to perform daily activities, cognitive capacity, caregiver availability, or care setting can create a new care and funding scenario. The app should not diagnose a condition or determine insurance claim eligibility.
- **Household-event-triggered:** [Event] marriage, divorce, birth / adoption, death, remarriage, disability, relocation, inheritance, business sale, or a major asset purchase can change beneficiaries, property rights, coverage, and estate documents.
- **Market / asset-triggered:** [Condition / threshold] a significant change in asset value, debt, home equity, policy cash value, or business value may change a protection or legacy gap.
- **Legal / contract-triggered:** [Condition / threshold] a change in federal or state law, insurance contract terms, retirement-plan documents, or beneficiary rules may require a review. Rules must be effective-dated and associated with a jurisdiction.

These triggers support contextual strategy discovery on the year-stepped planning timelines. They do not imply that every event can be predicted or that an automated recommendation is appropriate.

## Key inputs and calculation scope

**Household and longevity inputs:**
- Household members, dates of birth, relationships, dependents, domicile / state, retirement dates, and user-selected planning horizons.
- Baseline and alternative first-death / incapacity years, survivor household assumptions, and user-selected essential / discretionary spending changes.
- Survivor Social Security, pension, and annuity cash flows supplied by Category 6.
- Wages / earned income and retirement-transition dates supplied by Category 3.

**Care and insurance inputs:**
- Care setting, hours / intensity, estimated monthly cost, expected duration, local cost source / date, inflation assumption, and family-caregiver contribution.
- Long-term-care insurance policy / quote fields, including elimination period, covered services, benefit pool, benefit period, inflation feature, claim trigger, premium terms, exclusions, and nonforfeiture terms.
- Life / disability / liability policy type, coverage amount, term / end date, premium, waiting period / benefit period, exclusions, and user-estimated replacement need.
- Current assets, liabilities, policy cash value or death benefits, and liquidity needs, with asset balances supplied by Categories 1 / 7 where possible.

**Estate and continuity inputs:**
- State of domicile, asset ownership / titling, account / policy type, primary and contingent beneficiaries, designation review dates, and high-level asset-location inventory.
- Existence / last-review date of will, trust, durable financial POA, healthcare proxy, advance directive, and other relevant state documents.
- Intended executor, trustee, financial agent, healthcare agent, guardians, and successor decision-makers.
- Intended asset recipients, charitable goals, prior taxable gift estimates, and approximate estate value / ownership.
- Record-location checklist and trusted contact / caregiver roles. Do not collect authentication credentials, full account numbers, Social Security numbers, or unnecessary health information.

**Reasonable Category 8 calculation / explanation scope:**
- User-directed longevity and first-death scenario assumptions.
- Care-cost shock estimates based on user-supplied or verified and dated cost assumptions.
- Basic survivor cash-flow and protection-gap comparisons using Category 6 benefit streams and user-entered insurance proceeds.
- LTC insurance term comparison using user-provided policy data.
- Checklist status for legal documents, beneficiaries, fiduciary roles, and administrative readiness.
- A high-level federal / state transfer-tax issue flag linked to Category 2, not a full return calculation.

## Proposed first-release prioritization

The following are working product priorities, not finalized engineering estimates or release commitments.

**Priority 1 — resilience and high-value readiness**
- Alternative longevity horizons, with household members allowed to have different planning ages.
- A first-death household scenario that updates household spending and accepts survivor income amounts from Category 6.
- A basic long-term-care cost shock using user-entered care type, monthly cost, duration, and inflation assumptions.
- A simple protection-gap worksheet for life / disability coverage based on household obligations, existing assets, and existing user-entered coverage.
- A core readiness checklist for wills / trusts, durable financial power of attorney, healthcare proxy / advance directive, executor / trustee / agent, and beneficiary designations.
- Basic beneficiary inventory with primary / contingent beneficiary review dates and institution contact links.

**Priority 2 — more detailed care and legacy scenarios**
- User-entered LTC insurance and hybrid-policy comparison using contract fields and neutral education.
- Medicaid LTSS / estate-recovery education and state-specific referral links, without automated eligibility determination.
- Inheritance and estate-administration checklist, including inherited retirement-account handoffs to Categories 7 and 2.
- Federal estate / gift tax issue screening, including portability awareness, with Category 2 owning tax calculations.
- Incapacity, caregiver coordination, financial-continuity, and financial-exploitation readiness checklist.

**Priority 3 — specialized integrations and legal / insurance workflows**
- State-specific Medicaid, probate, trust, community-property, elective-share, and beneficiary-law integrations.
- Verified local LTSS cost datasets, provider / care-setting directories, and caregiver-support integrations.
- Insurance policy ingestion, illustration analysis, underwriting / quote integrations, and insurer comparisons.
- Complex trust, business succession, charitable remainder, family-limited entity, and multi-jurisdiction estate modeling.
- Any automated legal-document creation, legal interpretation, insurance sales, product recommendations, or professional referrals that require regulated activity or commercial partnerships.

These priorities should be revisited after the overall first-release scope, household model, and legal boundaries are decided. *(Closed by D2, D3 and D15.)*

## Modeling boundaries and safety controls

- **Keep survivor calculations modular:** Category 8 controls the scenario event and survivor balance-sheet context; Category 6 computes Social Security and plan-specific survivor payments, Category 5 computes health coverage / premium effects, Category 2 computes tax effects, and Category 7 projects portfolio withdrawals and sustainability.
- **Separate death, incapacity, and care events:** these are different events with different legal authority, income, spending, and insurance consequences. Do not treat an incapacity scenario as a death / inheritance scenario.
- **Respect state law:** wills, trusts, powers of attorney, advance directives, marital property, probate, beneficiary transfers, Medicaid rules, and insurance regulation vary by state. Record the state and rule effective date; use state-specific professional referrals where the app lacks verified rules.
- **Do not imply Medicare pays for ongoing custodial care:** distinguish covered acute / skilled services from non-covered long-term custodial care. Route medical coverage questions to Category 5.
- **Treat Medicaid as a state-administered safety-net program:** eligibility and LTSS programs vary; spousal protections and estate recovery rules are complex. Do not suggest that users give away assets, retitle property, or form trusts without individualized elder-law advice.
- **Explain Medicaid estate recovery carefully:** federal law requires states to seek recovery for specified LTSS-related services for certain enrollees at or above the minimum age (C8-P04), subject to statutory protections and hardship procedures; state law determines the estate definition and administration details. Do not imply that every asset is always recovered or that every estate is exempt.
- **Treat insurance illustrations as conditional:** show actual policy provisions, caps, exclusions, inflation options, nonforfeiture provisions, premium-change rights, and insurer risk. Do not turn an illustrative worksheet into a carrier or coverage recommendation.
- **Treat beneficiary and title data as sensitive:** collect the minimum needed for a checklist; avoid account credentials and identifying numbers. Do not allow the app to change a beneficiary or legal title.
- **Distinguish fiduciary roles:** trusted contact, financial POA agent, trustee, executor, guardian, Social Security representative payee, and healthcare agent are not interchangeable. A trusted contact is not an account owner or transaction-authorized agent by default.
- **Avoid overpromising estate-tax scope:** federal exemption values change and state estate / inheritance taxes can differ. The federal exemption does not eliminate probate, income-tax, incapacity, family-control, or beneficiary-designation concerns.
- **Make legacy goals explicit:** a higher projected ending balance is not automatically a better outcome if the user intends to spend, give, support a survivor, or fund care. Keep intended bequests / charitable gifts as user-controlled goals rather than a single assumed objective.
- **Protect privacy:** do not request detailed diagnoses, medical records, account passwords, full account numbers, or beneficiary tax identifiers for ordinary planning. Prefer ranges, role labels, and a private document checklist.

The project's existing investment-advice boundary and need for specialist legal review remain relevant. Category 8 adds risks around legal practice, insurance solicitation, fiduciary / benefits advice, elder-law and Medicaid planning, and estate / gift tax advice. Feature presentation, marketing, data collection, and referrals all require review; a disclaimer alone does not resolve the regulatory or professional-practice boundary. *(Timing of the review: see D19.)*

**Defer or refer:**
- Legal document drafting, legal opinions, probate administration, contested beneficiary / trust issues, guardianship determinations, marital-property interpretation, and trust / Medicaid asset-protection advice.
- Insurance underwriting, policy sale, quote ranking, insurer selection, coverage recommendation, and claims adjudication.
- Medical diagnosis, functional assessment, capacity determination, care-plan recommendation, and long-term-care provider selection.
- Automated Medicaid eligibility determinations, spend-down calculations, asset transfers, trust funding advice, or legal tactics to qualify for public benefits.
- Federal / state estate-tax return preparation, gift-tax return preparation, inheritance-tax determinations, valuation of private businesses / real estate, and legal tax opinions.
- Predictions of lifespan, cognitive decline, incapacity, or the timing of a death event.

## Rule concepts (United States)

The following rule concepts illustrate why Category 8 needs state-aware rules and careful cross-category ownership. They are not a complete long-term-care, Medicaid, insurance, estate, or beneficiary calculator specification. Values are in the Parameters table below.

| Topic | Verified planning implication | Category ownership / modeling note |
|---|---|---|
| Medicare and long-term care | Medicare states that it does not pay for long-term care / ongoing custodial support; most such nonmedical care is not covered by Medicare or Medigap | Category 8 owns care-need and funding scenarios; Category 5 owns Medicare / medical coverage |
| Skilled nursing versus custodial care | Medicare may cover limited skilled nursing / rehabilitation in qualifying circumstances, but not custodial care when that is the only care needed | Do not represent Medicare's short-term skilled-nursing benefit as long-term custodial coverage |
| Medicaid institutional LTSS | Medicaid covers specified institutional long-term-care benefits; eligibility and access rules differ from ordinary Medicare coverage | State-specific eligibility and facility certification must be checked; no automated approval prediction |
| Medicaid home and community-based services | States can operate HCBS waiver programs within federal guidelines to support eligible people receiving services in home / community settings | Availability, covered services, waitlists, and eligibility depend on state and program |
| Medicaid estate recovery | States must seek recovery for certain benefits paid for enrollees above a minimum age (C8-P04) for nursing-facility services, HCBS, and related hospital / prescription services; federal protections include certain surviving spouses and children, plus undue-hardship procedures | State implementation and estate definition matter; refer to elder-law / Medicaid specialists |
| Medicaid spousal impoverishment protections | Federal Medicaid rules include protections for a spouse remaining in the community; the protected income / resource figures (C8-P05) are updated periodically | Use effective-dated annual amounts and the applicable state method; do not hard-code a general threshold |
| Long-term-care insurance design | NAIC consumer guidance highlights elimination periods, inflation protection, covered care, nonforfeiture features, and benefit limitations | Compare actual policy provisions; source examples are education, not recommendations |
| Financial power of attorney and trusted contact | CFPB distinguishes a durable financial POA, which can authorize an agent to act, from a trusted contact, who can help a firm reach someone but does not receive account authority merely by being listed | Category 8 should track roles without treating them as equivalent legal powers |
| Advance directives | Medicare describes advance care planning and advance directives, including a healthcare proxy and living will; document names and execution rules can differ by state | Track readiness and review date; refer creation / validity to state-specific counsel and providers |
| Federal estate-tax filing threshold and portability | IRS Form 706 instructions state the basic exclusion amount by year of death (C8-P01). A Form 706 must be filed to elect portability of a deceased spouse's unused exclusion even when the estate is below the filing threshold; the ordinary due date is in C8-P02 | The year of death and a prior spouse's filing history matter; Category 2 owns estate-tax calculations. Surface the deadline as a professional-review prompt, not a legal conclusion |
| Federal annual gift-tax exclusion | IRS states the annual exclusion per donee by gift year (C8-P03) | Store by gift year; the annual exclusion is not the same as a full estate / gift tax analysis |
| Inherited retirement accounts | IRS beneficiary guidance describes different distribution rules based on beneficiary class, owner death date, and plan terms; many designated beneficiaries are subject to a fixed payout period (C8-P06) | Category 8 owns beneficiary context; Category 7 calculates supported gross distribution requirements and Category 2 owns tax |
| Inherited property basis | IRS Publication 551 describes general basis rules for inherited property, usually tied to date-of-death fair market value or an elected alternate valuation date, with important exceptions | Category 2 owns tax basis / gain calculations; do not assume every asset receives the same treatment |

## Parameters (United States)

Values as checked November 20, 2026. They are snapshots: reverify each value against its source before product use. Parameter IDs are permanent; other documents refer to them.

**Change risk:** *Annual* = indexed or reset each year. *Sunset YYYY* = ends by law after that year. *Pending* = legislation or a proposed rule may change it. *Stable* = set by law, not indexed.

| ID | Parameter | Value | Year | Source | Change risk |
|---|---|---|---|---|---|
| C8-P01 | Federal estate-tax basic exclusion amount | $15,000,000 for decedents dying in 2026 | 2026 | [IRS Form 706 instructions](https://www.irs.gov/instructions/i706) | Annual |
| C8-P02 | Form 706 ordinary due date (also needed to elect portability) | 9 months after death, subject to extensions and special late-election relief | 2026 | [IRS Form 706 instructions](https://www.irs.gov/instructions/i706) | Stable |
| C8-P03 | Federal annual gift-tax exclusion | $19,000 per donee for gifts made in 2026 | 2026 | [IRS gift tax FAQs](https://www.irs.gov/businesses/small-businesses-self-employed/frequently-asked-questions-on-gift-taxes) | Annual |
| C8-P04 | Medicaid estate recovery minimum enrollee age | 55 (for nursing-facility services, HCBS and related hospital / prescription services) | 2026 | [Medicaid estate recovery](https://www.medicaid.gov/medicaid/eligibility-policy/estate-recovery) | Stable |
| C8-P05 | Medicaid spousal impoverishment protected income and resource amounts | Not yet recorded | — | [Medicaid spousal impoverishment](https://www.medicaid.gov/medicaid/eligibility-policy/spousal-impoverishment) | Annual |
| C8-P06 | Inherited-account payout period for many designated beneficiaries | 10 years | 2026 | [IRS beneficiary topic](https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-beneficiary) | Stable |

### Concept notes for these parameters

- The exclusion amount (C8-P01) depends on the year of death and on a prior spouse's filing history. A Form 706 is needed to elect portability even when the estate is below the filing threshold. Category 2 owns estate-tax calculations.
- The estate-tax exclusion is not a threshold below which estate documents are unnecessary. State estate or inheritance taxes may apply at different levels.
- The annual gift exclusion (C8-P03) is stored by gift year. It is not a full estate / gift tax analysis.
- Estate recovery (C8-P04) has federal protections for certain surviving spouses and children, plus undue-hardship procedures. State law defines the estate.
- Spousal impoverishment amounts (C8-P05) are updated periodically. Use the effective-dated amount and the applicable state method; do not hard-code a general threshold.
- Beneficiary class, owner death date and plan terms decide which rule applies (C8-P06). Category 7 calculates supported gross distribution requirements.

**Sources consulted for Category 8 (checked November 20, 2026):**

- Medicare, *Long-Term Care*: https://www.medicare.gov/coverage/long-term-care
- Medicare, *Nursing Home Care*: https://www.medicare.gov/coverage/nursing-home-care
- Medicaid, *Institutional Long Term Care*: https://www.medicaid.gov/medicaid/long-term-services-supports/institutional-long-term-care
- Medicaid, *Home & Community-Based Services 1915(c)*: https://www.medicaid.gov/medicaid/home-community-based-services/home-community-based-services-authorities/home-community-based-services-1915c
- Medicaid, *Estate Recovery*: https://www.medicaid.gov/medicaid/eligibility-policy/estate-recovery
- Medicaid, *Spousal Impoverishment*: https://www.medicaid.gov/medicaid/eligibility-policy/spousal-impoverishment
- National Association of Insurance Commissioners, *A Shopper's Guide to Long-Term Care Insurance* (guide revised 2019; copyright 2022): https://content.naic.org/sites/default/files/publication-ltc-lp-shoppers-guide-long-term.pdf
- National Association of Insurance Commissioners, *Life Insurance*: https://content.naic.org/consumer/life-insurance.htm
- Consumer Financial Protection Bureau, *What is a power of attorney (POA)?*: https://www.consumerfinance.gov/ask-cfpb/what-is-a-power-of-attorney-poa-en-1149/
- Consumer Financial Protection Bureau, *Planning for diminished capacity and illness*: https://www.consumerfinance.gov/consumer-tools/educator-tools/resources-for-older-adults/financial-security-as-you-age/planning-for-diminished-capacity-and-illness/
- Consumer Financial Protection Bureau, *Guides for Managing Someone Else's Money*: https://www.consumerfinance.gov/consumer-tools/managing-someone-elses-money/
- Consumer Financial Protection Bureau, *What Is a Fiduciary?*: https://www.consumerfinance.gov/ask-cfpb/what-is-a-fiduciary-en-1769/
- Consumer Financial Protection Bureau, *Protecting Older Adults from Fraud and Financial Exploitation*: https://www.consumerfinance.gov/consumer-tools/educator-tools/resources-for-older-adults/protecting-against-fraud/
- Medicare, *Advance Care Planning*: https://www.medicare.gov/coverage/advance-care-planning
- MedlinePlus, *Advance Directives*: https://medlineplus.gov/ency/patientinstructions/000472.htm
- Internal Revenue Service, *Instructions for Form 706* (2026 estate tax exclusion, filing rules, and portability): https://www.irs.gov/instructions/i706
- Internal Revenue Service, *Frequently Asked Questions on Gift Taxes* (2026 annual gift exclusion): https://www.irs.gov/businesses/small-businesses-self-employed/frequently-asked-questions-on-gift-taxes
- Internal Revenue Service, *Retirement Topics — Beneficiary*: https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-beneficiary
- Internal Revenue Service, *Retirement Topics — Death*: https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-death
- Internal Revenue Service, *Publication 559 — Survivors, Executors, and Administrators*: https://www.irs.gov/publications/p559
- Internal Revenue Service, *Publication 551 — Basis of Assets*: https://www.irs.gov/publications/p551
- U.S. Code, 42 U.S.C. § 1396p — Liens, adjustments and recoveries, and transfers of assets: https://www.govinfo.gov/content/pkg/USCODE-2024-title42/pdf/USCODE-2024-title42-chap7-subchapXIX-sec1396p.pdf

## Category 8 conclusions

- Keep all 10 strategies in the broad Category 8 catalog. They cover longevity, care-cost exposure, insurance protection, survivor resilience, incapacity, legal readiness, beneficiary coordination, lifetime transfers, and estate administration.
- Make Category 8 an event-and-readiness layer. It supplies the selected household event, care, survivor, ownership, and legacy assumptions to the other calculation categories rather than duplicating their engines.
- Make the first-death household scenario a core cross-category capability. Category 6 supplies benefit amounts and survivor payment rules; Category 5 supplies coverage and premium effects; Category 2 supplies tax effects; Category 7 projects portfolio withdrawals and balances.
- Model long-term care separately from ordinary medical spending. Medicare's limited skilled-care benefits do not replace ongoing custodial care; Medicaid LTSS requires state-specific eligibility and estate-recovery awareness.
- Treat long-term-care insurance, hybrid policies, life insurance, disability coverage, and liability coverage as user-entered contracts for neutral comparison. Do not rank carriers or recommend purchases.
- Track estate-document and beneficiary readiness without drafting documents or changing legal title / designations. Ensure financial POA, healthcare proxy, trustee, executor, guardian, and trusted contact roles are clearly distinguished.
- Treat estate / gift / inheritance tax consequences as Category 2 calculations. Category 8 owns the user's legacy intent, asset-transfer context, and professional-review triggers.
- Store federal and state rules as effective-dated data. Annual transfer-tax exclusions, Medicaid spousal protections, state estate recovery, insurance rules, beneficiary distribution requirements, and state estate law require active maintenance.
- Keep legal, tax, insurance, Medicaid, care, and professional-practice boundaries visible. Defer specialized determinations to appropriately licensed professionals.
- Use the Priority 1/2/3 grouping above as the current implementation discussion baseline, not as a finalized release commitment.
- Revisit the complete eight-category taxonomy for duplicated strategies and data contracts before moving into detailed PRD / architecture work. *(Done in [cross-category synthesis §2](../../planning/cross_category_synthesis.md#2-consolidated-category-ownership).)*
