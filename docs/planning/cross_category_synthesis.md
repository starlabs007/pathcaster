# Cross-category synthesis and PRD-readiness review

**Review date:** November 21, 2026  
**Status:** Working synthesis. Its PRD decision items have since been dispositioned as D1–D17 (canonical text in [`decisions_and_hypotheses.md`](decisions_and_hypotheses.md)); the lasting content is the integration reference in §2–§4, the candidate capability boundary in §5.2 and §9.2. Recommendations not adopted by a decision are not approved product decisions.  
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

**Status update (November 23, 2026):** this assessment is the November 21 record. Items 1–5 and the open areas named in the readiness judgment have since been dispositioned as D1–D17. Item 6 is partly accepted and partly deferred by D17: competitor walkthroughs and product / usability evaluation proceed, and formal interviews are deferred to a later phase. D18 then closed Phase 1 with these items carried forward.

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

**Status:** D11 is the accepted annual projection contract; its canonical stage order and non-convergence rules are in [`decisions_and_hypotheses.md`](decisions_and_hypotheses.md). The list below is kept because it maps each stage to its category owners. Under D13, the Category 8 care-cost shock (step 3) and survivor / household events (step 8) are deferred to a later release.

1. **Resolve scenario state and dates.** Load the household and person state for the selected timeline and year; apply inherited assumptions, branch overrides, scheduled events, and effective-dated rules.
2. **Resolve work and other income.** Apply Category 3 employment / transition events and Category 6 selected guaranteed-income streams. Include any Category 1 contribution / accumulation effects while the person is working.
3. **Resolve coverage and care costs.** Apply Category 5 coverage status, premiums, cost sharing, HSA-funded qualified costs, and Medicare transition; apply Category 8's user-selected care-cost shock separately from ordinary medical costs.
4. **Resolve account availability and mandatory distributions.** Apply Category 4 access constraints and Category 7 RMD requirements for supported account types. Keep gross distribution requirements distinct from planned spending withdrawals.
5. **Calculate taxes and income-sensitive program effects.** Category 2 calculates relevant taxable income, AGI and program-specific income measures; Category 5 applies Marketplace / IRMAA rules and returns premium / subsidy results; Category 2 handles tax-side reconciliation and tax liability.
6. **Solve the portfolio-funded spending need.** Category 7 applies the selected withdrawal policy, account sourcing, and any required gross-up for taxes to meet the defined spending need, subject to Category 4 availability and Category 2 tax results.
7. **Update balances and outcome measures.** Post contributions, market returns / fees, HSA / healthcare spending, withdrawals, mandatory distributions and other cash flows. Calculate ending balances, spending shortfalls and other outcome measures.
8. **Apply household events and prepare the next year.** Update survivor / ownership / household assumptions for the next period using Category 8 event definitions and Category 6 survivor payment streams. Ensure a death or incapacity event is not treated as the same event.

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

### 5.3 Dependency-driven scope decisions

Three scope dependencies need explicit resolution before the candidate becomes a committed release:

- **First-death capability:** Category 8 places a basic first-death scenario in its proposed Priority 1, while Category 6 places automated survivor benefit scenarios in Priority 2. Either promote a narrow, validated survivor calculation into the initial scope or limit the first release to user-entered survivor benefit assumptions and clearly label the result. Do not imply statutory entitlement calculations exist when they do not. *(Deferred by D13: no first-death / survivor projections in the initial release.)*
- **RMD / inherited-account coverage:** define which owner types, account types and beneficiary classes are supported. Category 7's basic RMD scope is not sufficient to imply comprehensive inherited-account distribution logic. Category 8 should provide beneficiary context; Category 2 handles tax. *(Bounded by D10: validated original-owner lifetime cases only; the supported-case matrix remains open, see Q44.)*
- **Tax / healthcare / withdrawal coordination:** an annual projection with withdrawals and income-sensitive healthcare costs is not complete until the feedback loop in Section 3.2 is specified and tested. *(Contract accepted as D11; representative calculation tests remain required.)*

### 5.4 Cross-category release sequencing

Maintained in [`implementation_priorities.md` §2](implementation_priorities.md#2-cross-category-sequencing-recommendation).

---

## 6. Simulation and outcome semantics

Settled by **D12**: launch with a deterministic annual projection and a small named library of inspectable stress cases; Monte Carlo, stochastic success probabilities and rolling historical backtests are not launch dependencies. D12 also defines essential- and desired-spending coverage, annual shortfall, after-tax spendable cash, portfolio depletion and ending assets / legacy target as separate measures, with no opaque success score. Any future probability output must disclose its model, assumptions, sample / horizon and success definition. See the decision log for the canonical text.

---

## 7. Personas, market, and competitor research readiness

### 7.1 Existing work

The current persona document identifies six plausible segments: 5–10-year pre-retirees, FIRE planners, late starters / catch-up planners, self-employed / small-business owners, analytical DIY optimizers, and couples with different ages or work plans.

The competitor scan names Boldin, ProjectionLab, MaxiFi, Pralana, Empower, provider calculators such as Fidelity, and FIRECalc. It correctly identifies that visuals and what-if planning alone are unlikely to differentiate the product. A possible strategy-discovery layer is recorded as a hypothesis.

### 7.2 Assessment

These documents are **preliminary, not completion evidence** for the Phase 1 market-research requirements. The persona file says its segments are hypotheses; the competitor table is a compact feature / positioning scan and does not establish validated user demand, comparative workflows, accessibility, trust, onboarding, or willingness to pay.

### 7.3 Recommended validation — status

The November 21 recommendations, with their status under the D-decisions:

- Select two primary personas for first-release design — **done by D1** (conventional pre-retirees and FIRE planners); the others remain secondary test cases.
- Conduct problem / workflow interviews with conventional pre-retirees and FIRE planners, including couples and self-employed / late-start cases — **deferred to a later phase by D17**.
- Test whether users understand, want and trust recursively forked timelines versus conventional scenario comparisons — **accepted under D17** as product / usability evaluation without formal target-user interviews.
- Conduct task-based competitor walkthroughs using a common set of retirement questions and scenarios — **accepted under D17**.
- Recheck competitor features and pricing when the business-model decision is made — **carried forward by D16 and D17**; the current competitor document is a dated snapshot.
- Test the differentiation hypothesis against real user problems — **open**; depends on the deferred interviews.

Phase 1 was closed by **D18** on November 23, 2026, with these validation items carried forward.

---

## 8. Product, regulatory, privacy, and rule-maintenance gates

**Status:** D15 sets the advice and strategy-discovery boundary and D14 the privacy / data requirements. D17 defers specialist legal review to a later phase (revisit before expanding functionality, making claims, establishing compensation / referral arrangements or engaging in activities requiring legal clearance); D15 separately describes specialist review as a pre-launch gate; **D19** resolves the timing (required before public launch, marketing / public claims, monetization or compensation / referral arrangements). The list below is kept as the cross-category gate checklist.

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

The present regulatory note is preliminary product research, not legal advice or a formal legal opinion. Specialist counsel should review actual functionality, marketing, compensation, referrals, and jurisdiction; see D15 and D17 for the current timing.

---

## 9. PRD readiness: decision register

### 9.1 Decisions required during PRD discovery / approval — status

Each decision area from the November 21 register now maps to a recorded decision:

| # | Decision area | Recorded as | Still open |
|---|---|---|---|
| 1 | Target user and launch promise | D1, D2 | Cohort validation (deferred interviews, D17) |
| 2 | Release boundary | D2; per-category limits in D6–D10, D13 | Detailed capability matrix (Q1, Q2) |
| 3 | Household model | D3; survivor scope deferred by D13 | — |
| 4 | Timeline semantics | D4 | Rebase / refresh and conflict UX |
| 5 | Temporal precision | D5 | Event catalog |
| 6 | Annual calculation orchestration | D11 | Solver parameters (TAD / TDD) |
| 7 | Account model | D6, D10 | Supported account / plan matrix; RMD case matrix |
| 8 | Tax scope | D7 | — |
| 9 | Healthcare scope | D8 | Benchmark data maintenance; source governance |
| 10 | Guaranteed-income scope | D9; survivor benefits deferred by D13 | Advanced household benefit cases (Q18) |
| 11 | Simulation and outcomes | D12 | — |
| 12 | Data strategy | D6, D14 | Technical controls, retention periods, vendors |
| 13 | Platform and UX | D14 | Progressive disclosure and timeline UX balance (Q6) |
| 14 | Business model and advice posture | D16, D15 | Business model choice (legal review timing set by D19) |
| 15 | Validation plan | D17, D19 | Deferred interviews; legal review before public launch (D19) |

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

Superseded. The current next step is maintained in `docs/session_handoff.md`.

## 11. Source documents reviewed (as of November 21, 2026)

- `project/product_vision.md`
- `project/personas_and_market_observations.md`
- `research/strategy_catalog_index.md`
- `research/competitor_landscape.md`
- `research/initial_sources.md` (since redistributed into the documents that cite its sources)
- `research/regulatory_considerations.md`
- `research/categories/category_01_accumulation.md` through `category_08_risk_protection_legacy.md`
- `planning/decisions_and_hypotheses.md`
- `planning/implementation_priorities.md`
- `planning/open_questions.md`
- `session_handoff.md`

Category documents remain the detailed domain source of truth. This synthesis is the cross-category integration and PRD-readiness layer.
