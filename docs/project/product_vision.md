# Product vision and foundational requirements

> Extracted from the November 14, 2026 handoff. Content is preserved from the source; see `archive/source_handoff_through_category_4.md` for the complete original.

# Retirement Planning App — Session 01 Handoff

**Session date:** November 14, 2026
**Status:** Phase 1 domain research underway; Categories 1 (Accumulation and savings optimization), 2 (Tax optimization), 3 (Retirement timing and transition), and 4 (Early retirement and bridge funding) have completed working passes; Categories 5–8 remain to be researched.
**Last updated:** November 14, 2026
**Scope assumption:** United States retirement and tax system unless the project owner changes this

## 1. Product brief

The product is a personal retirement-planning application for two overlapping audiences:

- People approximately 5–10 years from a conventional retirement date.
- People pursuing Financial Independence / Retire Early (FIRE), including users who may retire substantially before age 65.

The app has three foundational pillars:

1. **Visuals-first:** the default experience should communicate the user's position and choices visually.
2. **Approachable, but not shallow:** easy to use for someone who wants a clear answer, with the ability to inspect assumptions, calculations, and details for a more analytical user.
3. **A fast what-if loop:** users can introduce a scenario or change an assumption and see the effects in real time or near-real time.

Product goals:

- Surface strategies that may improve retirement readiness or extend the retirement runway, with eligibility and timing context (for example, age-, employment-, income-, or account-specific strategies).
- Explain retirement concepts in plain language and link to reputable primary or educational sources.
- Support flexible planning and experimentation rather than producing a single static retirement number.

Business model is undecided: open source/free versus monetized. A core constraint is to avoid turning the product into a regulated investment-advisory service, particularly one involving SEC registration. This requires legal review; product labels and disclaimers alone do not determine regulatory status.

### 1.1 P0 product experience — multi-timeline, branchable planning paths

**User-designated P0 requirement:** The core UX is a view containing multiple timelines (paths), with calendar years as the step values.

- The user starts with a **primary timeline**, seeded with starting parameters such as current age, desired retirement-start age, and other baseline assumptions.
- The user can apply a strategy at any point/year along a timeline.
- The app may suggest strategies that are available or potentially relevant in a given year, based on the user's age, circumstances, accounts, and applicable rules. Contextual strategy suggestions are a promising capability, but their exact behavior remains to be designed.
- The user can **fork a timeline into a scenario timeline** at any point, either manually or as the result of applying a scenario/strategy.
- A scenario timeline can itself be forked, repeatedly, creating a tree of related planning paths rather than a flat list of unrelated scenarios.
- The app projects outcomes for all timelines so the user can compare the consequences of different choices and assumptions.

This is more than a conventional single-plan calculator with a few side-by-side comparisons. The primary plan and its descendants form a navigable family of paths, each with a point of divergence and its own subsequent assumptions/strategy changes. Preserve this as a foundational P0 requirement for later UX, PRD, scenario-model, and architecture work. Do not attempt to settle implementation details during the current strategy-catalog research.

## 2. Agreed project sequence

### Phase 1 — Domain research

- Build a practical taxonomy of retirement and FIRE strategies.
- Explain when each strategy is relevant, its eligibility gates, potential benefits, trade-offs, and interactions with other strategies.
- Segment the target market into useful planning personas / user groups.
- Analyze direct and adjacent competitors, their features, positioning, UX patterns, and pricing.
- Identify gaps and product opportunities without assuming that every competitor weakness is a market opportunity.

### Phase 2 — App refinement and PRD

- Refine the product owner's existing product ideas.
- Define personas, user journeys, scope, features, and non-functional requirements.
- Decide web versus desktop (and whether mobile is a first-class experience).
- Decide what simulation techniques are needed, including whether Monte Carlo is necessary for the initial product.
- Establish the product's advice/education boundary and business-model constraints.
- Produce a PRD after the decisions are sufficiently resolved.

### Phase 3 — TAD/TDD

- Define technical architecture and detailed design once the PRD is stable.
- Address calculation engine, tax/rules data, scenario engine, persistence, visualization, data security, update cadence, testing, and deployment.

A Markdown handoff should be produced at the end of each working session and kept current with decisions, open questions, and source links.

## 3. Initial domain observations

### 3.1 A shared planning engine, with different strategy paths

The two audiences share many concepts, but their planning contexts differ:

- **Conventional pre-retirees (often 50–64):** catch-up contributions, retirement-date selection, pension elections, Social Security claiming, health coverage transition, Medicare enrollment, tax-bracket management, Roth conversions, and upcoming required minimum distributions.
- **FIRE / early-retirement users:** longer planning horizons, funding the bridge to Medicare, accessing retirement assets before age 59½, taxable-account bridge planning, ACA premium tax credits, Roth conversion ladders, and sequence-of-returns risk over potentially 40–60 years.

Working product hypothesis: use one underlying household/financial model, with context-sensitive strategy discovery and different onboarding or dashboard paths for these segments. Validate this with user research rather than hard-coding separate products prematurely.

### 3.2 Useful age- and condition-based examples

The app's strategy layer should distinguish the rule trigger from the user's age alone. Examples:

- **Age 50:** catch-up contributions may become available for eligible IRAs and employer plans that permit them.
- **Ages 60–63:** eligible participants in many 401(k)/403(b)/governmental 457(b) plans have a higher catch-up limit. It is $11,250 for 2026 and $11,750 for 2027; SIMPLE-plan limits differ, and plan provisions still matter.
- **Age 55:** the separation-from-service exception may permit penalty-free withdrawals from an eligible employer plan when separation occurs in or after the year the person turns 55. It generally is not an IRA exception, and details matter.
- **Age 59½:** the usual 10% additional tax on early distributions no longer applies to qualified retirement plans and IRAs, though income-tax treatment still matters.
- **Age 62:** earliest Social Security retirement claiming age for many people; claiming early permanently reduces the monthly benefit relative to full retirement age. Age 62 is not a universal "retirement eligibility" switch.
- **Age 65:** Medicare eligibility generally begins, but enrollment timing depends on current coverage and other factors. HSA contributions must stop once Medicare coverage applies; retroactive Part A coverage can create complications.
- **Age 70:** Social Security delayed retirement credits stop increasing the retirement benefit after this age.
- **Age 70½:** QCDs may be made from an eligible IRA directly to an eligible charity, subject to applicable rules.
- **Age 73:** current general RMD start age for many traditional retirement accounts; future birth cohorts can be subject to age 75 under SECURE 2.0. The app must calculate by birth year and applicable law, not simply hard-code age 73.

These are examples, not a complete eligibility specification. The app will need to account for birth date, tax year, filing status, plan rules, account type, employment/separation status, household income, state, and other facts.

In addition, the app should allow the user to introduce other scenarios, such as sequence of returns risk at specific age(s) for example.

### 3.3 Initial strategy taxonomy to research

The working catalog structure developed during the Category 1 discussion has eight top-level categories. Categories 1–4 have been worked through at a first-pass level; Categories 5–8 are the remaining research steps. Categories are navigation homes, not exclusive silos: strategies should be cross-tagged and linked where they affect multiple planning areas.

1. **Accumulation and savings optimization** — contributions, account selection, savings rate, and building assets.
2. **Tax optimization** — tax-aware contributions and conversions, tax-bracket management, and tax-efficient realization of income/gains.
3. **Retirement timing and transition** — retirement-date choices, phased retirement, pensions, and work-to-retirement transition.
4. **Early retirement and bridge funding** — accessing assets and funding the years before standard retirement-account or Medicare milestones.
5. **Healthcare planning** — employer coverage, ACA Marketplace, HSA/medical funding, and Medicare transition.
6. **Social Security and guaranteed income** — claiming choices, household/survivor benefits, pensions, and annuity decisions.
7. **Withdrawal and portfolio strategies** — withdrawal sequencing, portfolio-level retirement-income approaches, and sequence-risk responses.
8. **Risk, protection, and legacy** — longevity, long-term care, survivor, estate, and beneficiary planning.

This eight-category structure is a working taxonomy for the catalog, not a claim that every strategy belongs in only one category. For example, HSA accumulation has a primary home in Category 1 but a strong relationship to Category 5; taxable brokerage accumulation belongs in Category 1 but also supports Category 4 bridge funding.

**Accumulation and savings optimization**

- Employer match and contribution prioritization.
- Traditional versus Roth contribution decisions and tax diversification.
- Catch-up contributions, including the age 60–63 higher catch-up window.
- HSA use as a long-term health-care funding vehicle.
- Backdoor Roth and mega-backdoor Roth strategies, where plan and tax circumstances allow.
- Self-employed plans: Solo 401(k), SEP IRA, SIMPLE IRA, and defined-benefit/cash-balance plans.
- Taxable brokerage savings as a flexible bridge or supplement to tax-advantaged accounts.
- Savings-rate, spending, fee, asset-allocation, and rebalancing decisions.
- Tax-loss harvesting and tax-gain harvesting, where relevant.

**Retirement transition and bridge planning**

- Testing alternative retirement dates and phased retirement / part-time work.
- Rule of 55, 72(t)/substantially equal periodic payments, and Roth conversion ladder mechanics for eligible early retirees.
- Funding pre-Medicare health insurance and estimating ACA Marketplace premiums / premium tax credits.
- Social Security claiming age and household / survivor implications.
- Pension lump-sum versus annuity and survivor-benefit choices.
- Debt payoff, housing changes, and relocation scenarios.

**Tax and withdrawal planning**

- Roth conversions during lower-income windows.
- Managing tax brackets, capital gains, taxable Social Security, and Medicare IRMAA thresholds.
- Withdrawal sequencing across taxable, tax-deferred, and Roth accounts.
- Required minimum distributions and QCDs.
- Tax-aware income planning across the full household timeline.

**Retirement income and longevity-risk planning**

- 4% rule as a heuristic / benchmark, not a guarantee.
- Fixed real withdrawals versus percentage withdrawals and dynamic guardrails.
- Bucket strategies and cash reserves.
- Sequence-of-returns stress testing and asset-allocation glide paths / bond tents.
- Annuities and other guaranteed-income choices, with careful treatment of costs, inflation protection, liquidity, and insurer risk.
- Long-term care, longevity, survivor, estate, and beneficiary planning.

## 7. Initial product implications / hypotheses

- Treat rules and thresholds as **versioned, effective-dated data**, not constants embedded in calculation code. 2026 and 2027 contribution limits already illustrate annual changes.
- Model each strategy as structured data: eligibility conditions, effective date / tax year, potential upside, risks and limitations, required inputs, dependencies, and source references.
- Use progressive disclosure: simple visual summary first, then assumptions, year-by-year cash flows, tax details, and calculation explanations.
- Keep planning scenarios separate from the base plan; make comparisons reversible and show deltas (retirement date, taxes, cash flow, balances, healthcare costs, failure / shortfall measures).
- Treat the user-designated P0 experience as a multi-timeline, branchable path model: a primary timeline plus recursively forked scenario timelines, with year-level steps and projected outcomes for each path. Strategy application can create or modify a branch; contextual suggestions by year are a candidate companion capability. Detailed UX and technical modeling are deferred to PRD/TAD/TDD work.
- Explain uncertainty and distinguish deterministic projections, historical backtests, and Monte Carlo simulations.
- Avoid presenting a single "success score" without explaining what success means, what assumptions were used, and what the model does not include.
- Design the product to support both conventional and early-retirement timelines without assuming everyone retires at 65 or starts withdrawals at 59½.
