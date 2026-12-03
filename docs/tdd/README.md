# PathCaster TDD

> Technical design for the first release. Start here. This file is the index and the rules for the TDD. Open only the file you need.

The TDD sits below the PRD: it cites PRD and foundation IDs and never lists the files below it ([Traceability](../README.md#traceability)).

## Layout

| Path | What it holds |
|---|---|
| `README.md` | This index |
| `adr/TD-nnn-<slug>.md` | Tech decisions (ADRs), one file each |
| `areas/<area>.md` | How the features of one PRD §7 area are built. Same file names as [`prd/07_features/`](../prd/07_features/README.md#area-files), so a code change touches one PRD area file and one TDD area file at most |
| Shared files (for example the data model, the rule data store, the test plan, the privacy and security design) | Design that more than one area uses. Each file is added when its first section is written |
| [`data_model.md`](data_model.md) | Data model: what a plan file holds, value shapes, the timeline tree, and the class of every input |

An area or shared file starts each section with its citation lines:

```markdown
## Stage 7 tax and withdrawal loop
Implements: F-E1, F-E2
Uses: D11
```

## Tech decisions

| ID | Decision | Status |
|---|---|---|
| [TD-001](adr/TD-001-architecture.md) | Architecture: local-first static web app, with a Tauri 2 desktop route | Accepted December 2, 2026 |
| [TD-002](adr/TD-002-engine-language.md) | Engine language: Rust, compiled to WebAssembly | Accepted December 2, 2026 |
| [TD-003](adr/TD-003-number-type.md) | Number type: rust_decimal, with explicit rounding | Accepted December 2, 2026 |
| [TD-004](adr/TD-004-frontend.md) | Frontend: React, React Aria Components and the React Compiler | Accepted December 2, 2026 |
| [TD-005](adr/TD-005-charts-and-tree.md) | Charts and timeline tree: Recharts, visx, and an SVG tree with d3-hierarchy | Accepted December 3, 2026 |
| [TD-006](adr/TD-006-backend.md) | Backend: none at launch | Accepted December 3, 2026 |

## ADR format

Each ADR has: title (`# TD-nnn <decision>`), **Status** (with the owner's approval date), **Uses** (upstream IDs), Context, Options (table), Decision, Consequences, and Sources (with the date checked). IDs are permanent. A new decision that replaces an old one gets a new ID; the old ADR's status changes to "Replaced by TD-nnn".
