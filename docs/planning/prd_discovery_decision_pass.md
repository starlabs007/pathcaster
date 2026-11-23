# PRD discovery and decision pass

**Review date:** November 21, 2026  
**Status:** D1–D12 and D14–D17 accepted in part; D13 deferred to a later release; D17 interviews and specialist legal review deferred  
**Scope assumption:** U.S. retirement and tax system

## 1. Executive summary

The project is ready to draft a PRD around a deliberately narrow, end-to-end retirement-planning experience. It is not ready to approve the PRD or commit to implementation scope.

The recommended product is a **user-directed, visual retirement-planning workspace** in which a household creates a baseline plan, forks it into alternative paths at selected years, and compares the effects of work, savings, benefits, healthcare, tax, and withdrawal choices. The primary differentiation hypothesis is not the strategy catalog by itself; it is the combination of contextual strategy explanations, transparent eligibility and trade-offs, and reversible scenario application.

Recommended first-release direction:

- One shared planning model for an individual or two-adult household, with person-specific work, benefit, coverage, and account ownership.
- Manual data entry first; no financial-account aggregation or holdings-level integration.
- An annual, year-stepped primary timeline with recursive scenario branches and date-precise events behind the annual display.
- A coherent core path joining retirement timing, user-entered guaranteed-income estimates, healthcare costs, common-case federal tax estimates, and account-aware portfolio withdrawals.
- Basic savings and early-access inputs needed to make that path credible for both conventional pre-retirees and FIRE planners.
- A deterministic baseline plus a small set of explicit, inspectable stress scenarios; no launch dependency on Monte Carlo or historical backtesting.
- Clear calculation ownership, dated sources, input provenance, uncertainty labels, and a strict no-personalized-investment-advice boundary pending specialist counsel.

D1–D12 and D14–D17 are accepted project-owner decisions (November 23, 2026), with the D17 user-interview and specialist legal-review activities explicitly deferred. D13 is **deferred to a later release**. Competitor workflow research, representative calculation validation, and privacy / security release gates remain in scope; D17's deferred activities are not launch prerequisites under this decision. Persona evidence remains hypothetical and competitor research is a preliminary feature scan.

## 2. Decision summary

| ID | Decision area | Recommended default | Disposition |
|---|---|---|---|
| D1 | Target users and promise | Conventional pre-retirees and FIRE planners; one shared household model; validate both cohorts | **Accepted by project owner — November 23, 2026**; research validation remains open |
| D2 | First-release journeys | Baseline readiness; compare retirement paths; test income sufficiency and downside scenarios | **Accepted by project owner — November 23, 2026** |
| D3 | Household model | Individual and two-adult households; person-level dates and ownership; limited dependent inputs | **Accepted by project owner — November 23, 2026** |
| D4 | Timeline semantics | Recursive branches inherit a point-in-time snapshot; no silent parent-to-child propagation; local overrides and reversible actions | **Accepted by project owner — November 23, 2026** |
| D5 | Time precision | Annual timeline and projections; store month/day event timing and permit month-level treatment in transition years where materially necessary | **Accepted by project owner — November 23, 2026** |
| D6 | Data and accounts | Manual entry first; preserve ownership, tax registration, account / plan distinctions, valuation date and provenance; defer aggregation and holdings-level analysis | **Accepted by project owner — November 23, 2026** |
| D7 | Tax and jurisdiction | Common-case federal estimates with distinct AGI, taxable income and program-specific MAGI; no state income-tax calculation initially; user-entered state-tax cash-flow assumption permitted | **Accepted by project owner — November 23, 2026** |
| D8 | Healthcare | User-entered plan premiums / cost-sharing; bounded federal Marketplace PTC and Medicare premium / IRMAA estimates with dated inputs; no plan recommendations or state-assistance eligibility claims | **Accepted by project owner — November 23, 2026** |
| D9 | Guaranteed income | User-entered SSA statement / official-estimator amounts and administrator pension quotes with dates and key payment terms; defer full SSA formula, automated pension calculations and live annuity shopping | **Accepted by project owner — November 23, 2026** |
| D10 | Withdrawals and RMDs | User-selected fixed-real / percentage-of-current-balance methods and transparent account-order scenarios; validated original-owner lifetime RMD cases only for supported accounts; no automatic optimization or inherited-account engine | **Accepted by project owner — November 23, 2026** |
| D11 | Annual calculation coordination | One shared projection orchestrator for tax, healthcare income measures and gross withdrawals; visible non-convergence status | **Accepted by project owner — November 23, 2026**; algorithm deferred |
| D12 | Simulation and outputs | Deterministic baseline plus explicit stress sequences; define spending and shortfall measures separately | **Accepted by project owner — November 23, 2026** |
| D13 | Survivor / care | First-death / survivor scenarios, longevity modeling and care-cost shocks | **Deferred to a later release by project owner — November 23, 2026**; excluded from initial release |
| D14 | Platform and privacy | Responsive web, desktop-optimized; manual entry, data minimization, export / deletion and security controls | **Accepted by project owner — November 23, 2026**; security / privacy implementation gates remain |
| D15 | Advice and strategy discovery | User-directed education and scenario comparison; contextual eligibility / trade-off explanations; no security selection, personalized allocation, legal / insurance determinations or transactions | **Accepted by project owner — November 23, 2026**; specialist counsel review remains a pre-launch gate |
| D16 | Business model | Defer monetization decision until problem, trust and willingness-to-pay research is stronger; keep portability and trust independent of monetization | **Accepted by project owner — November 23, 2026**; no model selected |
| D17 | Validation and release gates | Test journeys, competitor workflows, representative calculations and privacy / security controls; interview cohorts and obtain specialist legal review later | **Accepted with modifications by project owner — November 23, 2026**; user interviews and specialist legal reviews deferred |

## 3. Target users, promise and launch journeys

### 3.1 Target users and promise (D1)

**Owner disposition — November 23, 2026: ACCEPTED AS WRITTEN.** The project owner accepted the target-user and product-promise recommendation below without changes. This establishes the two cohorts and shared-model direction as a confirmed product decision; it does not establish that the segmentation or demand has been validated through research.

Use two primary research cohorts:

1. **Conventional pre-retirees**, particularly people roughly 5–10 years from a possible work exit who need to coordinate retirement timing, Social Security, pensions, healthcare, taxes and portfolio income.
2. **FIRE / early-retirement planners**, who need longer horizons, bridge funding, pre-Medicare coverage, early-access awareness and sequence-risk analysis.

Treat couples with different ages or work plans as a cross-cutting household use case, not a separate product. Treat analytical DIY users as a desired depth / interaction mode. Late starters and self-employed planners remain secondary test cases.

This does not establish validated segmentation. Research should test whether the two cohorts have distinct jobs-to-be-done, whether one product can serve both without confusing onboarding, and whether the branchable timeline solves a meaningful problem.

**Proposed launch promise:** Help a household understand how alternative retirement decisions change projected cash flows, coverage, taxes and portfolio outcomes, while explaining assumptions and trade-offs—without claiming to predict outcomes or decide for the user.

### 3.2 Three connected first-release journeys (D2)

**Owner disposition — November 23, 2026: ACCEPTED AS WRITTEN.** The project owner accepted all three connected first-release journeys below without changes. This confirms the journey structure, not every capability listed within each journey; detailed feature boundaries, supported calculations and release commitments remain subject to the other decisions and validation gates.

**A — “Can I retire, and when?”** The user enters household members, dates, income, spending, accounts, savings assumptions, coverage costs and available benefit estimates. The app produces a transparent annual baseline and compares alternative work-exit years, phased work and staggered retirement for two adults.

**B — “What changes if I take a different path?”** The user forks the baseline at a selected year, changes assumptions or applies a supported strategy, and compares the descendant with its parent. Initial levers include retirement timing, part-time income, contributions, benefit dates / amounts, healthcare costs and supported withdrawal assumptions. Each change is visible, reversible and attributable to the scenario.

**C — “Can the plan fund my spending under difficult conditions?”** The app coordinates income, healthcare costs, federal tax estimates, supported required distributions and portfolio withdrawals. The user compares essential and desired spending coverage and tests a small number of inspectable adverse return / inflation sequences.

A capability should not be included merely because it appears in a category Priority 1 list. It must have validated inputs, calculation behavior and cross-category handoffs sufficient to produce an honest result.

## 4. Household, timeline and temporal model

### 4.1 Household and people (D3)

**Owner disposition — November 23, 2026: ACCEPTED AS WRITTEN.** The project owner accepted the household-model recommendation below without changes. This confirms individual and two-adult household support with person-level attributes and bounded dependent inputs; it does not approve a broader multi-generation or dependent-planning feature set.

Support an individual and a household with two adults from the start. Each adult needs independent birth date, work / separation / phased-work dates, benefit commencement, income, coverage, account ownership and planning horizon. Allow limited dependent / tax-family inputs where required for federal tax or Marketplace estimates, but do not imply full child, dependent-benefit or multi-generation planning. Keep dependent data to the minimum needed for supported calculations.

Support individually owned assets and clearly identified joint ownership where the calculation can handle it. A household-level balance must not imply both adults own or can access the asset.

### 4.2 Timeline and scenario semantics (D4)

**Owner disposition — November 23, 2026: ACCEPTED AS WRITTEN.** The project owner accepted snapshot-based branching and the associated no-silent-propagation principle. A branch preserves its inherited starting context; parent edits do not unexpectedly rewrite descendants. Strategy changes are explicit, attributable and reversible. Automatic rebase / propagation is deferred for the first release unless research establishes a compelling need.

Preserve the user-designated P0 model: a primary plan with recursively forkable descendants, stepped by calendar year.

Recommended semantics:

- A fork records its parent, branch year and point-in-time assumptions / events inherited.
- The branch shares parent history through the divergence point and has its own assumptions and events thereafter.
- Later edits to a parent do **not** silently rewrite descendants.
- Branch-local overrides take precedence only on that branch and are visibly identified.
- Strategy application creates a reversible scenario action; it does not silently mutate the primary plan.
- Undo / remove action recalculates the affected branch and descendants predictably.
- Comparison shows divergence year, changed assumptions, annual metric deltas and whole-horizon effects.
- A scenario descendant can itself be forked; branching is not limited to one comparison level.

Prefer snapshot inheritance and explicit local changes for the first release. Defer automatic rebase / propagation unless research shows it is essential. Specify how edits before versus after the fork behave.

### 4.3 Temporal precision (D5)

**Owner disposition — November 23, 2026: ACCEPTED AS WRITTEN.** The project owner accepted an annual user-facing timeline and annual projection rows by default, with month/day precision for events that affect eligibility, premiums or benefits. Month-level treatment may be used within a transition year when needed to avoid materially misleading results; a full monthly timeline or monthly cash-flow engine is not required at launch.

Keep the primary interface year-stepped. Store month/day dates or ranges for events whose timing changes eligibility, premiums or benefits: employment separation, coverage end / start, COBRA and Medicare deadlines, Social Security and pension commencement, Roth conversion clocks, RMD deadlines, and first-death / incapacity events.

Use annual projection rows by default. Permit month-level treatment within a transition year when needed to avoid materially misleading results, but do not require a full monthly timeline or monthly cash-flow engine at launch.

## 5. Candidate first-release capability boundary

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

## 6. Data and calculation decisions

### 6.1 Data entry and account model (D6)

**Owner disposition — November 23, 2026: ACCEPTED AS WRITTEN.** The project owner accepted manual entry as the first-release data approach and the account distinctions / metadata below. Account aggregation, credential handling, transaction import and holdings-level analysis are not launch dependencies.

Recommend manual entry first. Account aggregation, credential handling, transaction import and holdings-level analysis are not launch dependencies.

Preserve owner / ownership type, account type, tax registration, plan type where relevant, balance, valuation date and provenance. Distinguish cash from taxable brokerage; capture aggregate basis only when a supported tax calculation needs it. Distinguish tax-deferred workplace plans from traditional IRAs and preserve 401(k), 403(b), governmental 457(b) and other plan types where access differs. Keep Roth IRA and designated Roth workplace accounts distinct, and keep HSA assets separate from general portfolio spending. Track contribution / conversion basis and rollover events only where needed for supported early-access calculations.

Treat pensions and annuities as income streams / payment contracts, not interchangeable portfolio balances. Do not infer tax or access treatment for unsupported assets.

### 6.2 Tax and jurisdiction (D7)

**Owner disposition — November 23, 2026: ACCEPTED AS WRITTEN.** The project owner accepted common-case federal income-tax estimates for the initial release, with effective-dated thresholds and distinct taxable income, AGI and program-specific MAGI measures. State income tax and state-specific tax rules will not be calculated initially. Users may enter a state-tax cash-flow assumption; the app must clearly disclose that state tax is not modeled rather than silently treating it as zero. Tax projections are not tax-return preparation, filing advice or a tax opinion; complex business-sale, trust, entity and multi-jurisdiction cases remain outside the supported scope.

Recommend common-case federal income-tax estimates in the initial release, with effective-dated thresholds and distinct taxable income, AGI and program-specific MAGI measures. Do not calculate state income tax initially. State / ZIP may be captured for coverage costs or supported Marketplace inputs, but the product must say state tax and state-specific programs are not modeled. Allow a user-entered state-tax cash-flow assumption rather than silently treating state tax as zero.

Tax projections are not return preparation, filing advice or a tax opinion. Complex business-sale, trust, entity and multi-jurisdiction cases remain out of scope.

### 6.3 Healthcare (D8)

**Owner disposition — November 23, 2026: ACCEPTED AS WRITTEN.** The project owner accepted user-entered plan premiums and cost-sharing as the foundation, bounded federal Marketplace premium-tax-credit estimates only when required household, coverage-year, location, premium, benchmark and income inputs are available, and Medicare eligibility / enrollment-window / dated base-premium / IRMAA estimates with the income lookback represented. The product will not recommend plans, ingest provider networks or formularies, submit enrollment, or imply comprehensive state-assistance eligibility. Missing benchmark or plan data must be disclosed as incomplete rather than inferred.

Use user-entered plan premiums and cost-sharing for employer, spouse, COBRA, Marketplace and Medicare scenarios. A federal Marketplace premium-tax-credit estimate may be offered only when household, coverage-year, location, premium, benchmark-premium and Category 2 income inputs are available. Missing benchmark / plan data must be labelled incomplete, not filled with invented local values.

Model Medicare eligibility, key enrollment windows, dated base premiums and IRMAA. Keep coverage year distinct from tax year and preserve the Medicare income lookback. Do not recommend plans, ingest networks / formularies, submit enrollment or imply comprehensive state-assistance eligibility.

### 6.4 Social Security, pension and annuity income (D9)

**Owner disposition — November 23, 2026: ACCEPTED AS WRITTEN.** The project owner accepted user-entered SSA statement / official-estimator amounts for relevant claiming dates and administrator-provided pension quotes as the first-release source of benefit and pension estimates. The app will preserve estimate / source dates and key assumptions, compare common worker claiming paths only when dated amounts are available, and defer a full internal Social Security formula, automated pension actuarial calculations, live annuity quotes and product recommendations. Advanced auxiliary, divorced-spouse and survivor calculations remain separate scope decisions.

Use user-entered SSA statement / official-estimator figures for relevant claiming dates, recording estimate date and future-earnings assumptions. Compare common worker claiming paths only where dated amounts are available; do not implement the full SSA earnings-record / PIA formula initially.

Use administrator pension quotes as user-entered facts. Preserve start date, gross amount, survivor form / percentage, COLA assumption and source date. Do not present a generic formula as a plan's official calculation. Defer live annuity quotes, issuer ranking and product recommendations.

### 6.5 Withdrawals and RMD scope (D10)

**Owner disposition — November 23, 2026: ACCEPTED AS WRITTEN.** The project owner accepted user-selected withdrawal policies rather than an app-selected “best” strategy; comparison of fixed-real and percentage-of-current-balance methods; transparent account-order scenarios without universal-optimality claims or automatic tax optimization; and calculated RMDs limited to validated original-owner lifetime cases for explicitly supported account types and effective-dated rules. Gross required distributions must remain distinct from spending need and taxable amount. Clearly labelled user-entered distributions may substitute for unsupported calculated cases. Inherited-account, non-spouse beneficiary, complex spouse and specialized plan-exception cases are not implied to be supported and require a separate supported-case matrix and regression suite.

Support user-selected policies, not an app-selected “best” strategy. Compare fixed-real and percentage-of-current-balance withdrawals. Allow transparent account-order scenarios, but do not claim one order is universally optimal or automatically optimize tax outcomes.

Limit calculated RMDs to validated original-owner lifetime cases for explicitly supported account types and effective-dated rules. Keep gross required distribution separate from spending need and taxable amount. A user-entered distribution may substitute for an unsupported case if clearly labelled. Do not imply inherited-account coverage: inherited IRAs / plans, non-spouse beneficiaries, complex spouse cases and specialized plan exceptions need a separate supported-case matrix and regression suite.

### 6.6 Annual projection orchestration (D11)

**Owner disposition — November 23, 2026: ACCEPTED AS WRITTEN.** The project owner accepted the shared annual projection orchestration contract and its non-convergence behavior below. Numerical solver details remain deferred to TAD / TDD and must be selected only after representative calculation tests exist.

The shared projection layer—not individual category modules—must coordinate the circular dependency among gross withdrawals, federal tax, Marketplace / IRMAA income measures, healthcare premiums / subsidies and the portfolio-funded spending gap.

The PRD should define this observable contract:

1. Resolve timeline state, inherited assumptions, dated events and rule versions.
2. Apply work income, contributions and selected guaranteed-income streams.
3. Resolve coverage and healthcare costs; apply separate user-selected custodial-care shocks.
4. Determine account availability and supported mandatory distributions.
5. Calculate tax and program-specific income measures, respecting coverage-year / tax-year and Medicare lookback timing.
6. Calculate candidate gross withdrawals and account-type sourcing.
7. Recalculate tax and income-sensitive healthcare effects when withdrawals change relevant income.
8. Stop only when the defined stability tolerance is met or a bounded iteration limit is reached; then post balances and outcomes.

Numerical tolerance, iteration cap, solver choice, rounding and payment ordering belong in TAD / TDD after representative tests exist. The result must retain its calculation status and input set.

**Non-convergence:** never label an unstable calculation as exact or silently use an arbitrary last iteration. Flag the year, explain what did not stabilize, and show a labelled provisional range / conservative shortfall treatment or ask the user to simplify assumptions. A non-converged result must not trigger an unqualified “plan succeeds” conclusion.

### 6.7 Simulation and outcome semantics (D12)

**Owner disposition — November 23, 2026: ACCEPTED AS WRITTEN.** The project owner accepted the deterministic annual projection and inspectable stress-case approach, the separate outcome definitions, and the exclusion of opaque success scores. Monte Carlo, stochastic success probabilities and rolling historical backtests are not launch dependencies; any future probability output requires explicit model and success-definition disclosures.

Launch with a deterministic annual projection and a small named library of inspectable stress cases, such as an adverse early-retirement return sequence and an inflation shock. Show which years and assumptions changed. Do not make Monte Carlo, stochastic success probabilities or rolling historical backtests a launch dependency.

Define outcomes separately:

- **Essential-spending coverage:** modeled after-tax cash available for essential expenses divided by essential expenses; show the dollar gap below 100%.
- **Desired-spending coverage:** modeled after-tax cash available for the full user-defined spending target divided by that target; show discretionary shortfall separately where possible.
- **Annual shortfall:** spending requirement not funded by after-tax cash and supported, available withdrawal resources; separate essential and discretionary shortfalls.
- **After-tax spendable cash:** cash after modeled taxes and required household costs; withholding is a payment against tax liability, not a second tax expense. Show gross distributions and taxable amounts separately.
- **Portfolio depletion:** first year the supported investable portfolio modeled for withdrawals is exhausted. Do not imply home equity or unmodeled assets are automatically available.
- **Ending assets / legacy target:** assets remaining under selected assumptions compared with an optional user-entered target; not a legal inheritance or after-tax estate estimate.

Do not collapse outcomes into an opaque success score. Any future probability must disclose model, assumptions, sample / horizon and success definition.

## 7. Survivor, care and advice boundaries

### 7.1 First-death, survivor and care scope (D13)

**Owner disposition — November 23, 2026: DEFERRED TO A LATER RELEASE.** The initial release will not include first-death / survivor scenario projections, survivor-benefit or pension-survivor calculations, modeled longevity scenarios, or care-cost shocks. These capabilities are deferred as a coordinated scope area rather than partially implemented across categories.

For the initial release, do not imply that the projection adjusts household income, taxes, healthcare coverage, account access or withdrawals after a death or incapacity event. Do not calculate survivor entitlement or model long-term-care funding. A lightweight educational readiness / beneficiary checklist may be considered only if it does not imply legal conclusions or substitute for the deferred calculations.

Revisit D13 after the initial release has been validated with users and the team can define and test the cross-category data contract spanning Category 8 events, Category 6 survivor income, Category 5 coverage, Category 2 tax, and Category 7 assets / withdrawals. Any later-release scope requires representative survivor and care cases, effective-dated rule validation where applicable, and specialist legal / elder-care review.

### 7.2 Investment, tax, insurance and legal posture (D15)

**Owner disposition — November 23, 2026: ACCEPTED AS WRITTEN.** The project owner accepted the user-directed education and scenario-comparison boundary, the prohibited activities below, and the contextual strategy-discovery workflow. Acceptance establishes product direction; it does not establish regulatory clearance or replace specialist counsel review.

Users choose broad asset-class assumptions and compare hypothetical outcomes. Do not select securities, produce personalized investment allocations, give buy / sell recommendations, manage accounts, execute trades or custody assets. Do not automatically choose account sources or strategy actions as if the app knows the user's best decision. Do not prepare tax returns, provide tax / legal opinions, recommend insurance / annuity products, submit coverage applications, draft legal documents, change beneficiaries / titles or adjudicate Medicaid eligibility.

Strategy discovery explains why a strategy may be relevant, its eligibility gates, missing facts, risks, trade-offs, timing and sources; the user chooses whether to apply it. Specialist securities / investment, tax, insurance and elder-law review of actual functionality, marketing, compensation and referrals is a pre-launch gate. Disclaimers alone do not settle regulatory status.

### 7.3 Strategy-discovery workflow

Surface a potentially relevant strategy from transparent user-entered facts; explain why it surfaced and which conditions are met / unmet / unknown; show trade-offs, risks, timing and sources; let the user choose whether to explore; and make application a separate, reversible scenario action with visible projected deltas. Do not call a strategy “best,” imply guaranteed savings or auto-apply it.

## 8. Platform, privacy and business model

### 8.1 Platform proposal (D14)

**Owner disposition — November 23, 2026: ACCEPTED AS WRITTEN.** Use a responsive web application with a desktop-optimized planning canvas. Support viewing and basic review on smaller screens, but do not commit to native mobile / desktop applications or equivalent mobile editing for the initial release. Validate timeline legibility, accessibility and scenario management on tablet / phone.

### 8.2 Data minimization

Before real household financial data is used, define and test data inventory / purpose, encryption in transit and at rest, access controls, export, deletion, retention, backups, incident response, and third-party integration / telemetry policy. Distinguish user-entered, imported, administrator-supplied, government-rule-derived and app-estimated values. These are mandatory privacy / security release gates, not claims that the controls are already implemented or independently audited.

Do not collect account credentials, full account numbers, beneficiary tax identifiers or detailed diagnoses / health records for ordinary planning. Limit health assumptions to coverage and spending inputs required by the model.

### 8.3 Business model (D16)

**Owner disposition — November 23, 2026: ACCEPTED AS WRITTEN.** Defer choosing among free / open-source, subscription, freemium or another model until user interviews, usability work and competitor pricing / packaging walkthroughs provide stronger evidence about the problem, trust, perceived value and willingness to pay. Keep data portability and user trust independent of monetization. This accepts the deferral, not any particular business model or a commitment to conduct a specific pricing experiment before further product discovery.

## 9. Validation and release gates (D17)

**Owner disposition — November 23, 2026: ACCEPTED WITH MODIFICATIONS.** The project owner accepts the remaining validation and release-gate recommendations below. Interviews with target users and specialist legal reviews are explicitly deferred to a later phase; they are not current PRD-approval or initial-release gates under this decision. This deferral does not waive mandatory privacy / security controls before real customer data is used, nor does it authorize regulated advice or activities outside the accepted D15 product boundary.

**Deferred to a later phase**

- Interview conventional pre-retirees and FIRE planners about concrete recent retirement decisions; include couples with different ages / work plans. Include late-starter or self-employed cases as later scope stress tests.
- Complete specialist legal review of investment / tax / insurance / elder-law boundaries, functionality, marketing, compensation and referrals. Revisit before expanding functionality, making claims, establishing compensation / referral arrangements, or engaging in activities that require legal clearance.

**Accepted validation and release work**

- Test baseline creation and recursive fork / compare tasks against familiar scenario approaches through product / usability evaluation that does not require formal target-user interviews.
- Conduct consistent competitor walkthroughs for onboarding, data burden, scenario handling, transparency, strategy discovery, accessibility and pricing; recheck pricing when it informs a business decision.
- Build reference cases for an individual, a two-adult household, staggered retirement, early retirement / pre-Medicare coverage, taxable and tax-advantaged assets, withdrawal-driven tax / premium interaction, and supported RMD cases. Do not include first-death / survivor cases while D13 remains deferred.
- Validate formulas and calculation boundaries against dated primary sources and documented test fixtures; use qualified domain reviewers where available without treating specialist legal review as an immediate gate.
- Regression-test effective-date transitions and annual tax / benefit / premium updates.
- Keep unsupported cases visible; do not substitute generic values for missing plan, state or account facts.
- Accept launch journeys, scope limits, branch semantics and household / account support matrix.
- Approve annual tax / healthcare / withdrawal orchestration and non-convergence behavior.
- Approve definitions of coverage, shortfall, depletion and ending assets.
- Complete privacy, security, export / deletion and retention requirements before real customer data is used.

**Proposed product measures (targets to be set after research):** baseline completion rate and time; scenario creation / comparison / reversal; understanding of assumptions and limitations; correct interpretation of coverage / shortfall / depletion; data-entry abandonment and unsupported-input frequency; trust and decision usefulness.

## 10. Open-question crosswalk

This pass proposes directions; it does **not** resolve the existing questions. The question register remains authoritative until the project owner accepts a recommendation and the decision log records it.

| Existing question(s) | Proposed treatment | PRD treatment |
|---|---|---|
| 1, 2, 6, 10, 51 | Validate two cohorts, three journeys, recursive scenario semantics and strategy-discovery value | Must resolve or explicitly defer before PRD approval |
| 3, 47 | Common-case federal estimate; no state income-tax engine initially; capture location for supported coverage inputs | Must resolve |
| 4, 50 | Manual entry first; no aggregation; define privacy / retention / export / deletion before real data | Must resolve |
| 5, 26, 31 | User-directed broad asset-class assumptions; no security selection or personalized allocation | Must resolve with counsel review |
| 7 | Specialist counsel reviews product behavior, marketing, compensation and referrals | Pre-launch legal gate |
| 9, 18, 19, 35, 46 | D3 household structure accepted; D13 defers first-death / survivor projections and related cross-category calculations to a later release | Household structure accepted; survivor / first-death scope deferred; advanced survivor benefit calculations remain out of initial scope |
| 11–16 | User-entered plan costs; bounded federal PTC / Medicare estimates; defer state assistance and plan-level integration | Accept as limitation or defer |
| 17, 20–22 | SSA statement inputs and pension quotes; defer full SSA formula, automated pension calculations, live annuity quotes and QLAC engine | Accept as limitation or defer |
| 23, 32–34 | D13 defers modeled longevity scenarios and care-cost shocks to a later release; no actuarial defaults, local care datasets or detailed caregiver modeling in initial release | Deferred by project owner; revisit after initial-release validation and cross-category calculation design |
| 24–30, 41, 44, 48, 52 | Selected withdrawal methods; original-owner RMD only; shared bounded orchestration; deterministic baseline / stress; explicit outcomes | Must resolve or explicitly defer |
| 36–40 | Education and checklists; defer insurance recommendations, legal / Medicaid determinations and complex estate / state rules | Accept as limitation or defer |
| 42–45, 49 | Snapshot branch semantics, date-precise events, explicit account matrix, effective-dated rules and reference / regression tests | Resolve at PRD level; detailed implementation in TAD / TDD |

## 11. Recommended decision sequence

1. Owner review: accept, revise, reject or explicitly defer D1–D17. No proposal becomes a confirmed requirement until explicitly accepted; deferrals must state exclusions and revisit conditions.
2. Scope lock: agree launch journeys, household / account boundary, supported calculations, exclusions and user-entered substitutes.
3. UX definition: specify baseline creation, fork / inherit / override / undo / compare, and progressive disclosure.
4. Calculation contract: specify stage order, ownership, tax / ACA / IRMAA feedback, output semantics and non-convergence handling.
5. Validation: conduct competitor walkthroughs, representative calculations and privacy / security review; defer target-user interviews and specialist legal reviews to a later phase as recorded in D17.
6. PRD drafting: convert accepted decisions into requirements, user stories, measurable acceptance criteria and explicit non-goals. Defer engineering estimates until the PRD is stable.

## 12. Source documents reviewed

- docs/session_handoff.md and docs/README.md
- docs/project/product_vision.md
- docs/project/personas_and_market_observations.md
- docs/research/strategy_catalog_index.md and docs/research/initial_sources.md
- docs/research/competitor_landscape.md
- docs/research/regulatory_considerations.md
- Category research files 01–08 under docs/research/categories/
- docs/planning/cross_category_synthesis.md
- docs/planning/implementation_priorities.md
- docs/planning/decisions_and_hypotheses.md
- docs/planning/open_questions.md

This is a product discovery synthesis. It does not independently re-verify current tax / benefit rules, competitor pricing, regulatory status or state-law requirements. Refresh those sources before user-facing calculations or launch approval.
