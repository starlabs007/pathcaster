# Foundation

> The inputs to the PRD: product vision, domain and market research, and planning. These files change only when a fact, a source or a decision changes, not when a feature is built. Index of all docs: [docs/README.md](../README.md).

## What is here

| File or folder | What it holds | IDs it defines |
|---|---|---|
| [product_vision.md](product_vision.md) | Product brief, P0 experience, the five project phases, first hypotheses | — |
| [research/](research/) | Category research (concepts and parameter tables), strategy catalog index, key ages, trigger types, glossary, personas, competitors, regulatory notes | `Cn-Pnn` (parameters, in [`research/categories/`](research/categories/)) |
| [planning/decisions_and_hypotheses.md](planning/decisions_and_hypotheses.md) | Product decisions and working hypotheses | `Dn` |
| [planning/open_questions.md](planning/open_questions.md) | Open, closed and merged questions | `Qn` |
| [planning/calculation_reference_cases.md](planning/calculation_reference_cases.md) | Hand-checked calculation cases and assumptions; test oracle for the PRD and the TDD | `Rnn`, `HYn`, `An` |
| [planning/cross_category_synthesis.md](planning/cross_category_synthesis.md) | Category ownership, data flow, data contract, scope rules | — |

## What is not here

- Features, requirements and release tiers: [PRD](../prd/README.md).
- Technical design and tech decisions: `docs/tdd/` (Phase 3).
- Screens and design: `docs/design/` (Phase 4).
- History: [archive](../archive/).

## Rules

- Files here cite only other foundation IDs (`Dn`, `Qn`, `An`, `Cn-Pnn`, `Rnn`, `HYn`). They do not list PRD, TDD or design items ([Traceability](../README.md#traceability)).
- Keep concepts apart from parameters. A parameter has a value, the year it applies to, a source and a change risk.
- Cite a source for every factual claim, and prefer primary sources.
