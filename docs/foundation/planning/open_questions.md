# Open questions

Questions 1–40 were carried forward from the November 14, 2026 handoff; questions 41–52 were added November 21, 2026; question 53 was added December 2, 2026 (external foundation review, F-13). Question numbers are permanent: other documents refer to them.

The canonical decision text is in [`decisions_and_hypotheses.md`](decisions_and_hypotheses.md). Status tags here name the decision and do not restate it. A question has one of these statuses:

- **Open** — no decision yet.
- **Partly open** — a decision covers part of the question; the tag says what is still open.
- **Resolved** or **Deferred** — closed by a recorded decision.
- **Merged** — a duplicate; the question continues under another number.

## Open and partly open questions

### Core product and platform

- **Q1.** What is the smallest useful first-release scope that serves both pre-retirees and FIRE users without making the product unwieldy? — *Partly open.* Journeys set by D2; per-category boundaries by D6–D10 and D13. Still open: the detailed capability matrix.
- **Q2.** Which strategy categories should be calculated directly by the app versus explained and linked to an external source or professional? — *Partly open.* Per-category boundaries set by D6–D10 and D13. Still open: the detailed capability matrix.
- **Q5.** What is the intended stance on investment assumptions: user-entered return / allocation assumptions only, or generalized portfolio modeling? — *Partly open.* D15 sets user-chosen broad asset-class assumptions. Still open: standardized assumptions (see Q26).
- **Q6.** How should the P0 year-stepped, multi-timeline view balance guided discovery, visual clarity, and deeper analytical inspection? — *Open.* UX design (Phase 4).

### Category 5 — healthcare planning

- **Q11.** Federal Marketplace premium-tax-credit estimate scope. — *Partly open.* Scope set by D8. Still open: whether reliable benchmark-premium data can be maintained.
- **Q13.** User-entered premiums and cost-sharing for employer, spouse, COBRA, Marketplace and Medicare scenarios. — *Partly open.* Approach set by D8. Still open: exact fields, source governance and plan-year maintenance.

### Category 6 — Social Security and guaranteed income

- **Q18.** Which household benefit cases must be supported in the first release: current-spouse benefits, divorced-spouse benefits, survivor benefits, child/dependent benefits, and family-maximum calculations? — *Partly open.* Survivor cases deferred by D13 (see Q46). Still open: the other household benefit cases.

### Category 7 — withdrawal and portfolio strategy

- **Q26.** Should portfolio projections begin with user-entered broad asset-class allocations and assumptions, or should the app maintain standardized capital-market assumptions? How should these assumptions be updated and versioned? — *Partly open.* D15 sets user-entered broad asset-class assumptions. Still open: standardized capital-market assumptions and their versioning.
- **Q29.** Which spending-flexibility features are essential: essential/discretionary expense tiers, user-defined guardrails, cash reserves, bucket replenishment, or a smaller first-release subset? — *Open.*
- **Q30.** How should withdrawal sequencing coordinate with Category 2 tax planning, Category 4 access rules, Category 5 ACA / IRMAA effects, Category 6 guaranteed income, and Category 8 longevity / survivor assumptions? — *Partly open.* Category 2 / 5 / 7 coordination set by D11; Category 8 effects deferred by D13. Still open: Category 4 and 6 coordination details.
- **Q31.** What investment-advice boundary applies to user-specific allocation comparisons, automated withdrawal-source suggestions, guardrail prompts, and any future holdings-level integrations? — *Partly open.* Product boundary set by D15; legal-review timing by D19. Still open: specialist legal review.

### Category 8 — risk, protection, and legacy

- **Q36.** How much detail should a protection-gap worksheet include for life, disability, and liability coverage, and how can it stay educational rather than becoming insurance advice or product comparison? — *Open.* Boundary set by D15.
- **Q37.** Should the app provide only an estate-document / advance-directive checklist, or should it include a secure document vault and review reminders? What are the privacy and retention requirements? — *Open.* D13 allows at most a lightweight educational checklist.
- **Q38.** What beneficiary / ownership information is necessary for useful coordination, and what data should never be stored? — *Partly open.* D14 sets what must not be collected. Still open: the necessary beneficiary / ownership data (tied to D13).
- **Q39.** Which state-specific Medicaid LTSS, spousal-impoverishment, estate-recovery, probate, community-property, and inheritance topics are worth supporting, and which should remain external referrals? — *Open.* Boundary set by D15.
- **Q40.** Should estate / gift / inherited-asset features be limited to threshold and deadline awareness with Category 2 handoffs, or is deeper federal / state tax modeling within the product's intended scope? — *Open.*

### Cross-category integration and PRD

- **Q42. Timeline branch semantics:** How are assumptions inherited at a fork, how are parent changes propagated (or not propagated) to descendants, and how do strategy actions, overrides, undo, and branch comparisons work? *(Owner: product / UX; PRD.)* — *Partly open.* Core semantics set by D4. Still open: rebase / refresh and conflict UX.
- **Q43. Shared account model:** Which account and asset types, ownership rules, tax registrations, Roth contribution / conversion tranches, taxable basis, plan distinctions and transfer events are required for the initial release? *(Owner: product + calculation design; PRD.)* — *Partly open.* Account distinctions set by D6. Still open: the exact supported account / plan matrix.
- **Q44. RMD / inherited-account scope:** Which original-owner and beneficiary classes, account types, spouse cases, distribution tables and deadlines will be calculated, and which will be user-entered or deferred? Includes merged Q25. *(Owners: Categories 7 / 2 / 8; PRD scope, detailed rules in TAD/TDD.)* — *Partly open.* Bounded by D10. Still open: the supported-case matrix and regression suite for inherited / beneficiary cases.
- **Q45. Temporal precision:** Which workflows need month/day precision behind the annual timeline, and which can safely use annual assumptions? *(Owner: product + calculation design; PRD.)* — *Partly open.* Direction set by D5. Working event catalog: [synthesis §4.1](cross_category_synthesis.md#41-temporal-precision-annual-timeline-date-precise-rules). Still open: validation of the catalog by domain.
- **Q49. Rule validation and QA:** What primary-source hierarchy, last-verified policy, test-case library, regression cadence and expert review are required before a dated rule can drive a user-facing result? *(Owner: product / domain QA; PRD and TAD/TDD.)* — *Partly open.* D17 accepts formula / boundary validation and regression tests. Still open: source hierarchy, last-verified policy and review process.
- **Q50. Data privacy / retention:** What data is stored, for how long, where, and with what export / deletion controls, encryption, access controls and third-party integration policy? Includes merged Q16. *(Owner: product / security / privacy; PRD and TAD/TDD.)* — *Partly open.* Data minimization and mandatory gates set by D14. Still open: technical controls, retention periods, vendors and threat model.
- **Q51. Persona validation:** Which two primary personas and initial user journeys will be supported first, and what interview / usability evidence is sufficient to validate the strategy-discovery hypothesis? Includes merged Q10. *(Owner: product research; before PRD approval.)* — *Partly open.* Cohorts set by D1, journeys by D2, validation work by D17. Still open: the deferred formal interviews and the evidence threshold.
- **Q53. Effective-year regression fixtures:** The reference cases use frozen 2026 values (rule 1A) as fixtures. Should the test suite also have a separate set that uses each year's published values (first 2027: brackets and deductions, payroll and earnings-test thresholds, Medicare premiums and IRMAA, contribution limits, Marketplace applicable percentages), labeled "effective-year" apart from "frozen-rule", so that stale rule data cannot pass the tests unseen? *(Owner: calculation design / QA; Phase 3 TDD test design.)* — *Open.* Related: Q49.

## Closed questions

### Resolved or deferred

- **Q4.** Should the model start with manual data entry and scenario inputs, or include account aggregation? — *Resolved by D6.*
- **Q7.** Strategy-discovery and advice boundary. — *Resolved as product direction by D15; legal-review timing by D19.*
- **Q8.** Business model. — *Resolved as a timing decision by D16.* The model itself is not chosen.
- **Q12.** State-based Marketplace and state-assistance eligibility. — *Resolved for initial scope by D8.*
- **Q14.** Medicare estimate scope. — *Resolved for initial scope by D8.*
- **Q15.** State-specific Medicaid, Medicare Savings Program, Medigap and other state-assistance eligibility. — *Resolved for initial scope by D8.*
- **Q17.** Social Security benefit source (SSA estimates versus the full earnings-record / PIA formula). — *Resolved for initial scope by D9.*
- **Q20.** Pension benefit source. — *Resolved for initial scope by D9.*
- **Q21.** Live annuity quotes, issuer ranking and product recommendations. — *Resolved for initial scope by D9.*
- **Q22.** Dedicated QLAC calculator. — *Deferred by D9.*
- **Q24.** Withdrawal methods in the first release. — *Resolved for initial scope by D10.* Guardrails and other methods: see Q29.
- **Q32.** What longevity assumptions should the app offer by default, and should each household member have independent planning horizons and scenario ages? Includes merged Q23. — *Deferred by D13.*
- **Q33.** Should long-term-care cost estimates initially be user-entered only, or should the app maintain dated location-level costs by care setting and intensity? — *Deferred by D13.*
- **Q34.** How should unpaid family caregiving be represented, including its potential effect on another household member's work income, time, and retirement plan? — *Deferred by D13.*
- **Q41. Annual calculation orchestration.** Includes merged Q28. — *Resolved by D11; output semantics by D12.* Solver details are for TAD / TDD.
- **Q46. Survivor launch contract.** Includes merged Q9 (survivor part), Q19 and Q35. — *Deferred by D13.* Revisit for a later release.
- **Q47. Tax and jurisdiction scope.** Includes merged Q3. — *Resolved for initial scope by D7 and D8.* A state matrix is needed only if later validation justifies state scope.
- **Q48. Output semantics.** — *Resolved by D12.*
- **Q52. Simulation scope.** Includes merged Q27. — *Resolved by D12.*

### Merged duplicates

- **Q3.** State-tax scope. — *Merged into Q47.*
- **Q9.** Couple / household planning, survivor cases and multiple retirement dates. — *Merged.* The household structure and per-person dates are resolved by D3; the survivor part continues in Q46.
- **Q10.** Evidence to gather through interviews or usability tests. — *Merged into Q51.*
- **Q16.** Healthcare data minimization and privacy. — *Merged into Q50.*
- **Q19.** Survivor sequencing and first-death scenarios. — *Merged into Q46.*
- **Q23.** Default longevity and survivor assumptions. — *Merged into Q32.*
- **Q25.** RMD calculation scope. — *Merged into Q44.*
- **Q27.** Sustainability-analysis method and the definition of "success". — *Merged into Q52.*
- **Q28.** Spending-gap representation of gross withdrawals, after-tax cash and tax gross-ups. — *Merged into Q41.*
- **Q35.** First-release survivor scenario. — *Merged into Q46.*

The full original wording of every question, and the earlier disposition table, are in the git history of this file (before November 24, 2026).

## Process rules

- Add new questions with the next free number, an owner and a target phase where useful.
- Do not delete a question. Mark it resolved, deferred or merged, and name the decision or the question that closed it.
- Do not copy decision text into this file. Name the decision ID.
- A proposed answer in the synthesis or another planning document does not resolve a question. Only an accepted decision in the decision log does.
- **PRD approval rule:** a scoped deferral is acceptable when the PRD states what is unsupported, what user-entered or educational substitute is offered, the user-facing limitation, and the condition for reconsidering the feature.
