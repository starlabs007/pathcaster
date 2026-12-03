# TD-003 Number type: rust_decimal, with explicit rounding

**Status:** Accepted. Approved by the project owner December 2, 2026 (option C).
**Uses:** TD-001, TD-002, A2, D12, O-8, F-E1, F-E2, F-E6, F-P10, NF-14, NF-17, NF-18; deferred section: F-W6.

## Context

- Tax forms round at set lines. Example: the Form 8962 method (A2) drops the decimals of % FPL, keeps the applicable figure to 4 places and rounds the required contribution to whole dollars.
- Some steps divide (for example Form 8606 ratios). The stage 7 loop (F-E1, F-E2) finds amounts to the cent.
- PRD §11.1 gives every indexed rule value a Rounding field (O-8).
- The same inputs must give the same result in native tests and in the browser (NF-17, NF-18, TD-002 rule 1).

## Options

| | A. f64 (binary float) | B. Integer cents (i64) plus own fixed-point rates | C. rust_decimal (128-bit decimal, about 28 digits) |
|---|---|---|---|
| Exact cents | No: 0.10 is not exact, so a "round half" step can go the wrong way | Yes | Yes |
| Same result native and in WASM | Basic arithmetic yes; `powf`, `exp` and `ln` are non-deterministic by the Rust docs | Yes | Yes |
| Rounding rules | Own code | Own code | Built-in strategies (half away from zero, half to even, toward zero, and others) |
| Percent and ratio math | Easy | Own fixed-point rules for rates and division | Built in |
| Speed | Fastest | Fast | Slower; ample for the work size in TD-002 |

## Decision

**Option C.** All engine money, rates and ratios use `rust_decimal::Decimal`.

## Rules

Cite them as "TD-003 rule n".

1. **No binary float in engine math.** The engine crate denies float arithmetic with a lint. Charts may convert to f64 after the engine returns, for display only.
2. **Rounding is an explicit, named step.** Each rounding names its strategy and its place (whole dollars, cents, 4 decimals). The strategy for a rule value comes from its Rounding field (PRD §11.1). Values are not rounded between steps unless a rule says so, as in the reference cases.
3. **No transcendental functions** (`powf`, `exp`, `ln`). Growth and inflation are applied year by year with multiplication. A need for one of them needs a new ADR.
4. **Money crosses the WASM boundary as decimal strings**, not JSON numbers, in both directions. The plan file (TD-001 rule 3) stores decimals as strings too.
5. **Division states its precision** where the result does not end (for example 1/3): the code rounds the result to a stated number of places with a named strategy, and the trace record (F-P10) shows it.
6. **One project money type.** Engine code uses a project type alias (`Money`) and project helper functions for arithmetic and rounding, not `rust_decimal::Decimal` directly. This keeps the route in "Deferred: Monte Carlo" below open at no cost now.

## Consequences

- Engine code is a little longer than with f64, and slower. The work size (TD-002) makes the speed cost small; the performance budget (NF-14) is still measured in the TDD.
- The rule data schema (decision 10) stores the rounding strategy in a form that maps to a `RoundingStrategy` value.
- The TypeScript UI parses decimal strings for display and uses its own formatting. It does no money math: the engine also returns the today's-dollar values for F-E6, so the conversion uses the same decimal rules.

## Deferred: Monte Carlo (F-W6)

F-W6 is tier Later (D12). A single success score is out of scope (D12), so a Monte Carlo view shows ranges, not one score. This section keeps a fast route open; it is not launch scope.

**Measured December 2, 2026** (a loop like one tax step: multiply, compare, round to cents; cloud test machine; WASM run in Node 22):

| | Native | WASM |
|---|---|---|
| rust_decimal | 206 ns per step | 257 ns per step |
| f64 | 16 ns per step | 20 ns per step |

**Estimate** (assumes about 300 such steps per engine year, with the stage 7 loop; to be replaced by the NF-14 measurement): one 40-year path takes about 3 ms with rust_decimal. In one worker, 1,000 paths take about 3 s and 10,000 paths about 31 s; with f64, about 0.25 s and 2.4 s. The launch projection (about 10 timelines) takes about 0.03 s.

**Route if F-W6 is promoted** (needs a new ADR):

1. Make the engine generic over its number type (possible because of rule 6): rust_decimal for the normal projection, f64 for Monte Carlo paths only. Rule 1 then applies to the normal projection. Rounding rules still run on each path.
2. Run paths in parallel Web Workers, one per CPU core.
3. Write no trace records for Monte Carlo paths; a user can open one path as a normal projection to see its trace.
4. Show results as paths finish.

## Sources

Checked December 2, 2026.

- [rust_decimal](https://docs.rs/rust_decimal/latest/rust_decimal/) 1.43.0 and its [RoundingStrategy](https://docs.rs/rust_decimal/latest/rust_decimal/enum.RoundingStrategy.html) list.
- Rust standard library, [f64::powf](https://doc.rust-lang.org/std/primitive.f64.html#method.powf): "The precision of this function is non-deterministic."
- WebAssembly design, [Nondeterminism](https://github.com/WebAssembly/design/blob/main/Nondeterminism.md): float results are deterministic except NaN bits.
