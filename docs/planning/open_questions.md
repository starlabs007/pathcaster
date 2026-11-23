# Open questions

Carried forward from the November 14, 2026 handoff. These remain unresolved unless explicitly closed in a later decision-log update. New cross-category questions were added November 21, 2026; see questions 41–52.

## Core product and platform questions

**D14 platform decision:** responsive web with a desktop-optimized planning canvas; smaller-screen viewing and basic review; no native apps or equivalent mobile editing commitment for initial release. Privacy / security controls listed in the PRD are mandatory pre-data release gates.

**D17 validation disposition:** competitor walkthroughs, representative calculation validation, product / usability evaluation and privacy / security controls remain accepted work. Formal target-user interviews and specialist legal reviews are deferred to a later phase; the actual interview plan and legal-review timing remain open for that phase.

1. What is the smallest useful first-release scope that serves both pre-retirees and FIRE users without making the product unwieldy?
2. Which strategy categories should be calculated directly by the app versus explained and linked to an external source or professional?
3. **Resolved by D7:** initial release uses common-case federal estimates only; no state income-tax engine. Users may enter a state-tax cash-flow assumption, and the product must disclose the limitation. Revisit state tax only if validation justifies the added scope.
4. Should the model start with manual data entry and scenario inputs, or include account aggregation?
5. What is the intended stance on investment assumptions: user-entered return / allocation assumptions only, or generalized portfolio modeling?
6. How should the P0 year-stepped, multi-timeline view balance guided discovery, visual clarity, and deeper analytical inspection?
7. **Resolved as product direction by D15:** keep strategy discovery user-directed and educational: surface relevance with transparent eligibility, missing facts, risks, trade-offs, timing and sources; the user chooses whether to explore and apply a separate reversible scenario action. Prohibit security selection, personalized allocation, transactions, tax / legal opinions, insurance recommendations and legal determinations. Specialist securities / investment, tax, insurance and elder-law review remains a pre-launch gate; product acceptance is not regulatory clearance.
8. **Resolved as a timing decision by D16:** defer choosing free / open-source, subscription, freemium or another model until user interviews, usability work and competitor pricing / packaging walkthroughs strengthen evidence about value and willingness to pay. Keep data portability and trust independent of monetization. The eventual model remains open.
9. How should couple / household planning, survivor cases, and multiple retirement dates be represented?
10. What evidence should be gathered through interviews or usability tests before committing to the feature set?

## Category 5 — healthcare planning questions

11. **Partially resolved by D8:** federal Marketplace PTC estimate only when required household, coverage-year, location, premium, benchmark and income inputs are available; missing benchmark / plan data must be disclosed, not inferred. Whether reliable benchmark data can be maintained remains a validation question.
12. **Resolved for initial scope by D8:** do not claim comprehensive state-based Marketplace or state-assistance eligibility; support bounded federal estimates only. Revisit state-specific rules only after validation and source-maintenance assessment.
13. **Partially resolved by D8:** users enter premiums and cost-sharing for employer, spouse, COBRA, Marketplace and Medicare scenarios. Exact fields, source governance and plan-year maintenance remain open.
14. **Resolved for initial scope by D8:** Medicare estimates are limited to eligibility, key enrollment windows, dated base premiums and IRMAA; no network / formulary ingestion or plan recommendations.
15. **Resolved for initial scope by D8:** no comprehensive state-specific Medicaid, Medicare Savings Program, Medigap or other state-assistance eligibility claims. Any later scope requires validated state rules and sources.
16. **Partially resolved by D14:** minimize data to what ordinary planning requires; do not collect account credentials, full account numbers, beneficiary tax identifiers or detailed diagnoses / health records. Define and test the full data inventory, purpose, encryption, access controls, export / deletion, retention, backups, incident response and third-party integration / telemetry policy before real household financial data is used. Exact technical controls, retention periods, vendors and threat model remain implementation / security-design questions.

## Category 6 — Social Security and guaranteed-income questions

17. **Resolved for initial scope by D9:** use user-entered SSA statement / official-estimator amounts for relevant claiming dates, preserving estimate date and future-earnings assumptions; defer the full earnings-record / PIA formula. Future reconsideration depends on validated demand, authoritative earnings inputs and calculation QA.
18. Which household benefit cases must be supported in the first release: current-spouse benefits, divorced-spouse benefits, survivor benefits, child/dependent benefits, and family-maximum calculations?
19. Should complex survivor sequencing and household-first-death scenarios be included in the initial calculation engine or first introduced as educational / user-entered scenarios?
20. **Resolved for initial scope by D9:** use administrator-provided pension quotes as user-entered facts, preserving start date, gross amount, survivor form / percentage, COLA assumption and source date. Defer plan templates, automated plan calculations and plan-document ingestion unless separately validated.
21. **Resolved for initial scope by D9:** no live annuity quotes, issuer ranking or product recommendations. Any later quote integration requires separate product, licensing, data-quality and legal review.
22. **Deferred by D9:** no dedicated QLAC calculator is included in the accepted guaranteed-income scope. Retain as an educational / future-scope question pending mature qualified-account and RMD modeling.
23. What longevity and survivor assumptions should be offered by default, and how should the product present uncertainty without implying a prediction of an individual's lifespan?

## Category 7 — withdrawal and portfolio strategy questions

24. **Resolved for initial scope by D10:** compare user-selected fixed-real and percentage-of-current-balance withdrawal methods. Configurable guardrails and additional methods remain separate scope questions; the app does not select a universally best policy.
25. **Partially resolved by D10:** calculate RMDs only for validated original-owner lifetime cases and explicitly supported account types using effective-dated rules. Keep gross RMD separate from spending need and taxable amount; a clearly labelled user-entered amount may stand in for unsupported cases. Inherited accounts, non-spouse beneficiaries, complex spouse cases and specialized plan exceptions remain unsupported unless separately specified and validated.
26. Should portfolio projections begin with user-entered broad asset-class allocations and assumptions, or should the app maintain standardized capital-market assumptions? How should these assumptions be updated and versioned?
27. Which sustainability-analysis method belongs in the first release: deterministic scenarios only, historical rolling-period backtests, Monte Carlo simulation, or a staged combination? What definition of “success” should each report use?
28. How should the initial portfolio-funded spending-gap calculation represent gross withdrawals, after-tax spendable cash, and incremental tax gross-ups without duplicating Category 2?
29. Which spending-flexibility features are essential: essential/discretionary expense tiers, user-defined guardrails, cash reserves, bucket replenishment, or a smaller first-release subset?
30. How should withdrawal sequencing coordinate with Category 2 tax planning, Category 4 access rules, Category 5 ACA / IRMAA effects, Category 6 guaranteed income, and Category 8 longevity / survivor assumptions?
31. What investment-advice boundary applies to user-specific allocation comparisons, automated withdrawal-source suggestions, guardrail prompts, and any future holdings-level integrations?

## Category 8 — risk, protection, and legacy questions

32. What longevity assumptions should the app offer by default, and should each household member have independent planning horizons and scenario ages?
33. Should long-term-care cost estimates initially be user-entered only, or should the app maintain dated location-level costs by care setting and intensity?
34. How should unpaid family caregiving be represented, including its potential effect on another household member's work income, time, and retirement plan?
35. Should the first-release survivor scenario model one household member's death as a user-entered event, and which changes should it support beyond Category 6's benefit cash flows?
36. How much detail should a protection-gap worksheet include for life, disability, and liability coverage, and how can it stay educational rather than becoming insurance advice or product comparison?
37. Should the app provide only an estate-document / advance-directive checklist, or should it include a secure document vault and review reminders? What are the privacy and retention requirements?
38. What beneficiary / ownership information is necessary for useful coordination, and what data should never be stored (for example, account credentials, full account numbers, and beneficiary tax identifiers)?
39. Which state-specific Medicaid LTSS, spousal-impoverishment, estate-recovery, probate, community-property, and inheritance topics are worth supporting, and which should remain external referrals?
40. Should estate / gift / inherited-asset features be limited to threshold and deadline awareness with Category 2 handoffs, or is deeper federal / state tax modeling within the product's intended scope?

## Cross-category integration and PRD questions — added November 21, 2026

41. **Annual calculation orchestration — RESOLVED by D11 (accepted November 23, 2026):** The PRD defines a shared annual projection contract coordinating gross withdrawals, Category 2 federal tax, Category 5 Marketplace / IRMAA income measures and healthcare costs, and the portfolio-funded spending gap. It specifies the observable calculation sequence, bounded iteration, retained calculation status / inputs, and explicit non-convergence handling. Numerical tolerance, iteration cap, solver choice, rounding and payment ordering remain deferred to TAD / TDD after representative tests. *(Owner: product + calculation design; PRD contract accepted; detailed algorithm in TAD/TDD.)*
42. **Timeline branch semantics:** How are assumptions inherited at a fork, how are parent changes propagated (or not propagated) to descendants, and how do strategy actions, overrides, undo, and branch comparisons work? *(Owner: product / UX; PRD.)*
43. **Shared account model:** Which account and asset types, ownership rules, tax registrations, Roth contribution / conversion tranches, taxable basis, plan distinctions and transfer events are required for the initial release? *(Owner: product + calculation design; PRD.)*
44. **RMD / inherited-account scope:** Which original-owner and beneficiary classes, account types, spouse cases, distribution tables and deadlines will be calculated, and which will be user-entered or deferred? *(Owners: Categories 7 / 2 / 8; PRD scope, detailed rules in TAD/TDD.)*
45. **Temporal precision:** Which workflows need month/day precision behind the annual timeline, and which can safely use annual assumptions? *(Owner: product + calculation design; PRD.)*
46. **Survivor launch contract — DEFERRED by D13 (November 23, 2026):** First-death / survivor projections and their cross-category income, tax, coverage, account-access and withdrawal effects are excluded from the initial release. Revisit for a later release after user validation and a testable Category 8 / 6 / 5 / 2 / 7 contract exist. *(Owners: Categories 6 / 8 with 2 / 5 / 7; later-release scope.)*
47. **Tax and jurisdiction scope:** Is launch federal-only for taxes and federal Marketplace / Medicare rule estimation, or does it include selected states? What is the supported state / territory matrix and effective-date governance? *(Owners: product + Category 2 / 5; PRD.)*
48. **Output semantics — RESOLVED by D12 (accepted November 23, 2026):** The PRD defines essential- and desired-spending coverage, annual shortfall, after-tax spendable cash, portfolio depletion and ending assets / legacy target as separate measures, with explicit boundaries and no opaque composite success score. *(Owner: product + Category 7 / 2; PRD definitions accepted.)*
49. **Rule validation and QA:** What primary-source hierarchy, last-verified policy, test-case library, regression cadence and expert review are required before a dated rule can drive a user-facing result? *(Owner: product / domain QA; PRD and TAD/TDD.)*
50. **Data privacy / retention:** What data is stored, for how long, where, and with what export / deletion controls, encryption, access controls and third-party integration policy? *(Owner: product / security / privacy; PRD and TAD/TDD.)*
51. **Persona validation:** Which two primary personas and initial user journeys will be supported first, and what interview / usability evidence is sufficient to validate the strategy-discovery hypothesis? *(Owner: product research; before PRD approval.)*
52. **Simulation scope — RESOLVED by D12 (accepted November 23, 2026):** Launch with deterministic annual projections and a small named library of inspectable stress cases. Monte Carlo, stochastic success probabilities and rolling historical backtests are not launch dependencies. Any future probability output must disclose its model, assumptions, sample / horizon and success definition. *(Owners: product + Category 7; launch scope accepted; future probability methods require separate validation.)*

## Process note

Add new questions with an owner / target phase where useful. Do not silently delete unresolved questions; mark them resolved and link to the decision that closed them. A proposed answer in the synthesis or implementation priority register does not resolve a question until the project owner accepts and records it in the decision log.


## PRD discovery disposition — November 21, 2026

The [PRD discovery and decision pass](prd_discovery_decision_pass.md) records the owner-reviewed treatment of the question groups below. **D1–D12 and D14–D15 have been accepted and D13 has been deferred by the project owner on November 23, 2026** and are recorded in `decisions_and_hypotheses.md`. This confirms product direction, but does not close persona / market validation, specialist legal review or detailed implementation questions. D16 is accepted as a decision to defer monetization; the eventual model remains open. D17 is accepted with modifications: target-user interviews and specialist legal reviews are deferred to a later phase; competitor walkthroughs, product / usability evaluation, representative calculation validation and privacy / security gates remain accepted. Preserve the original question text and record accepted resolutions or deferrals in the decision log.

| Question(s) | Proposed direction | Current status |
|---|---|---|
| 1, 2, 6, 10, 51 | D1 target cohorts / shared-model direction and D2 three-journey structure accepted; validate both cohorts, journey usability, strategy discovery and detailed scope | D1–D2 direction accepted; validation and remaining scope questions open |
| 3, 47 | Common-case federal estimate; no state income-tax engine initially; state may be captured for coverage inputs | Open; owner decision required |
| 4, 50 | Manual entry first; no aggregation; privacy / retention / export / deletion requirements before real data | Open; owner / security review required |
| 5, 26, 31 | User-directed broad asset-class assumptions; no security selection or personalized allocation | Open; counsel review required |
| 7 | D15 accepted: contextual, user-directed strategy discovery with transparent eligibility / trade-offs and separate reversible application; prohibited advice / transaction boundaries remain | Product direction accepted; specialist counsel review remains a pre-launch gate |
| 8 | D16 accepted: defer free / open-source / subscription / freemium choice pending stronger user, usability and competitor pricing evidence; portability / trust independent of monetization | Timing decision accepted; actual business model remains open |
| 10, 51 | D17 accepts competitor walkthroughs, product / usability evaluation, representative calculations and privacy / security gates; defers formal target-user interviews and specialist legal reviews to a later phase | Partially accepted; deferred research / legal-review activities remain open for later-phase planning |
| 9, 18, 19, 35, 46 | D3 household structure accepted; D13 defers first-death / survivor projections and cross-category survivor calculations to a later release | Household structure accepted; survivor / first-death scope deferred by owner |
| 11–16 | User-entered plan costs; bounded federal PTC / Medicare estimates; defer comprehensive state assistance and plan-level data integrations | Open; accept as scope limit or defer |
| 17, 20–22 | D9 accepted: user-entered SSA statement / official-estimator values and administrator pension quotes with dates / key payment terms; defer full SSA formula, automated pension calculations, live annuity quotes / product recommendations and dedicated QLAC calculator | Initial guaranteed-income input approach accepted; advanced benefit cases and future QLAC scope remain open / deferred |
| 23, 32–34 | D13 defers modeled longevity scenarios and care-cost shocks to a later release; actuarial defaults, local care datasets and detailed caregiver modeling are not initial-release scope | Deferred by owner; revisit after initial-release validation |
| 24–25 | D10 accepted: user-selected fixed-real / percentage-of-current-balance methods, transparent account-order scenarios, and validated original-owner lifetime RMD cases only for explicitly supported account types; no universal-best claim or automatic tax optimization | Initial withdrawal-method and bounded RMD scope accepted; guardrails, detailed account matrix and regression validation remain open |
| 26–30, 44 | User-directed portfolio assumptions | Open; owner decision and calculation validation required |
| 48 | D12 accepted: distinct definitions for essential / desired coverage, annual shortfall, after-tax spendable cash, portfolio depletion and ending assets / legacy target; no opaque success score | Outcome semantics accepted; calculation validation remains required |
| 52 | D12 accepted: deterministic annual projection plus named inspectable stress cases; no launch dependency on Monte Carlo, stochastic probabilities or rolling historical backtests | Launch simulation scope accepted; any future probability method requires separate validation and disclosure |
| 41 | D11 accepted: shared annual projection orchestration contract coordinates withdrawals, federal tax, income-sensitive healthcare effects and the funding gap; non-convergence is explicit and cannot produce an unqualified success conclusion | Product contract accepted; numerical solver parameters and representative calculation validation remain for TAD / TDD |
| 36–40 | Education and checklists only; defer insurance recommendations, legal determinations, Medicaid eligibility and complex estate / state rules | Open; accept as scope limit or defer |
| 42 | D4 accepted: snapshot-based recursive branches; no silent parent-to-descendant updates; branch-local overrides; explicit reversible scenario actions. Define intentional rebase / refresh and conflict behavior in product design. | Core semantics accepted; detailed synchronization UX remains open |
| 43 | D5 accepted: annual timeline / projection rows by default; month/day event precision; selective month-level treatment in transition years when materially necessary; no full monthly engine required at launch. | Temporal product direction accepted; event catalog and calculation details remain to be specified |
| 43 | D6 accepted: manual entry first; preserve owner / ownership type, account / tax / plan distinctions, balance, valuation date and provenance; separate HSA and Roth account types; treat pensions / annuities as income streams. Exact supported account matrix remains to be specified. | Data-entry direction accepted; detailed account schema / support matrix remains open |
| 44 | D10 accepted: RMD calculations limited to validated original-owner lifetime cases for explicitly supported account types; inherited / beneficiary and specialized exceptions remain outside scope pending a separate matrix and tests. | Core RMD boundary accepted; detailed account / cohort matrix and regression suite remain open |
| 45, 49 | Effective-dated rule governance and reference / regression tests | Open; PRD decision with detailed implementation in TAD / TDD |

### PRD approval rule

Questions may be closed only by an explicit accepted decision linked from the decision log. A scoped deferral is acceptable when the PRD states what is unsupported, what user-entered or educational substitute is offered, the user-facing limitation, and the condition for reconsidering the feature.
