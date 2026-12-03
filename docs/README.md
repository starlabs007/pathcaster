# PathCaster — Project Knowledge Base

This repository contains the working product definition, U.S. retirement-domain research, cross-category planning decisions, and session continuity notes for PathCaster, a personal retirement-planning application serving conventional pre-retirees and FIRE planners.

## Find a topic

| I want to… | Open |
|---|---|
| Know the current status and the next step | [`session_handoff.md`](session_handoff.md) |
| Find a feature | `python3 tools/docs_check.py trace F-X1`, or `grep -rn "^| F-" docs/prd/07_features/` ([more grep commands](prd/README.md#find-a-feature-with-grep)) |
| Find a rule value (limit, threshold, age, rate) | The category file, section `## Parameters (United States)`, by its `Cn-Pnn` ID ([category index](foundation/research/strategy_catalog_index.md)) |
| Know why something was decided | [Decision log](foundation/planning/decisions_and_hypotheses.md) (`Dn`); tech decisions in [`tdd/adr/`](tdd/README.md#tech-decisions) (`TD-nnn`) |
| Find an open question | [Open questions](foundation/planning/open_questions.md) (`Qn`) |
| Find the expected result of a calculation | [Reference cases](foundation/planning/calculation_reference_cases.md) (`Rnn`, `HYn`) |
| Understand a finance term | [Glossary](foundation/research/glossary.md) |
| Know what the app calculates, takes as input or only explains | [PRD §8 support matrix](prd/08_support_matrix.md) |
| Know if a feature is near the advice boundary | [PRD §12](prd/12_advice_boundary.md) |
| Add, change, delay or remove a feature | [Feature-change workflow](workflow.md) |
| Update rule values (new year, new law, correction) | [Rule-update steps](workflow.md#rule-updates) |
| Know which IDs a document may cite | [Traceability](#traceability) |
| See how a feature is built | `tdd/areas/<area>.md`, line `Implements:` (Phase 3) |
| See a screen | `design/screens/`, line `Serves:` (Phase 4) |

## Start here

Reading order for a first read:


1. [`session_handoff.md`](session_handoff.md) — current status and next work item.
2. [`foundation/product_vision.md`](foundation/product_vision.md) — product vision, P0 UX, project sequence, and initial product hypotheses.
3. [`foundation/research/strategy_catalog_index.md`](foundation/research/strategy_catalog_index.md) — eight-category taxonomy and detailed category navigation.
4. [`foundation/planning/cross_category_synthesis.md`](foundation/planning/cross_category_synthesis.md) — cross-category integration reference: category ownership, data dependencies, candidate release scope and release sequence.
5. [`foundation/planning/decisions_and_hypotheses.md`](foundation/planning/decisions_and_hypotheses.md) — canonical text of all accepted and deferred decisions, plus remaining hypotheses.
6. [`foundation/planning/open_questions.md`](foundation/planning/open_questions.md) — unresolved product and integration questions.
   Also in `foundation/planning/`: [`calculation_reference_cases.md`](foundation/planning/calculation_reference_cases.md) — hand-checked D17 calculation reference cases (2026 values): rule cases and household-year cases.
7. [`prd/README.md`](prd/README.md) — the PRD (approved December 1, 2026): index, feature grep commands and the rules for keeping it current.
8. [`foundation/research/personas_and_market_observations.md`](foundation/research/personas_and_market_observations.md), [`foundation/research/competitor_landscape.md`](foundation/research/competitor_landscape.md) and [`foundation/research/regulatory_considerations.md`](foundation/research/regulatory_considerations.md) — validation and boundary context.
9. [`foundation/research/glossary.md`](foundation/research/glossary.md) — short definitions of the finance and project terms, with owner categories and sources.

## Repository map

```text
foundation/              Inputs to the PRD: they change only when facts or decisions change
  product_vision.md      Product vision
  research/              Domain research, market research, category index and glossary
    categories/          One detailed file per strategy category
  planning/              Integration reference, decisions, open questions, calculation reference cases
prd/                     PRD: index, product, journeys, support matrix, calculation, rules, advice, gates
  07_features/           Features by area (one file per area; one grep-able row per feature)
tdd/                     Technical design: index, area files, shared files
  adr/                   Tech decisions (TD-nnn), one file each
archive/                 History: original handoff, PRD discovery pass, PRD-readiness review, implementation priorities
session_handoff.md       Compact continuity document
workflow.md              Feature-change workflow and rule-update steps
```

## Research and planning status

| Area | Status |
|---|---|
| Phase 1 — Domain research | Closed by D18 (November 23, 2026); persona and competitor validation carried forward |
| Phase 2 — App refinement and PRD | Closed December 1, 2026: PRD approved and merged to `dev` (PR #28) in [`prd/`](prd/README.md); product decisions are in the [decision log](foundation/planning/decisions_and_hypotheses.md) |
| Phase 3 — Tech stack and TAD / TDD | In progress: tech stack decision ([TDD index](tdd/README.md)), then the Phase 3 handoff list in [PRD §14](prd/14_release_open_items.md) |
| Category 1 — Accumulation and savings optimization | Working pass complete |
| Category 2 — Tax optimization | Working pass complete |
| Category 3 — Retirement timing and transition | Working pass complete |
| Category 4 — Early retirement and bridge funding | Working pass complete |
| Category 5 — Healthcare planning | Working pass complete |
| Category 6 — Social Security and guaranteed income | Working pass complete |
| Category 7 — Withdrawal and portfolio strategies | Working pass complete |
| Category 8 — Risk, protection, and legacy | Working pass complete |
| Cross-category synthesis | Added November 21, 2026; reorganized as the integration reference November 24, 2026 |
| Persona / market validation | Preliminary hypotheses; formal target-user interviews deferred to a later phase by D17 |
| Competitor landscape | Initial scan complete; D17 walkthroughs (desk review of 8 products, 3 hands-on runs) in `foundation/research/competitor_walkthroughs.md` (November 29, 2026) |
| PRD discovery / decision pass | Archived November 24, 2026; drafted November 21, 2026. Decision status is in the [decision log](foundation/planning/decisions_and_hypotheses.md); accepted validation work pending |
| PRD | Approved December 1, 2026 (PR #28 merged to `dev`): D17 approvals 1–5, 119 scored features, open items O-1 to O-9 and review findings 1–19 closed. Effort and RICE rank are done in Phase 3 |

The eight category catalogs contain **76 strategy entries**. Catalog inclusion does not imply first-release calculation support.

## Documentation and research rules

- **Facts vs. conclusions:** category research should distinguish verified rules, product implications, recommendations, and open questions.
- **Time-sensitive rules:** tax limits, thresholds, and benefit rules are historical snapshots with verification dates. Recheck primary sources before product implementation or user-facing calculations.
- **Dates:** all dates are Pacific time (America/Los_Angeles), the owner's time zone, not UTC. Convert a UTC timestamp before writing it as a date.
- **No implied approval:** a proposed priority or hypothesis is not a confirmed product decision unless recorded as such.
- **Cross-category ownership:** use the strategy index, category boundary sections, and cross-category synthesis to avoid duplicated calculations or conflicting ownership.
- **Shared calculation contracts:** use explicit person, account, scenario, effective-period, gross/taxable/net, provenance, and rule-version context for cross-category values.
- **Cite a source for every factual claim:** Prefer primary sources (IRS, SSA, Medicare.gov, CMS, peer-reviewed research) over blogs.
- Keep CONCEPTS (how a strategy works, its trade-offs) separate from PARAMETERS (dollar limits, tax brackets, ages, percentages). Give every parameter its value, the year it applies to, and its source.
- Say when the experts disagree (e.g., safe withdrawal rates) instead of choosing one answer.
- Mark anything likely to change soon (pending legislation, annual adjustments).

## Traceability

Approved December 2, 2026 (docs reorganization, Decision 3, option D). These rules keep research, PRD, TDD, design, code and tests aligned with few doc changes per pull request.

**Rule: cite upstream, never downstream.** A document names the IDs it uses from the layers above it. It never lists the documents below it. So a new TDD section or screen changes no PRD file, and `trace` finds what a PRD change affects.

```text
foundation (D, Q, A, Cn-Pnn, R, HY)  →  PRD (F-, NF-, G-, O-)  →  TDD (TD-) / design (SC-)  →  code and tests
```

| Where | Citation line | Example |
|---|---|---|
| PRD feature section | `Links:` | `D7; C2-P25; cases R01, R02` |
| TDD section | `Implements:` and `Uses:` | `Implements: F-X1, F-X2.4` / `Uses: C2-P25, R01` |
| Screen file | `Serves:` | `Serves: F-T2, F-E3` |
| Test | ID in the test name or docstring | `test_R01_a_mfj_under_65`, `F-X1.AC1` |

**Where each ID is defined**

| ID | What it is | Defined in |
|---|---|---|
| `F-X1`, `F-X1.2`, `F-X1.AC1` | Feature, requirement, acceptance criterion | [PRD §7](prd/07_features/README.md) area file: summary row (feature), section (requirement, criterion) |
| `NF-n` | Non-functional requirement | [PRD §13](prd/13_nonfunctional.md) |
| `G-n` | Release gate | [PRD §14](prd/14_release_open_items.md#14-release-gates) |
| `O-n` | Open item found while writing the PRD | [PRD §15.1](prd/14_release_open_items.md#151-items-found-while-writing-this-draft) |
| `Dn` | Product decision | [Decision log](foundation/planning/decisions_and_hypotheses.md) |
| `Qn` | Question | [Open questions](foundation/planning/open_questions.md) |
| `An` | Calculation assumption | [Reference cases, assumptions](foundation/planning/calculation_reference_cases.md#assumptions-and-unverified-items) |
| `Cn-Pnn` | Rule parameter: value, year, source, change risk | Category file `n`, `## Parameters (United States)` ([index](foundation/research/strategy_catalog_index.md)) |
| `Rnn`, `Rnn-x` | Single-rule reference case | [Reference cases, Part 1](foundation/planning/calculation_reference_cases.md) |
| `HYn` | Household-year reference case | [Reference cases, Part 2](foundation/planning/calculation_reference_cases.md#part-2-household-year-cases) |
| `TD-nnn` | Tech decision (ADR) | `tdd/adr/TD-nnn-<slug>.md` ([TDD index](tdd/README.md)) |
| `SC-nn` | Screen | `design/screens/SC-nn-<slug>.md` (Phase 4) |

Named approvals (Approval 1–5, batches, review findings) are listed in the [PRD approval record](prd/approvals.md).

A TDD, design, code or test file cites a Later feature only in a section whose heading (or line) says "deferred", and never cites an Out feature.

**Tool:** [`tools/docs_check.py`](../tools/docs_check.py) (Python 3.9+, standard library only). Run from the repository root:

```sh
python3 tools/docs_check.py check                  # all checks; CI runs this on every pull request
python3 tools/docs_check.py trace F-X1             # where an ID is defined and every place that cites it, by layer
python3 tools/docs_check.py matrix --tier Launch   # feature table: decisions, parameters, cases, TDD / design / code / test counts
```

`check` gives an **error** for: an ID that is not defined; an ID defined twice; a feature without exactly one summary row, or a Launch feature without its anchor and heading; an Out (or not deferred Later) feature cited below the PRD; a mismatch between the §12.2 list and the §7 advice flags or tiers; a broken link or anchor. It gives a **warning** when a layer cites an ID from a layer below it. `docs/archive/` is history: only its links are checked. The matrix is printed, not committed.

**Coverage gates** (off now; turned on in `GATES` in the script when the phase ends): Phase 3, every Launch feature has a TDD `Implements:` line; Phase 4, every Launch feature is cited in `design/`; Phase 5, every reference case has a test.

## Scope and disclaimer

The research assumes the U.S. retirement and tax system. It is product research, not tax, legal, investment, or financial advice. Regulatory boundaries require qualified legal review.
