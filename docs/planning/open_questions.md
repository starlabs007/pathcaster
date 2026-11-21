# Open questions

Carried forward from the November 14, 2026 handoff. These remain unresolved unless explicitly closed in a later decision-log update.

1. What is the smallest useful first-release scope that serves both pre-retirees and FIRE users without making the product unwieldy?
2. Which strategy categories should be calculated directly by the app versus explained and linked to an external source or professional?
3. How much tax modeling is essential at launch: federal only, federal plus state, or state-specific in a later release?
4. Should the model start with manual data entry and scenario inputs, or include account aggregation?
5. What is the intended stance on investment assumptions: user-entered return / allocation assumptions only, or generalized portfolio modeling?
6. How should the P0 year-stepped, multi-timeline view balance guided discovery, visual clarity, and deeper analytical inspection?
7. Which legal boundary can support the desired level of personalized strategy discovery without becoming an investment-advisory service?
8. Is the preferred business model free/open source, a direct subscription, freemium, or something else?
9. How should couple / household planning, survivor cases, and multiple retirement dates be represented?
10. What evidence should be gathered through interviews or usability tests before committing to the feature set?

## Category 5 — healthcare planning questions

11. What level of Marketplace modeling is appropriate for the first release: a federal-rule-based premium-tax-credit estimate using user-entered plan premiums, or integration with verified local benchmark and plan data?
12. Should initial coverage estimates support only the federal Marketplace, or include state-based Marketplace timing and state-specific program rules from the outset?
13. How much plan detail should users enter for employer coverage, COBRA, and Medicare comparisons, and which plan-year data sources can be maintained reliably?
14. Should Medicare comparison remain educational and user-entered, or should a later release ingest provider networks, formularies, and plan-level costs?
15. What state-specific Medicaid, Medicare Savings Program, Medigap, and continuation-coverage scope is feasible without overstating eligibility?
16. What privacy and data-minimization standard should apply to optional health-spending assumptions and any future health-related integrations?

## Category 6 — Social Security and guaranteed-income questions

17. Should first-release Social Security estimates use only user-entered SSA statement amounts, or should the app eventually calculate PIA and benefit amounts from a full earnings history?
18. Which household benefit cases must be supported in the first release: current-spouse benefits, divorced-spouse benefits, survivor benefits, child/dependent benefits, and family-maximum calculations?
19. Should complex survivor sequencing and household-first-death scenarios be included in the initial calculation engine or first introduced as educational / user-entered scenarios?
20. How much pension detail is practical for the initial product: user-entered administrator quotes, supported plan templates, or automated plan-document ingestion?
21. Should annuity comparisons remain educational and based on user-entered quotes, or should a later release obtain live quotes / product data from licensed providers?
22. Should QLACs receive a dedicated first-release calculator, or remain an educational strategy until the RMD and qualified-account modeling is mature?
23. What longevity and survivor assumptions should be offered by default, and how should the product present uncertainty without implying a prediction of an individual's lifespan?

## Category 7 — withdrawal and portfolio strategy questions

24. What withdrawal methods are essential for the first release: fixed-real, percentage-of-current-balance, RMD coordination, and/or configurable guardrails?
25. How much RMD functionality should be implemented initially, including birth-cohort rules, account aggregation, employer-plan exceptions, and inherited-account cases?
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

## Process note

Add new questions with an owner / target phase where useful. Do not silently delete unresolved questions; mark them resolved and link to the decision that closed them.
