# Decisions, hypotheses, and recommendations

This log separates user-designated requirements from working hypotheses and recommendations. It is intentionally conservative: an exploratory recommendation is not treated as an accepted decision.

## Confirmed product decisions — November 23, 2026

- **D11 — Annual calculation coordination (accepted as written):** Use one shared projection layer—not independent category-level calculation loops—to coordinate gross withdrawals, federal tax, Marketplace / IRMAA income measures, healthcare premiums / subsidies and the portfolio-funded spending gap. The annual contract resolves timeline state, inherited assumptions, dated events and rule versions; applies work income, contributions and selected guaranteed-income streams; resolves coverage / healthcare costs and user-selected custodial-care shocks; determines account availability and supported mandatory distributions; calculates tax and program-specific income measures with coverage-year / tax-year and Medicare lookback timing; calculates candidate gross withdrawals and account-type sourcing; then recalculates tax and income-sensitive healthcare effects when withdrawals change relevant income. The process stops only when a defined stability tolerance is met or a bounded iteration limit is reached, after which balances and outcomes are posted. Results retain calculation status and the input set. Non-convergence must be visible and explained for the affected year; the app must not label an unstable result exact or silently use an arbitrary last iteration. It must show a labelled provisional range / conservative shortfall treatment or ask the user to simplify assumptions, and a non-converged result cannot support an unqualified “plan succeeds” conclusion. Numerical tolerance, iteration cap, solver choice, rounding and payment ordering are deferred to TAD / TDD after representative tests.

- **D10 — Withdrawals and RMD scope (accepted as written):** Support user-selected withdrawal policies rather than an app-selected “best” strategy. Compare fixed-real and percentage-of-current-balance methods and allow transparent account-order scenarios without claiming one order is universally optimal or automatically optimizing tax outcomes. Calculate RMDs only for validated original-owner lifetime cases and explicitly supported account types under effective-dated rules. Keep gross required distributions distinct from spending need and taxable amount. A clearly labelled user-entered distribution may substitute for an unsupported calculated case. Do not imply inherited-account coverage: inherited IRAs / plans, non-spouse beneficiaries, complex spouse cases and specialized plan exceptions require a separate supported-case matrix and regression suite.

- **D9 — Guaranteed income (accepted as written):** Use user-entered Social Security Administration statement / official-estimator amounts for relevant claiming dates, preserving the estimate date and future-earnings assumptions. Compare common worker claiming paths only when dated amounts are available; do not implement the full SSA earnings-record / primary insurance amount formula initially. Use administrator-provided pension quotes as user-entered facts and preserve start date, gross payment amount, survivor form / percentage, COLA assumption and source date; do not substitute a generic formula for a plan's official calculation. Defer automated pension actuarial calculations, live annuity quotes, issuer ranking and product recommendations. Advanced auxiliary, divorced-spouse and survivor benefit calculations remain separate scope decisions.

- **D8 — Healthcare (accepted as written):** Use user-entered premiums and cost-sharing for employer, spouse, COBRA, Marketplace and Medicare coverage scenarios. Offer a federal Marketplace premium-tax-credit estimate only when the necessary household, coverage-year, location, premium, benchmark-premium and Category 2 income inputs are available; disclose incomplete inputs and never invent local benchmark / plan values. Model Medicare eligibility, key enrollment windows, dated base premiums and IRMAA, preserving the coverage year, tax year and Medicare income lookback as distinct timing concepts. Do not recommend plans, ingest provider networks / formularies, submit enrollment or imply comprehensive state-based Marketplace, Medicaid, Medicare Savings Program or other state-assistance eligibility. Detailed source / update governance and privacy requirements remain open.

- **D7 — Tax and jurisdiction (accepted as written):** Provide common-case federal income-tax estimates in the initial release, using effective-dated thresholds and keeping taxable income, AGI and program-specific MAGI measures distinct. Do not calculate state income tax initially. State / ZIP may be captured for coverage costs or supported Marketplace inputs, but the product must clearly disclose that state tax and state-specific programs are not modeled. Permit a user-entered state-tax cash-flow assumption rather than silently treating state tax as zero. Tax projections are not tax-return preparation, filing advice or a tax opinion. Complex business-sale, trust, entity and multi-jurisdiction cases remain out of scope.

- **D6 — Data entry and account model (accepted as written):** Use manual entry first; account aggregation, credential handling, transaction import and holdings-level analysis are not launch dependencies. Preserve owner / ownership type, account type, tax registration, plan type where relevant, balance, valuation date and provenance. Distinguish cash from taxable brokerage; capture aggregate basis only when a supported tax calculation needs it. Distinguish tax-deferred workplace plans from traditional IRAs and preserve 401(k), 403(b), governmental 457(b) and other plan types where access differs. Keep Roth IRA and designated Roth workplace accounts distinct, and keep HSA assets separate from general portfolio spending. Track contribution / conversion basis and rollover events only where needed for supported early-access calculations. Treat pensions and annuities as income streams / payment contracts, not interchangeable portfolio balances. Do not infer tax or access treatment for unsupported assets. Detailed field definitions and the exact supported account / plan matrix remain to be specified and validated.

- **D5 — Time precision (accepted as written):** Keep the primary interface year-stepped and use annual projection rows by default. Store month/day dates or ranges for events whose timing changes eligibility, premiums or benefits, including employment separation, coverage start / end, COBRA and Medicare deadlines, Social Security and pension commencement, Roth conversion clocks, RMD deadlines, and first-death / incapacity events. Permit month-level treatment within a transition year when needed to avoid materially misleading results. Do not require a full monthly timeline or monthly cash-flow engine at launch. The specific event catalog and calculation rules still need to be validated and specified by domain.

- **D4 — Timeline and scenario semantics (accepted as written):** Preserve the primary plan with recursively forkable, calendar-year-stepped descendants. Each fork records its parent, branch year and point-in-time assumptions / events inherited. It shares the parent's history through the divergence point and has its own assumptions and events thereafter. Later edits to a parent do **not** silently rewrite existing descendants. Branch-local overrides take precedence only on that branch and are visibly identified. Applying a strategy creates an explicit, attributable and reversible scenario action rather than silently mutating the primary plan; undo / removal recalculates the affected branch and descendants predictably. Comparisons expose the divergence year, changed assumptions, annual metric deltas and whole-horizon effects. Descendants may themselves be forked. Prefer snapshot inheritance and explicit local changes for the first release; defer automatic rebase / propagation unless research demonstrates it is essential. The detailed UX for intentionally refreshing/rebasing a descendant, conflict handling, and the exact treatment of parent edits before versus after a fork remain to be specified in product design.

- **D3 — Household model (accepted as written):** Support an individual and a household with two adults from the start. Each adult has independent birth date, work / separation / phased-work dates, benefit commencement, income, coverage, account ownership and planning horizon. Allow limited dependent / tax-family inputs only where required for supported federal tax or Marketplace estimates; do not imply full child, dependent-benefit or multi-generation planning. Support individually owned assets and clearly identified joint ownership only where calculations can handle it; a household-level balance must not imply both adults own or can access the asset. **Acceptance confirms the supported household structure and boundaries, not detailed survivor-benefit or first-death calculations, which remain separate decisions.**

- **D2 — First-release journeys (accepted as written):** Organize the first-release product around three connected user journeys: (A) **Retirement readiness — “Can I retire, and when?”** Build a transparent annual baseline and compare alternative work-exit timing, phased work and staggered retirement for two adults; (B) **Scenario exploration — “What changes if I take a different path?”** Fork a baseline at a selected year, change assumptions or apply a supported strategy, and compare the scenario with its parent, with visible and reversible changes; and (C) **Retirement sustainability — “Can the plan fund my spending under difficult conditions?”** Coordinate income, healthcare costs, federal tax estimates, supported required distributions and portfolio withdrawals, then compare essential / desired spending coverage and inspect selected adverse return / inflation sequences. **Acceptance confirms the journey structure, not the detailed capability scope or a commitment that every example feature ships in the first release.**

- **D1 — Target users and product promise (accepted as written):** Prioritize conventional pre-retirees, particularly people roughly 5–10 years from a possible work exit, and FIRE / early-retirement planners as the two primary research cohorts. Use one shared household / financial planning model, with the possibility of context-sensitive onboarding or strategy discovery to be validated. The product promise is to help households understand how alternative retirement decisions affect projected cash flows, healthcare coverage, taxes and portfolio outcomes while explaining assumptions and trade-offs, without claiming to predict outcomes or decide for the user. Couples with different ages or work plans remain a cross-cutting use case; analytical DIY users describe a desired depth / interaction mode; late starters and self-employed planners remain secondary test cases. **Acceptance confirms product direction, not market validation**; persona and workflow research remains required.

## Confirmed project requirements / constraints documented in the handoff

- **P0 core UX:** a year-stepped, multi-timeline view with a primary timeline and recursively forkable scenario paths. Users can apply strategies at points along a timeline and compare projected outcomes across paths.
- **Three product pillars:** visuals-first; approachable without sacrificing analytical depth; fast what-if loop.
- **Two overlapping target audiences:** people approximately 5–10 years from conventional retirement and people pursuing FIRE.
- **U.S. scope assumption:** U.S. retirement and tax system unless the project owner changes this.
- **Regulatory constraint:** avoid inadvertently becoming a regulated investment-advisory service; obtain specialist legal review. Disclaimers and product labels alone do not determine regulatory status.

## Working hypotheses / recommendations (not final decisions)

- One underlying household / financial model may serve conventional pre-retirees and FIRE users, with context-sensitive strategy discovery and potentially different onboarding or dashboard paths. Validate through user research.
- A strategy-discovery layer that explains why a strategy may apply, its eligibility gates, trade-offs, sources, and reversible scenario effects may be a differentiator. This is unvalidated.
- Use progressive disclosure: visual summary first, then assumptions, annual cash flows, tax detail, and calculation explanations.
- Store rules and thresholds as versioned, effective-dated data rather than constants embedded in calculation code.
- Keep scenarios separate from the base plan and compare deltas across timelines.
- Distinguish deterministic projections, historical backtests, and Monte Carlo simulations; avoid an unexplained single success score.
- Proposed category-level Priority 1/2/3 lists are working implementation discussions, not engineering commitments. See each category file.
- **Category 7 working recommendation:** begin portfolio modeling with user-directed broad asset classes and transparent return, inflation, and fee assumptions; compare withdrawal policies and stress scenarios without selecting securities, recommending personalized allocations, or generating trades. This remains a hypothesis pending overall scope and specialist legal review.
- **Category 8 working recommendation:** treat protection / legacy planning as an event-and-readiness layer: users select longevity, care, incapacity, first-death, and transfer scenarios; the app exposes cross-category effects and document / beneficiary checklists. Keep legal document drafting, insurance product recommendations, Medicaid eligibility determinations, and estate / gift tax calculations outside Category 8. This remains a hypothesis pending product scope, data-privacy design, and specialist legal / insurance review.

## Cross-category working recommendations — November 21, 2026

The following recommendations are recorded for PRD discovery. They are **not approved release scope or final product decisions**:

- Treat the eight category boundaries as calculation ownership boundaries within one shared household projection model, not as independent planning engines.
- Give every cross-category calculation value an explicit owner, person / account / timeline context, effective period, unit, gross / taxable / net meaning, provenance, rule version and confidence / verification status.
- Preserve the P0 annual, recursively forkable timeline while supporting date-precise event and eligibility rules behind the annual display.
- Coordinate Category 2 tax, Category 5 income-sensitive healthcare premiums / subsidies, and Category 7 gross withdrawals through one annual orchestration / bounded-solving process; do not let separate categories duplicate tax gross-ups.
- Treat the current consolidated first-release vertical slice as a hypothesis to validate against user journeys, calculation quality, delivery constraints and specialist legal review.
- Distinguish completed category domain passes from still-incomplete persona / market validation. Phase 2 PRD discovery may proceed, but the PRD should not be approved until key launch decisions and validation gates are resolved or explicitly deferred.

See [cross-category synthesis and PRD-readiness review](cross_category_synthesis.md) for the detailed ownership matrix, calculation flow, candidate release scope and decision register.


## Deferred decisions

- Business model: open source / free, subscription, freemium, or another approach.
- First-release scope and calculation depth by category.
- Web, desktop, and mobile strategy.
- Simulation approach, including whether Monte Carlo is required initially.
- Account aggregation versus manual entry.
- Federal-only versus federal-plus-state tax modeling.
- Investment-assumption scope and portfolio-modeling boundary.
- Household / couple representation, survivor cases, and multiple retirement dates.
- Legal boundary for personalized strategy discovery.
- How timeline UX balances guided discovery, clarity, and analytical inspection.


## PRD discovery recommendation snapshot — November 21, 2026

A focused recommendation pass is recorded in [PRD discovery and decision pass](prd_discovery_decision_pass.md). Its D1–D17 items are **proposals pending project-owner review**, not accepted decisions. Recommended defaults for discussion:

- Prioritize conventional pre-retirees and FIRE planners as research cohorts, with one shared household model.
- Build around baseline readiness, retirement-path comparison, and portfolio-funded spending / stress-test journeys.
- Support an individual or two-adult household; use recursive scenario snapshots with explicit local overrides and no silent propagation from parent edits.
- Keep the visible projection annual while storing date-precise events where rules require them.
- Start with manual entry, common-case federal tax estimates, user-entered SSA / pension values, bounded healthcare estimates, user-selected withdrawals and a limited original-owner RMD scope.
- Coordinate taxes, income-sensitive healthcare premiums / credits and gross withdrawals through one shared annual projection process.
- Use deterministic projections and explicit stress scenarios at launch; defer Monte Carlo / historical backtesting unless research establishes them as essential.
- Keep investment, tax, insurance, legal, privacy and data-handling boundaries subject to specialist review before launch.

No open question is closed by the recommendation pass. Transfer an item into confirmed requirements only after the project owner explicitly accepts it; record deferrals with rationale and a revisit condition.
