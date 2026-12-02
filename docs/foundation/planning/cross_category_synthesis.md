# Cross-category integration reference

**First written:** November 21, 2026 (as the cross-category synthesis and PRD-readiness review)  
**Reorganized:** November 24, 2026  
**Status:** Current reference for category ownership, calculation dependencies, cross-category seams and candidate release scope. Canonical decision text is in [`decisions_and_hypotheses.md`](decisions_and_hypotheses.md). Recommendations not adopted by a decision are not approved product decisions.  
**Scope:** U.S. retirement and tax system; eight completed category research passes

The November 21 assessment, the market-research readiness review, the PRD decision register and the other history sections are in [`archive/prd_readiness_review_2026-11-21.md`](../../archive/prd_readiness_review_2026-11-21.md). The release sequence and scope rules came from the archived [`implementation_priorities.md`](../../archive/implementation_priorities.md). Section numbers are kept as they were, so the gaps in numbering are intentional: other documents link to §2–§5.

---

## 2. Consolidated category ownership

The following table is the proposed single source of truth for calculation ownership. It consolidates, rather than replaces, the boundary sections in the category documents.

| Category | Owns | Consumes / supplies | Must not duplicate |
|---|---|---|---|
| **1. Accumulation and savings** | Contributions, savings rates, employer match, contribution-route eligibility, accumulation-stage plan choices, HSA contributions, accumulation-stage fee comparisons | Supplies projected contributions, account funding history, account balances and HSA funding context to the household model and downstream categories | Retirement drawdown policy, tax calculation, healthcare coverage cost, early distribution eligibility |
| **2. Tax optimization** | Federal / supported state income-tax calculations (no state income-tax engine initially; D7), taxable income, AGI, distinct program-specific MAGI measures, capital-gain treatment, taxability of distributions and benefits, tax effects of conversions / gifts / transfers, withholding and tax reconciliation | Consumes income and gross distribution events from other categories; supplies tax liability, taxable amounts, MAGI measures and tax-payment effects to Categories 5 and 7 and the household projection | Contribution strategy, coverage / subsidy rules, benefit eligibility / amounts, distribution access rules, portfolio withdrawal policy |
| **3. Retirement timing and transition** | Work-exit and phased-work dates, earned-income paths, transition-year cash flows, staggered work cessation, severance / employer-exit assumptions, housing and debt transition scenarios | Supplies employment, work, and transition events to Categories 1, 2, 4, 5, 6, and 7 | Tax treatment, healthcare coverage rules, Social Security / pension calculations, early-access rules, portfolio withdrawal strategy |
| **4. Early retirement and bridge funding** | Account-level access restrictions, earliest potentially available dates, applicable early-distribution additional-tax / exception context, bridge-resource availability and bridge-gap awareness | Consumes work and spending needs, account and source history; supplies accessible-account / tranche constraints and bridge information to Category 7 and tax / health scenarios | Taxable income calculation, ongoing withdrawal policy, investment allocation, healthcare subsidy calculation |
| **5. Healthcare planning** | Person-level coverage timeline, coverage eligibility screens, premium and cost-sharing estimates, Marketplace premium-tax-credit estimate, Medicare enrollment / coverage path, IRMAA premium estimate, qualified HSA spending and healthcare cash needs | Consumes work / coverage dates, tax-family and program-specific income measures, HSA funding history, benefits and household assumptions; supplies healthcare cash costs and coverage events to the household projection and Category 7 | Income-tax engine, contribution eligibility, retirement account withdrawals, Social Security / pension optimization, long-term-care custodial-care planning |
| **6. Social Security and guaranteed income** | Social Security retirement / family / survivor benefit estimates and claiming rules, pension commencement and plan-specific payment-form / survivor payments, private annuity / QLAC educational comparisons and gross income streams | Consumes member earnings / work assumptions and plan-specific user-entered estimates; supplies dated gross benefits, selected claim / commencement assumptions and survivor payment streams to Categories 2, 4, 5, 7, and 8 | Benefit taxation, Medicare / IRMAA, portfolio sourcing, broader survivor balance-sheet event |
| **7. Withdrawal and portfolio strategies** | Portfolio-funded spending gap, gross withdrawal amounts, withdrawal policy comparisons, RMD distribution requirements for supported accounts, account-type sourcing, retirement-stage asset-allocation / rebalancing assumptions, portfolio evolution and sustainability / stress outputs | Consumes spending, work income, benefits, healthcare costs, tax results, account availability and longevity / survivor assumptions; supplies balances, distributions and portfolio outcomes to the household projection | Tax calculation, early-access eligibility, healthcare / benefit rules, security selection, personalized investment advice |
| **8. Risk, protection, and legacy** | User-selected longevity / care / incapacity / death events, protection-gap context, survivor household assumptions, beneficiary / ownership inventory, estate and readiness checklists, legacy goals | Supplies event and scenario assumptions to Categories 2, 5, 6, and 7; consumes their tax, coverage, benefit and portfolio consequences | Statutory benefit calculations, healthcare coverage calculations, portfolio withdrawal calculations, tax calculations, legal / insurance determinations |

### 2.1 Important boundary clarifications

**Bridge sufficiency versus withdrawal policy.** Category 4 determines which assets or account tranches may be available and when, and whether a bridge resource pool appears sufficient for the pre-milestone period. Category 7 selects and projects the user-chosen portfolio withdrawal policy and account sourcing. Category 4 must not independently create a second ongoing drawdown engine.

**RMD versus tax.** Category 7 determines the gross required distribution for supported account types and applies it to the account balance / distribution schedule. Category 2 determines the taxable portion and the resulting income-tax / MAGI effects. An RMD is a distribution requirement, not a spending recommendation.

**Income measure versus program rule.** Category 2 owns the source income calculations and tax-return concepts, but there is no universal MAGI field. Category 5 owns how the relevant income measure is applied to Marketplace and Medicare rules. The interface must identify the exact program, household, coverage / premium year, tax year and adjustment rules.

**HSA lifecycle.** Category 1 owns contribution eligibility, contribution limits and accumulation. Category 5 owns qualified healthcare spending assumptions, eligible healthcare premium uses and Medicare-transition implications. Category 2 owns tax consequences of nonqualified or taxable HSA distributions. Category 7 should not automatically treat HSA assets as unrestricted general-purpose retirement spending assets.

**Roth and early-access lifecycle.** Category 1 owns Roth contribution-route strategies; Category 2 owns tax calculation for conversions of existing pre-tax money; Category 4 tracks contribution basis, conversion tranches and access clocks; Category 7 owns any supported retirement withdrawal policy. Roth IRA, designated Roth plan account, regular contribution basis, and conversion tranches must remain distinguishable.

**Survivor event versus survivor benefit.** Category 8 defines the first-death event and changed household assumptions. Category 6 calculates Social Security and plan / annuity survivor payments. Category 5 handles coverage changes, Category 2 handles filing-status and tax effects, Category 4 re-evaluates account access, and Category 7 projects the portfolio and withdrawals.

**Investment fees.** Category 1 retains fee optimization during accumulation. Category 7 includes fees as return-reducing assumptions during retirement. The same fee must not be subtracted twice when an account projection moves from accumulation to drawdown.

---

## 3. Cross-category calculation dependencies and data flow

### 3.1 Proposed annual projection flow

**Status:** D11 is the accepted annual projection contract; its canonical text and non-convergence rules are in [`decisions_and_hypotheses.md`](decisions_and_hypotheses.md). This table uses the D11 stage numbers and order, and maps each stage to its category owners. Stage numbers here and in D11 mean the same thing.

| D11 stage | What happens | Category owners |
|---|---|---|
| 1 | Resolve scenario state and dates: household and person state for the selected timeline and year, inherited assumptions, branch overrides, scheduled and dated events, effective-dated rule versions. | Shared projection layer; event definitions from each category |
| 2 | Apply work income, contributions and selected guaranteed-income streams. | 3 (employment / transition), 1 (contributions while working), 6 (guaranteed income) |
| 3 | Resolve coverage and healthcare costs: coverage status, premiums, cost sharing, HSA-funded qualified costs, Medicare transition; user-selected custodial-care shock kept separate from ordinary medical costs. | 5; 8 (care shock, inactive under D13) |
| 4 | Determine account availability and supported mandatory distributions. Keep gross required distributions distinct from planned spending withdrawals. | 4 (access), 7 (RMDs) |
| 5 | Calculate tax and program-specific income measures, with coverage-year / tax-year and Medicare lookback timing. | 2 (taxable income, AGI, tax liability, reconciliation), 5 (Marketplace / IRMAA results) |
| 6 | Calculate candidate gross withdrawals and account-type sourcing for the defined spending need under the selected withdrawal policy. | 7, subject to 4 (availability) |
| 7 | Recalculate tax and income-sensitive healthcare effects when withdrawals change relevant income; repeat until the stability tolerance or the iteration limit is reached. | 2, 5, 7 through the shared layer (no category runs its own gross-up loop) |
| 8 | Post balances and outcomes: contributions, market returns / fees, HSA / healthcare spending, withdrawals, mandatory distributions; ending balances, spending shortfalls and other outcome measures; calculation status. | 7 (balances, outcomes); shared layer (status) |

**Household events:** survivor, ownership and other household changes (Category 8 event definitions, Category 6 survivor payment streams) are not a separate D11 stage. They enter the next year as dated events in stage 1. A death event and an incapacity event must stay separate events. Under D13, these events and the stage 3 care shock are deferred to a later release.

This is a logical ownership and dependency sequence, not a finalized technical architecture. Solver choice and numerical parameters are deferred to TAD / TDD by D11.

### 3.2 The tax / healthcare / withdrawal feedback loop

The category documents correctly assign the underlying calculations, but the combined projection can be circular:

- A higher gross retirement-account withdrawal can increase taxable income.
- Taxable income can change federal tax and one or more program-specific MAGI values.
- MAGI may change an ACA premium-tax-credit estimate or later Medicare IRMAA premiums.
- Changed taxes or healthcare premiums alter the household's net spending need.
- The net spending need may require a different gross portfolio withdrawal.

D11 resolves this with one shared annual projection layer, bounded iteration and explicit non-convergence handling; see the decision log. Category engines must not invent their own gross-up loops.

**Timing matters:** ACA premium tax credits are associated with the coverage year and reconciled through tax filing; Medicare IRMAA generally uses an earlier tax-return year, with defined reconsideration situations. The model must not treat every healthcare premium as using current-year MAGI.

### 3.3 Data-contract minimum

Each cross-category value should have a defined schema and provenance. At minimum:

| Contract element | Required meaning |
|---|---|
| Household / person identifier | Which household and which adult / dependent the value belongs to |
| Scenario / timeline identifier | Which path and assumption branch produced the value |
| Effective period | Start / end date or tax / coverage / plan year; do not rely on an undated annual number |
| Amount and unit | Gross / taxable / net / after-tax distinction, currency, monthly / annual / one-time basis |
| Category and calculation owner | The authoritative category calculation that produced the value |
| Source / provenance | User-entered, statement / administrator estimate, government rule, verified external data, or app estimate |
| Source date and rule version | Source publication / retrieval date, rule effective date, tax / coverage year, and last-verified date |
| Confidence / status | Estimate, user-confirmed, administrator-confirmed, official-rule-derived, stale, incomplete, or needs review |
| Dependencies | Input values and assumptions that materially affect the result |
| Explanation | Human-readable basis, limitation, and relevant source link |

### 3.4 Core shared entities to define in the PRD

- **Household and members:** people, relationships, dates of birth, filing / tax-family status, dependents, state of residence, and per-person work / benefit / coverage dates.
- **Timeline / scenario:** root plan, parent timeline, branch point, inherited assumptions, scenario actions, overrides, creation source, and comparison identity.
- **Accounts and assets:** owner, account / asset type, tax registration, plan sponsor / plan type, current value, contribution history, basis / tax lots where needed, Roth contribution / conversion tranches, beneficiary context, access rules and RMD applicability.
- **Income streams:** employment, part-time / self-employment, pensions, Social Security, annuity payments, investment income and one-time events, with gross / taxable / net treatment kept distinct.
- **Spending and liabilities:** essential / discretionary tiers, ordinary medical costs, healthcare premiums, long-term-care costs, debt service, one-time events, inflation assumptions and intended changes.
- **Coverage / benefits:** person-level coverage source and dates, premiums / cost sharing, Medicare path, benefit source, election / claim dates, survivor form and payment assumptions.
- **Rules and assumptions:** effective-dated rule versions, jurisdiction, account / plan / program applicability, source links and verification status.
- **Events and actions:** retirement, work-hours change, separation, conversion, account rollover, coverage change, Medicare enrollment, claim commencement, RMD, care need, first death, incapacity and asset transfer context.

Do not make the PRD assume all entities need a single exhaustive schema for launch. It must, however, define a consistent identity, time, ownership, provenance and scenario model so category modules can evolve without incompatible data structures.

---

## 4. Cross-category seams requiring explicit treatment

| Seam | Primary owner(s) | Required integration rule / PRD decision |
|---|---|---|
| Contributions → retirement assets | C1 → shared account model / C7 | Contribution paths and employer match must update the same account balances later consumed by bridge and withdrawal calculations. |
| Work exit → savings / health / benefits | C3 → C1, C2, C4, C5, C6, C7 | Stop-work and benefit-start dates are distinct, per-person dates; no single “retirement age” field can substitute for them. |
| Roth conversion ladder | C2 + C4 + C5 | C2 calculates conversion tax; C4 tracks each conversion's early-access clock and bridge; C5 models coverage / subsidy effects. |
| Early distribution access | C4 + C7 + C2 | C4 establishes potentially available accounts / tranches and tax-penalty context; C7 selects a supported withdrawal; C2 calculates taxable income. |
| ACA / IRMAA | C2 + C5 | C2 supplies the correct income concepts; C5 applies program-specific rules; tax reconciliation returns to C2. Keep coverage year separate from tax year. |
| HSA | C1 + C5 + C2 | Separate contributions, qualified healthcare spending, Medicare premium use and tax on nonqualified distributions. |
| Social Security / pension / annuity | C6 → C2, C4, C5, C7, C8 | C6 supplies dated gross amounts and survivor terms. Other categories must not recalculate the benefit. |
| RMD / inherited accounts | C7 + C2 + C8 | C7 owns supported gross distribution schedules; C2 owns taxability; C8 provides beneficiary context. Define supported beneficiary classes and account types before implementation. |
| Portfolio withdrawal / tax gross-up | C7 + C2, coordinated with C5 | Candidate gross withdrawals require coordinated tax and healthcare effects; use the shared annual solver / orchestration rule. |
| First death / survivor | C8 + C6, C5, C2, C4, C7 | C8 owns the event; each calculation owner updates its own outputs; household state, ownership and filing assumptions change coherently. |
| Longevity / care | C8 + C5 + C7 | C8 owns custodial care assumptions; C5 owns ordinary medical coverage; C7 projects portfolio funding under selected horizon / cost shocks. Medicaid eligibility, estate recovery and spousal protections require state-aware review. |
| Employer coverage / COBRA | C5 + C3, C4 | C3 supplies work-exit / employment facts; C5 owns coverage dates, COBRA continuation and costs; C4 consumes pre-Medicare bridge costs. Medicare enrollment-deadline logic must not treat COBRA as active-employment coverage. |
| Private annuities / QLACs | C6 + C2, C7 | C6 owns educational contract comparisons and income start / payment streams; C2 owns tax treatment and RMD tax effects; C7 owns portfolio-level funding / withdrawal choices. |
| Incapacity / financial continuity | C8 | C8 tracks readiness for financial POA, healthcare agent / advance directive, trustee, executor, caregiver and trusted-contact roles. Legal authority and state document validity must not be inferred by the app. |
| Beneficiaries / asset transfers | C8 + C6, C7, C2 | C8 maintains the user-reviewed beneficiary / ownership inventory and legacy intent; C6 / plan administrators supply benefit and contract terms; C7 calculates supported inherited-account distribution requirements; C2 owns tax basis, income, gift and estate tax calculations. |
| Fees / returns | C1 + C7 | Clearly separate accumulation fees and return assumptions from retirement-stage net returns to avoid double counting. |

### 4.1 Temporal precision: annual timeline, date-precise rules

The user-visible timeline should remain year-stepped, as required by P0. The underlying model nevertheless needs month/day dates or date ranges for rules where the exact date changes eligibility or cost.

This table is the working event catalog for open question Q45. "D5" means the event type is named in decision D5. "Proposed" means it is a working recommendation, not a decision. The catalog still needs validation by domain before the PRD approves it.

| Event | Why the date matters | Owner category | Source |
|---|---|---|---|
| Employment separation date | Ends wages and employer coverage; starts coverage-transition windows | 3 | D5 |
| Rule-of-55 separation year | Access depends on the calendar year of separation (C4-P03) | 4 | Proposed |
| Health coverage start / end (employer, COBRA, Marketplace) | Sets coverage gaps, premium months and subsidy months | 5 | D5 |
| COBRA election and payment windows | The right to COBRA depends on these deadlines | 5 | D5 |
| Medicare initial and special enrollment periods | Enrollment timing affects coverage start and possible late-enrollment penalties | 5 | D5 |
| Retroactive Part A and HSA contribution eligibility | HSA contributions must stop when Medicare coverage applies | 5 | Proposed |
| Social Security benefit start month | The start month sets the reduction or the delayed retirement credits | 6 | D5 |
| Social Security earnings-test period | Withholding depends on earnings in the months before FRA | 6 | Proposed |
| Pension commencement date | Sets the benefit amount and payment form | 6 | D5 |
| Pension vesting and plan-election dates | Separation before a vesting date can lose benefits; election windows are time-limited | 3, 6 | Proposed |
| Bonus and equity vesting dates | Often paid only to employees who are active on the date | 3 | Proposed |
| Roth conversion and qualified-distribution clocks | Each conversion has its own five-tax-year period (C4-P06, C4-P07) | 4 | D5 |
| RMD deadlines and account-specific distribution periods | The deadline year and account type decide the required amount and timing (C7-P01) | 7 | D5 |
| First death and incapacity | Change filing status, income, coverage and legal authority | 8 | D5 |
| Inheritance and policy effective dates | Inherited-account rules and insurance coverage start on these dates | 8 (7 for inherited accounts) | Proposed |

The PRD should specify a date-precise calculation layer with annual projections / display, rather than either reducing all rules to age-only flags or expanding the main UX into a monthly timeline.

---

## 5. Consolidated candidate release scope

The priority lists within individual category documents remain useful source recommendations. They are not additive commitments. A coherent first release should deliver complete, testable user journeys rather than a shallow implementation of all 76 catalog entries.

### 5.1 Product foundation — non-negotiable P0

These are foundational requirements or enabling capabilities, not a final engineering estimate:

1. **Household setup:** support an individual and a couple at minimum, with per-person ages, work-exit dates, benefit-start dates, healthcare coverage and account ownership. Confirm dependent / child modeling scope separately.
2. **Primary plan and recursive scenarios:** create a base timeline, fork a scenario at a selected year, fork descendants, inherit prior assumptions, apply local overrides, and compare outcomes from the divergence point onward.
3. **Year-by-year household cash flow:** display wages, other income, spending, healthcare costs, taxes, portfolio withdrawals, contributions and account balances as separate concepts.
4. **Account-aware model:** at minimum distinguish taxable, tax-deferred and Roth assets; preserve account owner, plan / IRA distinctions, and access constraints needed by the selected launch strategies.
5. **Calculation transparency:** show material assumptions, source / rule dates, gross / taxable / net distinctions, and why a strategy is potentially relevant.
6. **Rule governance:** use effective-dated, jurisdiction-aware and source-linked rules rather than hard-coded current-year constants.
7. **Projection comparison:** show plan deltas and separate spending adequacy, essential-expense coverage, tax, portfolio depletion / shortfall, and ending-asset outcomes. Do not collapse these into one opaque success score.
8. **User control:** scenario changes must be reversible and must not silently overwrite the base plan.

### 5.2 Candidate first-release capability boundary

Moved here on November 24, 2026 from the archived PRD discovery and decision pass (§5). It reflects D6–D10 and the D13 deferral of survivor, longevity and care scope. It is a scope proposal, not an approved release decision.

| Category | Candidate launch support | Explicit initial exclusions |
|---|---|---|
| **1. Accumulation** | Starting balances; user-entered contribution rates; simple future contributions / match; basic savings-rate and Traditional / Roth comparisons when inputs suffice | Complex backdoor / mega-backdoor workflows; defined-benefit plan design; automated plan interpretation |
| **2. Tax** | Common-case multi-year federal estimate; ordinary and selected preferential income; taxable distributions / benefits; separate AGI, taxable income and program-specific MAGI; common Roth-conversion comparisons if validated | State-by-state tax; tax-return preparation; complex business-sale / entity / trust cases; tax or legal opinions |
| **3. Timing** | Compare work-exit years; part-time / consulting income; different work-exit dates for two adults; transition-year one-time and recurring cash flows | Automated employer-plan interpretation; employment-law / severance determinations |
| **4. Early access** | Cash / taxable bridge inputs; bounded Rule-of-55 awareness; governmental 457(b) distinction; basic Roth IRA contribution-basis tracking; rollover warnings | Comprehensive exception adjudication; complex SEPP; unusual rollover histories; generalized legal-availability determination |
| **5. Healthcare** | Person-specific coverage timeline; user-entered employer / COBRA / Marketplace / Medicare costs; basic federal Marketplace credit estimate only with required inputs; Medicare premium / IRMAA estimate and deadline warnings | Live plan selection / enrollment; network / formulary ingestion; comprehensive state Medicaid / continuation screening; plan recommendations |
| **6. Guaranteed income** | User-entered SSA statement / official-estimator values at selected dates; common worker-claiming comparisons when dated inputs exist; user-entered administrator pension quotes and payment terms | Full SSA earnings-record / PIA formula; automated pension actuarial calculation; advanced auxiliary / divorced-spouse / survivor engine; live annuity quotes, issuer ranking and product recommendations |
| **7. Withdrawal** | Spending gap; fixed-real and percentage-of-current-balance methods; user-selected account-order scenarios; account balances / gross withdrawals; supported original-owner RMD; broad user-directed return / inflation / fee / asset-class inputs; deterministic stress cases | Holdings integration; security selection; tax-lot optimizer; personalized allocation; advanced guardrails; broad Monte Carlo / backtesting commitment |
| **8. Risk / legacy** | Readiness / beneficiary checklist only, if validated as a lightweight educational feature | First-death / survivor scenarios, longevity modeling and care-cost shocks deferred to a later release; statutory survivor entitlement; estate / gift tax engine; legal-document drafting; Medicaid determination; trust / insurance recommendations |

These are scope proposals, not estimates or release commitments. A feature stays out if required inputs, rule coverage, tests or cross-category handoffs cannot be validated. Clearly distinguish app-calculated values from user- or administrator-supplied estimates.

### 5.4 Cross-category release sequencing

A product release should deliver coherent end-to-end user journeys, not simply add all eight category Priority 1 lists together.

1. **Foundation:** household / person and account model; year-stepped primary timeline; recursive scenario branching and comparison; deterministic annual cash flow; effective-dated rules and calculation provenance.
2. **Core retirement path:** Category 3 work-exit scenarios + Category 6 user-entered guaranteed-income streams + Category 5 healthcare costs + Category 2 common federal tax estimates + Category 7 spending gap and portfolio withdrawals.
3. **Accumulation and access levers:** Category 1 contribution scenarios and Category 4 supported early-access rules, integrated into the same account model and projection.
4. **Resilience extension:** Category 8 longevity, care and first-death scenarios once survivor data contracts and the required Category 6 / 5 / 2 / 7 handoffs are defined.
5. **Advanced analysis:** richer guardrails, historical backtesting / Monte Carlo, advanced survivor and benefit calculations, state-specific rules, and external data integrations.

This sequence is a dependency recommendation, not an engineering estimate or a promise to release in separate versions. Under D13, step 4 is deferred to a later release.

### 5.5 Scope interpretation rules

- Category priorities remain provisional. Do not treat Priority 1 as user-approved scope.
- Strategy catalog inclusion does not imply that the app calculates the strategy in the first release.
- A strategy can be educational or user-entered in the initial release while its full calculation is deferred; the interface must label that limitation.
- A shared value has one calculation owner. Other categories consume it through a documented handoff rather than re-implementing the formula.
- Revisit these rules after PRD decisions and validation. Add estimates and engineering sequencing only during the appropriate planning phase.

---

## 6. Simulation and outcome semantics

Set by **D12** in the [decision log](decisions_and_hypotheses.md). Do not restate it here.

---

## 8. Product, regulatory, privacy, and rule-maintenance gates

**Status:** D15 sets the advice and strategy-discovery boundary and D14 the privacy / data requirements. D17 defers specialist legal review to a later phase (revisit before expanding functionality, making claims, establishing compensation / referral arrangements or engaging in activities requiring legal clearance); D15 separately describes specialist review as a pre-launch gate; **D19** resolves the timing (required before public launch, marketing / public claims, monetization or compensation / referral arrangements). The list below is kept as the cross-category gate checklist.

The PRD should carry forward the preliminary boundary in `docs/foundation/research/regulatory_considerations.md` and category-specific safety constraints:

- No securities / ETF selection, personalized portfolio recommendations, account management, trade execution or custody in the initial model.
- User-directed broad asset-class assumptions and transparent scenario comparisons are the current lower-risk working direction, pending specialist legal review.
- Do not assume disclaimers, subscription pricing or an “education” label settles adviser or tax-advice status.
- Keep tax estimation separate from tax return preparation or legal / tax opinions.
- Do not submit coverage applications, bind insurance or make carrier / plan recommendations in the initial healthcare feature set.
- Do not draft legal documents, change beneficiaries or titles, adjudicate Medicaid / insurance eligibility, or recommend transfers / trusts to obtain public benefits.
- Minimize sensitive data. Do not collect account credentials, full account numbers, beneficiary tax identifiers or unnecessary diagnoses / health records for ordinary planning.
- Define data retention, export / deletion, encryption, access controls, incident response and third-party integration posture before implementation of sensitive household / account information.
- Every rule or threshold should carry jurisdiction, effective date, source publication / retrieval date, affected tax / coverage / plan year, version and last-verified date.
- Establish primary-source review, automated regression tests and a change-review process before any time-sensitive rule is used in a user-facing estimate.

The present regulatory note is preliminary product research, not legal advice or a formal legal opinion. Specialist counsel should review actual functionality, marketing, compensation, referrals, and jurisdiction; see D15 and D17 for the current timing.

---

## 9. Work deferred beyond the PRD

### 9.2 Work that can remain deferred to TAD / TDD or later release planning

- Final technical architecture, database / event-storage schema and service boundaries.
- Detailed formula implementation for advanced SSA, pension, annuity, SEPP, state-tax, Medicaid and estate scenarios.
- Account aggregation vendors, bank / brokerage integrations and holdings ingestion.
- Full plan-document ingestion, legal document vault, coverage enrollment and transaction workflows.
- Full historical return dataset selection, capital-market assumptions and Monte Carlo calibration—provided the PRD defines whether these are launch requirements or later capabilities.
- Detailed visual design, component selection, performance budgets and implementation estimates.

Deferral is acceptable only when the PRD states the capability is out of launch scope, defines any user-entered substitute, and does not imply an automated calculation that is not implemented.

---

Category documents remain the detailed domain source of truth. This file is the cross-category integration layer.
