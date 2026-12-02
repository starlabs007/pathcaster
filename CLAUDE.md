# PathCaster: rules for coding agents

PathCaster is a retirement-planning app (United States, federal rules). The product docs are in `docs/`. The app code will be in this repository.

## Start here

1. `docs/README.md`: "Find a topic" table, ID table and the Traceability rules.
2. `docs/session_handoff.md`: current phase and next step.
3. `docs/workflow.md`: steps to add, change, delay, promote or remove a feature.

Open only the files the task needs. Each PRD topic is in one file (`docs/prd/README.md` has the index).

## Rules

- **Cite upstream, never downstream.** foundation (D, Q, A, Cn-Pnn, R, HY) → PRD (F-, NF-, G-, O-) → TDD (TD-) / design (SC-) → code and tests. A TDD section has `Implements:` and `Uses:` lines; a screen has a `Serves:` line; a test names its `Rnn` case or `F-…ACn` criterion.
- **IDs are permanent.** Never renumber or reuse one. A dropped feature stays with tier Out.
- **Values are not written in the PRD, the TDD or the code comments.** Name the parameter ID (for example C2-P11). Values, years and sources are in the category parameter tables.
- **Do not cite an Out feature** below the PRD. Cite a Later feature only in a section marked "deferred".
- **Delivery status is not in the docs.** "Built", "in progress" and release dates go in GitHub issues and milestones.
- **A change of scope, tier or an approved rule needs the project owner's approval** before merge (see `docs/workflow.md`).
- **Git history is the change log.** No dated change notes in the text, except approval dates.
- **Dates are Pacific time** (America/Los_Angeles), not UTC.
- **No personalized advice.** Read PRD §12 (`docs/prd/12_advice_boundary.md`) before you work on a feature with Advice = Yes.

## Commands

```sh
python3 tools/docs_check.py check        # must give 0 errors before a pull request (CI runs it)
python3 tools/docs_check.py trace F-X1   # where an ID is defined and every place that cites it
python3 tools/docs_check.py matrix       # feature traceability table
```
