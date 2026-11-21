# Cross-category synthesis and PRD-readiness review

**Review date:** November 21, 2026  
**Repository branch reviewed:** `dev`  
**Status:** Working synthesis; recommendations are not approved product decisions  
**Scope:** U.S. retirement and tax system; eight completed category research passes  
**Purpose:** Reconcile category boundaries, define shared calculation handoffs, consolidate candidate release scope, and determine what must be settled in the PRD.

---

## 1. Executive assessment

The eight category working passes provide broad domain coverage: **76 strategy entries** across accumulation, tax, retirement timing, early access, healthcare, guaranteed income, portfolio withdrawals, and risk / legacy planning. Their repeated boundary sections establish a generally consistent ownership model.

The project is ready to move from category research into **PRD discovery and decision-making**, but it is not yet ready for a finalized PRD or implementation commitment. The remaining work is primarily product integration and scope selection:

1. Define the shared household, person, account, income, expense, and scenario model.
2. Specify the annual projection sequence and resolve tax / healthcare / withdrawal feedback loops.
3. Decide which complete user journeys and calculation slices constitute the first release.
4. Resolve how much couple / survivor capability is required at launch.
5. Define simulation outputs, temporal precision, source governance, and regulatory boundaries.
6. Validate personas, user needs, and competitor positioning beyond the current preliminary documents.

**Readiness judgment:** Domain research is sufficiently mature to begin Phase 2 PRD work. The first-release scope, calculation contracts, platform, simulation method, business model, and legal posture remain open. They must be treated as explicit PRD decisions or recorded deferrals, not silently inferred from category priorities.

### 1.1 Cross-category findings

- The eight category boundaries are broadly coherent and should be retained.
- Categories are calculation and strategy ownership boundaries, not separate products or independent projection engines.
- The year-stepped, recursively forkable multi-timeline experience remains the foundational P0 requirement.
- A shared household projection engine must coordinate category-owned calculations and maintain one authoritative state per person, account, year, and scenario path.
- Annual display does not remove the need for month/day precision in underlying rules and events.
- Tax, healthcare, account access, guaranteed income, and portfolio withdrawal calculations must have explicit inputs, outputs, provenance, and effective dates.
- Category Priority 1 lists are individually sensible but collectively too broad to become an unfiltered first-release scope.
- The current persona and competitor documents are useful starting hypotheses, not sufficient validation to close Phase 1.

---

## 2. Consolidated category ownership

The following table is the proposed single source of truth for calculation ownership. It consolidates, rather than replaces, the boundary sections in the category documents.

| Category | Owns | Consumes / supplies | Must not duplicate |
|---|---|---|---|
| **1. Accumulation and savings** | Contributions, savings rates, employer match, contribution-route eligibility, accumulation-stage plan choices, HSA contributions, accumulation-stage fee comparisons | Supplies projected contributions, account funding history, account balances and HSA funding context to the household model and downstream categories | Retirement drawdown policy, tax calculation, healthcare coverage cost, early distribution eligibility |
| **2. Tax optimization** | Federal / supported state income-tax calculations, taxable income, AGI, distinct program-specific MAGI measures, capital-gain treatment, taxability of distributions and benefits, tax effects of conversions / gifts / transfers, withholding and tax reconciliation | Consumes income and gross distribution events from other categories; supplies tax liability, taxable amounts, MAGI measures and tax-payment effects to Categories 5 and 7 and the household projection | Contribution strategy, coverage / subsidy rules, benefit eligibility / amounts, distribution access rules, portfolio withdrawal policy |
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

The PRD should describe a coordinated projection service that invokes category-owned calculations in an explicit order. A practical first-pass sequence is:

1. **Resolve scenario state and dates.** Load the household and person state for the selected timeline and year; apply inherited assumptions, branch overrides, scheduled events, and effective-dated rules.
2. **Resolve work and other income.** Apply Category 3 employment / transition events and Category 6 selected guaranteed-income streams. Include any Category 1 contribution / accumulation effects while the person is working.
3. **Resolve coverage and care costs.** Apply Category 5 coverage status, premiums, cost sharing, HSA-funded qualified costs, and Medicare transition; apply Category 8's user-selected care-cost shock separately from ordinary medical costs.
4. **Resolve account availability and mandatory distributions.** Apply Category 4 access constraints and Category 7 RMD requirements for supported account types. Keep gross distribution requirements distinct from planned spending withdrawals.
5. **Calculate taxes and income-sensitive program effects.** Category 2 calculates relevant taxable income, AGI and program-specific income measures; Category 5 applies Marketplace / IRMAA rules and returns premium / subsidy results; Category 2 handles tax-side reconciliation and tax liability.
6. **Solve the portfolio-funded spending need.** Category 7 applies the selected withdrawal policy, account sourcing, and any required gross-up for taxes to meet the defined spending need, subject to Category 4 availability and Category 2 tax results.
7. **Update balances and outcome measures.** Post contributions, market returns / fees, HSA / healthcare spending, withdrawals, mandatory distributions and other cash flows. Calculate ending balances, spending shortfalls and other outcome measures.
8. **Apply household events and prepare the next year.** Update survivor / ownership / household assumptions for the next period using Category 8 event definitions and Category 6 survivor payment streams. Ensure a death or incapacity event is not treated as the same event.

This is a logical ownership and dependency sequence, not a finalized technical architecture. The PRD / TAD should decide whether implementation uses staged calculations, a service orchestrator, or a bounded iterative solver.

### 3.2 The tax / healthcare / withdrawal feedback loop is a PRD-critical issue

The category documents correctly assign the underlying calculations, but the combined projection can be circular:

- A higher gross retirement-account withdrawal can increase taxable income.
- Taxable income can change federal tax and one or more program-specific MAGI values.
- MAGI may change an ACA premium-tax-credit estimate or later Medicare IRMAA premiums.
- Changed taxes or healthcare premiums alter the household's net spending need.
- The net spending need may require a different gross portfolio withdrawal.

The PRD must therefore define a single annual orchestration rule for this combined calculation. Recommended contract:

- Category 7 supplies candidate gross withdrawals by account type and selected withdrawal policy.
- Category 2 evaluates the tax consequences for the candidate income / distribution set and returns separate taxable income, AGI, program-specific income measures, estimated liability and tax payments.
- Category 5 evaluates healthcare premium / subsidy effects using the explicitly requested income measure and coverage-year rules.
- A shared projection orchestrator repeats the relevant calculations or uses a bounded solver when the changed tax / premium amounts change the funding gap.
- The system records the final converged (or non-converged) assumption set, shows material sensitivity, and never silently presents an unstable estimate as exact.

The product specification must define the convergence approach, iteration limits / tolerance, rounding, fallback behavior, and user-facing disclosure. The category engines should not independently invent their own gross-up loops.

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
| Longevity / care | C8 + C5 + C7 | C8 owns custodial care assumptions; C5 owns ordinary medical coverage; C7 projects portfolio funding under selected horizon / cost shocks. |
| Fees / returns | C1 + C7 | Clearly separate accumulation fees and return assumptions from retirement-stage net returns to avoid double counting. |

### 4.1 Temporal precision: annual timeline, date-precise rules

The user-visible timeline should remain year-stepped, as required by P0. The underlying model nevertheless needs month/day dates or date ranges for rules where the exact date changes eligibility or cost. Examples include:

- Employer separation and Rule-of-55 eligibility year.
- Pension vesting, bonus, equity and plan-election dates.
- COBRA election / payment windows and active-employment coverage end.
- Medicare initial and special enrollment periods; retroactive Part A and HSA contribution eligibility.
- Social Security benefit commencement month and earnings-test period.
- Roth conversion five-tax-year access clocks and qualified-distribution clocks.
- RMD deadlines / account-specific required distribution periods.
- First-death, incapacity, inheritance and policy effective dates.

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

### 5.2 Candidate first-release vertical slice

The following is a proposed coherent baseline for PRD discussion. It deliberately narrows the category catalog:

| Category | Candidate initial capability | Explicitly defer or limit |
|---|---|---|
| **1. Accumulation** | Manual account / balance / contribution inputs; simple future contribution and employer-match assumptions; basic savings-rate and Traditional-vs-Roth contribution comparisons | Complex plan-specific backdoor / mega-backdoor calculations and defined-benefit plan design |
| **2. Tax** | Federal multi-year estimate for common income / deduction cases; taxable distribution and benefit treatment; a common-case Roth conversion comparison; basic gain realization; distinct AGI and program-specific MAGI outputs | Full state-by-state optimization, complex business-sale tax, tax return preparation, advanced entity / trust and specialist tax cases |
| **3. Timing** | Retirement-year comparisons, phased / part-time income, different work-exit dates for two adults, and transition-year one-time cash flows | Automated plan-document interpretation and detailed employment / severance legal analysis |
| **4. Early access** | Taxable / cash bridge, supported Rule-of-55 awareness, governmental 457(b) classification, basic Roth IRA contribution-basis tracking, and rollover-impact warnings | Full exception adjudication, complex SEPP implementation, and unusual rollover histories |
| **5. Healthcare** | Person-specific coverage timeline; user-entered employer / COBRA / Marketplace / Medicare cost inputs; basic pre-Medicare cost model; appropriately bounded ACA / IRMAA estimates; key enrollment warnings | Live plan selection / enrollment, provider-network / formulary ingestion, complete state Medicaid and continuation-coverage screening |
| **6. Guaranteed income** | User-entered SSA estimates at selected start dates; basic worker claiming comparison; work / earnings assumptions; user-entered pension payment quotes and gross income schedules | Full SSA earnings-record formula, advanced auxiliary / survivor sequencing, automated pension calculations and live annuity quoting |
| **7. Withdrawal** | Spending-gap calculation; fixed-real and percentage-of-current-balance policy comparisons; supported basic RMDs; account-type balances / gross withdrawals; tax handoff; user-directed broad allocation / return / inflation / fee assumptions; deterministic sequence / inflation stress cases | Holdings integration, security-level decisions, full tax-lot sourcing, advanced dynamic guardrails, broad Monte Carlo / backtesting commitment |
| **8. Risk / legacy** | User-selected longevity horizon; simple user-entered care-cost shock; basic readiness / beneficiary checklist; first-death scenario only to the extent supported by explicit user-entered survivor cash flows | Automated legal / insurance / Medicaid determinations, estate tax calculation within Category 8, legal document vault / drafting, detailed survivor entitlement automation |

This is a proposed scope baseline, not an approved release decision. The PRD should test it against primary user journeys, development capacity, calculation validation, and counsel's advice.

### 5.3 Dependency-driven scope decisions

Three scope dependencies need explicit resolution before the candidate becomes a committed release:

- **First-death capability:** Category 8 places a basic first-death scenario in its proposed Priority 1, while Category 6 places automated survivor benefit scenarios in Priority 2. Either promote a narrow, validated survivor calculation into the initial scope or limit the first release to user-entered survivor benefit assumptions and clearly label the result. Do not imply statutory entitlement calculations exist when they do not.
- **RMD / inherited-account coverage:** define which owner types, account types and beneficiary classes are supported. Category 7's basic RMD scope is not sufficient to imply comprehensive inherited-account distribution logic. Category 8 should provide beneficiary context; Category 2 handles tax.
- **Tax / healthcare / withdrawal coordination:** an annual projection with withdrawals and income-sensitive healthcare costs is not complete until the feedback loop in Section 3.2 is specified and tested.

### 5.4 Cross-category release sequencing

A recommended sequencing for discussion:

- **Foundation:** household / account / timeline model, deterministic annual cash flow, branching and comparison, provenance / rule framework.
- **Core retirement path:** Category 3 retirement timing + Category 6 user-entered guaranteed income + Category 5 coverage costs + Category 2 common federal tax + Category 7 spending gap / withdrawals.
- **Access and savings levers:** Category 1 contribution scenarios and Category 4 supported early-access screens integrated with the same account model.
- **Resilience extension:** Category 8 longevity, care and first-death scenarios after the supported cross-category survivor data contract is defined.
- **Advanced analysis:** historical backtests / Monte Carlo, advanced guardrails, complex survivor / benefit calculations, richer state rules and integrations.

This sequence is a dependency recommendation, not an engineering estimate or a promise to release in separate versions.

---

## 6. Simulation and outcome semantics

The project has not chosen its initial simulation method. Category 7's work supports a staged recommendation:

- **Baseline requirement:** deterministic annual projection with clearly defined return, inflation, fee, tax, benefit, healthcare and spending assumptions.
- **Initial stress capability:** a small, inspectable set of deterministic adverse sequences / inflation shocks so users can see sequence risk without mistaking a single forecast for certainty.
- **Later analysis candidate:** historical rolling-period backtests and Monte Carlo or another stochastic method after assumptions, data sources, and user interpretation are specified and validated.

The PRD must define what each reported outcome means. At minimum, distinguish:

- Ability to fund essential spending.
- Ability to fund total desired spending.
- Timing and magnitude of a shortfall.
- Portfolio depletion / survival under the modeled assumptions.
- After-tax spendable cash.
- Remaining assets / intended legacy target.
- A stochastic percentile or probability only when the model, sample, horizon, and success condition are shown.

A simulation probability is conditional on the selected model and inputs, not a guarantee for the user. A single “success score” without its definition is not acceptable.

---

## 7. Personas, market, and competitor research readiness

### 7.1 Existing work

The current persona document identifies six plausible segments: 5–10-year pre-retirees, FIRE planners, late starters / catch-up planners, self-employed / small-business owners, analytical DIY optimizers, and couples with different ages or work plans.

The competitor scan names Boldin, ProjectionLab, MaxiFi, Pralana, Empower, provider calculators such as Fidelity, and FIRECalc. It correctly identifies that visuals and what-if planning alone are unlikely to differentiate the product. A possible strategy-discovery layer is recorded as a hypothesis.

### 7.2 Assessment

These documents are **preliminary, not completion evidence** for the Phase 1 market-research requirements. The persona file says its segments are hypotheses; the competitor table is a compact feature / positioning scan and does not establish validated user demand, comparative workflows, accessibility, trust, onboarding, or willingness to pay.

### 7.3 Recommended validation before Phase 1 is declared closed

- Select two primary personas for first-release design; treat the remaining personas as secondary until validated.
- Conduct problem / workflow interviews with conventional pre-retirees and FIRE planners, including couples and one or more self-employed / late-start cases.
- Test whether users understand, want and trust recursively forked timelines versus conventional scenario comparisons.
- Conduct task-based competitor walkthroughs using a common set of retirement questions and scenarios; record workflow quality, calculation transparency, strategy discovery, data burden, and limitations.
- Recheck competitor features and pricing at the time the business-model decision is made. The current document is a dated snapshot, not a durable pricing source.
- Test the proposed differentiation hypothesis against real user problems rather than assuming a strategy catalog is itself a market gap.

---

## 8. Product, regulatory, privacy, and rule-maintenance gates

The PRD should carry forward the preliminary boundary in `research/regulatory_considerations.md` and category-specific safety constraints:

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

The present regulatory note is preliminary product research, not legal advice or a formal legal opinion. Specialist counsel should review actual functionality, marketing, compensation, referrals, and jurisdiction before launch.

---

## 9. PRD readiness: decision register

### 9.1 Decisions required during PRD discovery / approval

1. **Target user and launch promise:** which two or three user journeys are the first-release priority, and which persona is primary?
2. **Release boundary:** which category capabilities are calculated, user-entered / estimated, educational only, or deferred?
3. **Household model:** individual versus couple / dependents, per-person dates, asset ownership, filing status, and survivor scope.
4. **Timeline semantics:** recursive branch inheritance, point-of-divergence behavior, strategy actions, override / undo model, and comparison views.
5. **Temporal precision:** annual display with date-precise events, plus whether selected calculations require monthly cash flows.
6. **Annual calculation orchestration:** order of category calculations, gross / net withdrawal definition, tax / ACA / IRMAA feedback, and non-convergence behavior.
7. **Account model:** tax registration, account / plan distinctions, basis / Roth tranches, access constraints, RMD and inherited-account scope.
8. **Tax scope:** federal calculation baseline, deductions / income supported, state-tax staging and tax-advice boundary.
9. **Healthcare scope:** Marketplace / Medicare estimate depth, plan data source, income-year handling and state coverage boundaries.
10. **Guaranteed-income scope:** SSA statement inputs versus internal calculation, pension quote assumptions, and survivor benefits at launch.
11. **Simulation and outcomes:** deterministic baseline, stress tests, any initial stochastic method, and explicit success / shortfall definitions.
12. **Data strategy:** manual entry first or account aggregation, source refresh, privacy and sensitive-data retention.
13. **Platform and UX:** web / desktop / mobile commitment, progressive disclosure, accessibility and analytical detail.
14. **Business model and advice posture:** free / subscription / freemium and how monetization, marketing, referrals and personalized suggestions are reviewed legally.
15. **Validation plan:** persona interviews, usability tests, competitor walkthroughs, and calculation validation criteria.

### 9.2 Work that can remain deferred to TAD / TDD or later release planning

- Final technical architecture, database / event-storage schema and service boundaries.
- Detailed formula implementation for advanced SSA, pension, annuity, SEPP, state-tax, Medicaid and estate scenarios.
- Account aggregation vendors, bank / brokerage integrations and holdings ingestion.
- Full plan-document ingestion, legal document vault, coverage enrollment and transaction workflows.
- Full historical return dataset selection, capital-market assumptions and Monte Carlo calibration—provided the PRD defines whether these are launch requirements or later capabilities.
- Detailed visual design, component selection, performance budgets and implementation estimates.

Deferral is acceptable only when the PRD states the capability is out of launch scope, defines any user-entered substitute, and does not imply an automated calculation that is not implemented.

---

## 10. Recommended next steps

1. Review this synthesis as a product-level working recommendation, not a set of approved decisions.
2. Resolve the PRD-critical questions and agree a deliberately narrow first-release journey set.
3. Update `decisions_and_hypotheses.md` only when a recommendation is accepted; keep hypotheses visibly provisional.
4. Use the consolidated `implementation_priorities.md` as a planning baseline, then derive PRD requirements and acceptance criteria.
5. Complete persona interviews, competitor walkthroughs and legal / privacy review before declaring Phase 1 fully closed.
6. Start the PRD with the P0 timeline / scenario experience, shared household model, core user journeys, calculation ownership and measurable outcomes.

## 11. Source documents reviewed

- `project/product_vision.md`
- `project/personas_and_market_observations.md`
- `research/strategy_catalog_index.md`
- `research/competitor_landscape.md`
- `research/initial_sources.md`
- `research/regulatory_considerations.md`
- `research/categories/category_01_accumulation.md` through `category_08_risk_protection_legacy.md`
- `planning/decisions_and_hypotheses.md`
- `planning/implementation_priorities.md`
- `planning/open_questions.md`
- `session_handoff.md`

Category documents remain the detailed domain source of truth. This synthesis is the cross-category integration and PRD-readiness layer.
