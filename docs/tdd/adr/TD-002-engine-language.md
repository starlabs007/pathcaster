# TD-002 Engine language: Rust, compiled to WebAssembly

**Status:** Accepted. Approved by the project owner December 2, 2026 (option B).
**Uses:** TD-001, D11, F-E1, F-E2, F-P10, NF-12, NF-13, NF-17, NF-18, NF-20.

## Context

- TD-001 rule 1: the engine is a pure library that runs in a Web Worker on the web and in the Tauri webview on the desktop.
- The engine is the largest and most tested part: D11 stages 1–8, the stage 7 loop (F-E1, F-E2), a trace record for every step (NF-20, F-P10), and every reference case as a regression test (NF-18). It must be deterministic (NF-17).
- Size of the work: a 40-year timeline with about 10 forks is roughly 10,000 to 20,000 stage steps. Any of the options is fast enough (NF-12, NF-13), so speed does not decide.
- The UI is TypeScript in every option. `tools/` is already Python.

## Options

| | A. TypeScript | B. Rust, compiled to WebAssembly (WASM) | C. Python in the browser (Pyodide) |
|---|---|---|---|
| Languages in the app | One | Two: Rust engine, TypeScript UI | Two: Python engine, TypeScript UI |
| Load and start | Small | Small WASM file | Large runtime download, slower first start |
| Types and money | Needs care with numbers (decision 3) | Strong types; decimal crates with WASM support | Standard `decimal` module |
| Tooling state | Mature | Core mature; build glue less settled (see Consequences) | Works; few product engines run this way |

## Decision

**Option B**, the project owner's choice. The engine is written in Rust and compiled to WebAssembly (target `wasm32-unknown-unknown`) with wasm-bindgen. The TypeScript UI calls it in a Web Worker. Python stays for the tools in `tools/` (docs check, rule data checks, reference-case scripts).

## Rules

Cite them as "TD-002 rule n".

1. **Two crates.** The engine crate is pure Rust with no WASM or browser dependency. A thin binding crate exposes it to TypeScript with wasm-bindgen. This keeps TD-001 rule 1 and lets all engine tests run as native Rust (`cargo test`).
2. **One engine path.** The desktop app runs the same WASM engine in its webview. It does not call the engine natively through Tauri commands, because that is a second code path (data goes as JSON over IPC). A change needs a new ADR.
3. **Types come from Rust.** The TypeScript types for engine inputs, results and trace records are generated from the Rust types (for example with tsify), not written by hand.
4. **Data crosses the boundary in large pieces**: one call per recalculation, not one per stage or year.

## Consequences

- **Tooling (checked December 2, 2026):** wasm-bindgen moved from the archived rustwasm org to a new org with new maintainers and is still released. wasm-pack moved to one long-time maintainer and is still released; some projects use `cargo build`, `wasm-bindgen-cli` and `wasm-opt` instead. The build pipeline and the Vite integration are chosen with decision 12 (repo layout and build tools).
- **Debugging:** source-level debugging of Rust in browser DevTools is not well supported (Chrome's guide covers C/C++ only). Most debugging and all reference-case tests run natively (rule 1). Browser tests (decision 11) cover the binding crate and the worker.
- **Number type:** decided with decision 3. `rust_decimal` has a WASM feature and is a candidate.
- **New language in the project:** Rust is new to this repository. Code review and the reference-case tests (NF-18) are the guard.
- **Desktop:** no change to the Tauri 2 route (TD-001). Tauri's own core is also Rust.

## Sources

Checked December 2, 2026.

- Rust blog, [Sunsetting the rustwasm GitHub org](https://blog.rust-lang.org/inside-rust/2025/07/21/sunsetting-the-rustwasm-github-org) (July 21, 2025).
- Nick Babcock, [Life after wasm-pack: an opinionated deconstruction](https://nickb-dev.pages.dev/blog/life-after-wasm-pack-an-opinionated-deconstruction) (September 18, 2025).
- Debian package tracker: [wasm-bindgen](https://tracker.debian.org/pkg/src:rust-wasm-bindgen) (upstream 0.2.130 available), [wasm-pack](https://tracker.debian.org/pkg/wasm-pack) (0.15.1 packaged December 2026).
- [tsify](https://docs.rs/crate/tsify/latest) 0.5.8 (August 2026); [rust_decimal](https://docs.rs/crate/rust_decimal/latest) 1.43.0 (September 2026).
- Chrome for Developers, [Debug C/C++ WebAssembly](https://developer.chrome.com/docs/devtools/wasm).
- Tauri, [Calling Rust from the frontend](https://v2.tauri.app/develop/calling-rust/).
- Pyodide, [314.0 release](https://blog.pyodide.org/posts/314-release) (June 2026); Microsoft, [TypeScript 7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/) (July 2026).
