## Summary

<!-- What changes and why. -->

## Type

- [ ] Feature change: approved in issue # <!-- docs/workflow.md -->
- [ ] Builds a feature as written (no PRD change)
- [ ] New parameter values (parameter tables only)
- [ ] Fix with no change in meaning (typo, link, wording)
- [ ] Other:

## Traceability

<!-- The IDs this PR implements or cites, for example: Implements F-X1, F-X2.4. Uses C2-P25, R01-a. -->

## Layer checklist (feature changes only)

- [ ] Research: parameters (Cn-Pnn) with value, year and source
- [ ] Planning: decision (Dn), question (Qn), reference case (Rnn, HYn)
- [ ] PRD: area file row and section; §8 row; §12.2 row; Later and Out table; Basis has the approval date and issue number
- [ ] TDD: sections that cite the ID; data model; rule store; ADR
- [ ] Design: screens that cite the ID; limit and warning text
- [ ] Code and tests: tests by Rnn or F-…ACn; code removed or behind a flag
- [ ] Handoff: only if the phase or next step changes

## Checks

- [ ] `python3 tools/docs_check.py check` gives 0 errors
