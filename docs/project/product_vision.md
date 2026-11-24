# Product vision and foundational requirements

> Extracted from the November 14, 2026 handoff, which predates the product name PathCaster. Since then: the handoff's session header was removed, Section 3.3 was replaced by a pointer to the strategy index, source URLs for Section 3.2 were moved here from the former `research/initial_sources.md`, and dated status notes link superseded statements to decisions D1–D17 in [`decisions_and_hypotheses.md`](../planning/decisions_and_hypotheses.md). See `archive/source_handoff_through_category_4.md` for the complete original.

**Scope assumption:** United States retirement and tax system unless the project owner changes this.

## 1. Product brief

PathCaster is a personal retirement-planning application for two overlapping audiences:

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

Business model: the choice between open source / free and monetized models is deferred by **D16**; no model is selected. A core constraint is to avoid turning the product into a regulated investment-advisory service, particularly one involving SEC registration. **D15** sets the accepted advice boundary; specialist legal review is still required before public launch, marketing, monetization or compensation / referral arrangements (**D19**). Product labels and disclaimers alone do not determine regulatory status.

### 1.1 P0 product experience — multi-timeline, branchable planning paths

**User-designated P0 requirement:** The core UX is a view containing multiple timelines (paths), with calendar years as the step values.

- The user starts with a **primary timeline**, seeded with starting parameters such as current age, desired retirement-start age, and other baseline assumptions.
- The user can apply a strategy at any point/year along a timeline.
- The app may suggest strategies that are available or potentially relevant in a given year, based on the user's age, circumstances, accounts, and applicable rules. Contextual strategy suggestions are a promising capability, but their exact behavior remains to be designed.
- The user can **fork a timeline into a scenario timeline** at any point, either manually or as the result of applying a scenario/strategy.
- A scenario timeline can itself be forked, repeatedly, creating a tree of related planning paths rather than a flat list of unrelated scenarios.
- The app projects outcomes for all timelines so the user can compare the consequences of different choices and assumptions.

This is more than a conventional single-plan calculator with a few side-by-side comparisons. The primary plan and its descendants form a navigable family of paths, each with a point of divergence and its own subsequent assumptions/strategy changes. Preserve this as a foundational P0 requirement for later UX, PRD, scenario-model, and architecture work. Core branch semantics are now set by **D4** and temporal precision by **D5**; detailed UX belongs to Phase 4 (UI/UX design), and technical modeling and implementation design belong to Phase 3 (TAD/TDD).

## 2. Agreed project sequence

### Phase 1 — Domain research

**Status (November 23, 2026):** working passes are complete for all eight strategy categories. Persona and competitor work is preliminary; D17 defers formal target-user interviews to a later phase. **Closed by D18** (November 23, 2026), with competitor walkthroughs and the deferred interviews carried forward.

- Build a practical taxonomy of retirement and FIRE strategies.
- Explain when each strategy is relevant, its eligibility gates, potential benefits, trade-offs, and interactions with other strategies.
- Segment the target market into useful planning personas / user groups.
- Analyze direct and adjacent competitors, their features, positioning, UX patterns, and pricing.
- Identify gaps and product opportunities without assuming that every competitor weakness is a market opportunity.

### Phase 2 — App refinement and PRD

**Status (November 23, 2026):** in progress. The Phase 2 product decisions are recorded in the [decision log](../planning/decisions_and_hypotheses.md); the PRD itself is not yet drafted.

- Refine the product owner's existing product ideas.
- Define personas, user journeys, scope, features, and non-functional requirements. *(Cohorts set by D1 and journeys by D2; detailed scope and requirements still open.)*
- Decide web versus desktop (and whether mobile is a first-class experience). *(Decided by D14.)*
- Decide what simulation techniques are needed, including whether Monte Carlo is necessary for the initial product. *(Decided by D12.)*
- Establish the product's advice/education boundary and business-model constraints. *(Advice boundary set by D15; business-model choice deferred by D16.)*
- Produce a PRD after the decisions are sufficiently resolved.

### Phase 3 — Tech stack and architecture (TAD/TDD)

- Decide the tech stack once the PRD is stable.
- Define the technical architecture and detailed design (TAD/TDD), including the data model, before UI/UX design starts.
- Address calculation engine, tax/rules data, scenario engine, persistence, visualization, data security, update cadence, testing, and deployment.

### Phase 4 — UI/UX design in Claude Design

- Design the user experience from the PRD and the Phase 3 data model.
- Cover the P0 multi-timeline view, baseline creation, fork / compare / undo, and progressive disclosure.

### Phase 5 — Handoff to Claude Code

- Hand off the PRD, TAD/TDD, and UI/UX designs to Claude Code for implementation.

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

**Sources for these examples (checked November 14, 2026):** the 2026 / 2027 catch-up amounts come from IRS Notices 2025-67 and 2026-66, listed in [Category 1](../research/categories/category_01_accumulation.md#parameters-united-states).

- IRS, significant ages for retirement plan participants: https://www.irs.gov/retirement-plans/retirement-topics-significant-ages-for-retirement-plan-participants
- IRS, required minimum distribution FAQs: https://www.irs.gov/retirement-plans/retirement-plan-and-ira-required-minimum-distributions-faqs
- IRS, substantially equal periodic payments (72(t)): https://www.irs.gov/retirement-plans/substantially-equal-periodic-payments
- Social Security Administration, benefits before full retirement age: https://www.ssa.gov/benefits/retirement/planner/applying2.html
- Social Security Administration, delayed retirement credits: https://www.ssa.gov/benefits/retirement/planner/delayret.html
- Medicare.gov, enrollment timing: https://www.medicare.gov/basics/get-started-with-medicare/sign-up/when-can-i-sign-up-for-medicare
- HealthCare.gov, health coverage for retirees: https://www.healthcare.gov/retirees/

In addition, the app should allow the user to introduce other scenarios, such as sequence of returns risk at specific age(s) for example.

### 3.3 Strategy taxonomy

The eight-category working taxonomy and its detailed research are maintained in [`research/strategy_catalog_index.md`](../research/strategy_catalog_index.md). The original pre-research strategy brainstorm from this section is preserved in `archive/source_handoff_through_category_4.md`; its items are covered by the category research files.

## 4. Initial product implications / hypotheses

These were the November 14 hypotheses. Their status against D1–D17 is noted on each item.

- Treat rules and thresholds as **versioned, effective-dated data**, not constants embedded in calculation code. 2026 and 2027 contribution limits already illustrate annual changes. *(Adopted through D7 and D11.)*
- Model each strategy as structured data: eligibility conditions, effective date / tax year, potential upside, risks and limitations, required inputs, dependencies, and source references. *(Working convention; see the catalog design convention in the strategy index.)*
- Use progressive disclosure: simple visual summary first, then assumptions, year-by-year cash flows, tax details, and calculation explanations. *(Open hypothesis.)*
- Keep planning scenarios separate from the base plan; make comparisons reversible and show deltas (retirement date, taxes, cash flow, balances, healthcare costs, failure / shortfall measures). *(Adopted by D4; outcome measures defined by D12.)*
- Treat the user-designated P0 experience as a multi-timeline, branchable path model: a primary timeline plus recursively forked scenario timelines, with year-level steps and projected outcomes for each path. Strategy application can create or modify a branch; contextual suggestions by year are a candidate companion capability. Detailed UX is deferred to Phase 4 (UI/UX design) and technical modeling to Phase 3 (TAD/TDD). *(Core semantics set by D4 and D5.)*
- Explain uncertainty and distinguish deterministic projections, historical backtests, and Monte Carlo simulations. *(Launch approach set by D12.)*
- Avoid presenting a single "success score" without explaining what success means, what assumptions were used, and what the model does not include. *(Adopted by D12.)*
- Design the product to support both conventional and early-retirement timelines without assuming everyone retires at 65 or starts withdrawals at 59½. *(Supported by D1 and D3.)*
