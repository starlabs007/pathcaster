# Data model

> Part of the [PathCaster TDD](README.md). This file has the schema of a plan: what a plan file holds, how values and timelines are stored, and the fact or plan-choice class of every input (PRD §14, Phase 3 handoff item 4). Each section is approved by the project owner before merge.

## Plan scope

Implements: F-P8.1, F-P8.4, F-P8.AC1
Uses: D3, D4, F-H3, F-T8, F-T9, F-P2, F-P10, F-E6, NF-10, NF-17, TD-001, TD-006

Approved by the project owner December 3, 2026 (option A).

**One plan = one household and its whole timeline tree.** A device can hold many plans. The household is the unit that shares facts (F-H3) and holds the tree (D4), so it is the unit that the user saves, moves and backs up.

**"Export all"** (F-P8.1, F-P8.AC1) writes one bundle file that holds a list of plans, each in the plan-file format. Import accepts a plan file or a bundle file.

### In the plan file

| Item | Why |
|---|---|
| Header: format name, schema version, app version, time saved | Upgrades and support |
| Household facts profile | Facts are shared by all timelines (F-H3) |
| All timelines, archived ones included | The tree (D4). An archived timeline can be restored (F-T8) |
| The scenario actions of each timeline, with name, source and undo | F-T9. Undo is part of the plan, not of the screen |
| The rule-set version of each timeline | F-P2 |
| Short labels for people, accounts and timelines, chosen by the user | The user tells items apart without legal names |

### Not in the plan file

| Item | Where it is instead |
|---|---|
| Results: year detail, outcome strip, charts, stress-case results | Calculated again from the inputs; the engine is deterministic (NF-17) |
| Calculation traces | Made on demand by running the year again (F-P10.7) |
| Rule data and reference-panel sources | Bundled in the app (TD-001 rule 4). The plan keeps only the rule-set version and the values the user entered |
| Screen state: selected timeline, open panels, dollar toggle (F-E6), chart options | A device settings store. It is not exported |
| Account numbers, legal names, tax IDs, sign-in details, health records | Never stored. The schema has no field for them (F-P8.4, NF-10) |

The app keeps earlier rule sets so that a rule update can show old and new values (F-P2). That is part of the rule data store; the plan file only names the version.
