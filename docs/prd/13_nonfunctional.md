# §13 Non-functional requirements

> Part of the [PathCaster PRD](README.md). This file has the platform, privacy and security, speed, accessibility and data-quality requirements. Numeric budgets and technology choices are Phase 3 (TAD / TDD) items, as synthesis §9.2 says.

## 13.1 Platform (D14)

- NF-1 A responsive web application with a desktop-optimized planning canvas.
- NF-2 Smaller screens support viewing and basic review. Native mobile or desktop apps, and equal mobile editing, are not launch commitments.
- NF-3 Timeline legibility, accessibility and scenario management must be checked on tablet and phone sizes (D14; D17 usability work).

## 13.2 Privacy and security (D14)

These are gates: no real household data is used, in a beta or later, until each one is defined and tested (D14, D19). User controls are in [F-P8](07_features/rules_transparency.md#f-p8).

- NF-4 A data inventory that states each data item and its purpose.
- NF-5 Encryption in transit and at rest.
- NF-6 Access controls.
- NF-7 Export, deletion and a stated retention period.
- NF-8 Backups and an incident-response plan.
- NF-9 A policy for third-party integrations and telemetry.
- NF-10 Data minimization: no account credentials, full account numbers, beneficiary tax IDs, or diagnoses and health records for ordinary planning. Health inputs are limited to coverage and spending (D14).
- NF-11 Provenance: the system keeps user-entered, imported, administrator-supplied, government-rule-derived and app-estimated values distinct (D14, F-P4).

Still open (Q50): technical controls, retention periods, vendors and the threat model. These are Phase 3 items.

## 13.3 Speed of the what-if loop (pillar 3)

- NF-12 After the user changes an input or applies a scenario action, the affected timeline and its compare view update in real time or near real time (vision §1, pillar 3).
- NF-13 A change recalculates only what it affects: the timeline from the first changed year, and its descendants that inherit the change.
- NF-14 The numeric budget (for example, time to update a 40-year timeline with a tree of N timelines) is set in the TDD after representative tests, and then becomes a test (synthesis §9.2).

## 13.4 Accessibility

- NF-15 Accessibility target: **WCAG 2.2 Level AA** (O-9, option B, approved December 1, 2026). WCAG 2.2 is a W3C Recommendation (December 12, 2024), and content that conforms to it also conforms to WCAG 2.0 and 2.1 ([W3C](https://www.w3.org/TR/WCAG22/)). Walkthrough finding 7: only MaxiFi names a target (WCAG 2.1 AA, as an aim). The 2024 ADA Title II rule uses WCAG 2.1 AA for state and local governments ([DOJ](https://www.ada.gov/resources/2024-03-08-web-rule/)); it does not apply to the app directly. Gate G-4 checks the target before public launch; gate G-5 confirms any legal requirement. WCAG 3 is a draft and is not a target.
- NF-16 Charts and the timeline tree have a text or table alternative (the year detail and the compare table can serve).

## 13.5 Calculation quality

- NF-17 Deterministic engine: the same inputs and rule version give the same results and the same trace (F-E1.6).
- NF-18 Every reference case in the [reference-case file](../foundation/planning/calculation_reference_cases.md) (R01–R15 and HY1–HY7, with all their variants such as HY2-S and HY5-b) is an automated regression test. A rule update or engine change that breaks one is not released (D17, §11.5).
- NF-19 Every result keeps its calculation status, input set and rule version (D11).
- NF-20 Every calculation step writes a trace record (item 9b, [§14 Phase 3 handoff](14_release_open_items.md#phase-3-handoff)).

## 13.6 Data portability and trust

- NF-21 Data portability and user trust do not depend on the business model (D16). Export (F-P8) is available on every plan level.
