# TD-005 Charts and timeline tree: Recharts, visx, and an SVG tree with d3-hierarchy

**Status:** Accepted. Approved by the project owner December 3, 2026.
**Uses:** TD-001, TD-002, TD-003, TD-004, F-E7, F-T4, F-T5, NF-15, NF-16, G-4.

## Context

- F-E7: each timeline has a chart of balances by year and a chart of income against spending by year. F-E7.AC1: the chart value for a year equals the year-detail value.
- F-T4: one view shows all active timelines as a tree, with each parent link and fork year. F-T5 compares 2 or more timelines.
- NF-15: WCAG 2.2 Level AA, checked at gate G-4. NF-16: charts and the timeline tree have a text or table alternative.
- TD-004: React with the React Compiler. Imperative d3 or chart code runs only in effects or refs.
- TD-003: engine money crosses WASM as decimal strings.
- The charts must also be able to show ranges (bands), for a later Monte Carlo view (see "Deferred").

## Options

Charts:

| | A. Recharts 3 | B. Apache ECharts 6 | C. visx | D. Highcharts |
|---|---|---|---|---|
| Model | React SVG components | Options object; canvas by default, SVG optional | Low-level React parts over d3 | Options object, React wrapper |
| Keyboard and screen reader | `accessibilityLayer` on by default (arrow keys move the tooltip) | Off by default; turn on with `aria.show` and import the ARIA component | We write it | Accessibility module |
| Range band | `Area` with `[low, high]` values | Yes | We draw it | Yes |
| Work per chart | Low | Low | High | Low |
| Licence | MIT | Apache 2.0 | MIT | Paid for a public site (SaaS licence; Core is 366 USD per seat) |

Observable Plot and Chart.js were also checked on December 2, 2026 and not kept.

Timeline tree:

| | A. Own SVG with d3-hierarchy layout | B. React Flow (`@xyflow/react`) |
|---|---|---|
| Fit | Fixed year axis, forks like a git graph; layout is a pure function | General node editor: drag, pan, zoom, minimap |
| Accessibility | We write keyboard use and labels | Has keyboard and ARIA support, built for node editing |
| Size and work | Small library; more of our own code | Larger library; less layout code |

## Decision

- **Charts: Recharts 3** for all standard charts (F-E7 line and area charts, F-T5 compare charts).
- **visx** only for a chart that Recharts cannot draw.
- **Timeline tree (F-T4): own React SVG component.** `d3-hierarchy` (`d3.tree`) computes the node positions; React draws the SVG. The x axis is the year, so a fork sits at its fork year.
- **React Flow** is added only if the Phase 4 design needs drag, pan or zoom in the tree.

## Rules

Cite them as "TD-005 rule n".

1. **Recharts first.** Use visx only when Recharts has no fitting chart. The pull request says why.
2. **Keep the accessibility layer on.** Never set `accessibilityLayer` to `false`. Each chart has a title and a short description.
3. **Every chart and the tree has a text or table alternative** (NF-16), reachable by keyboard from the chart. The year detail and the compare table can be that alternative.
4. **Chart values come from engine output.** Convert the decimal string to a number only to place a mark. Labels, tooltips and the table alternative show the formatted decimal string, so a chart value equals the year-detail value (F-E7.AC1).
5. **No d3 DOM code.** Use d3 only for pure functions (layout, scales). React renders all SVG (TD-004).
6. **The tree uses the tree keyboard pattern:** arrow keys move between timelines, Enter opens one (F-T4.2), and each node has a label with its name and fork year. Use React Aria hooks where they fit (TD-004 rule 5). Tests come with decision 11.
7. **Color is never the only signal.** Lines and bands also differ by label, line style or pattern (WCAG 2.2, criterion 1.4.1).
8. **Adding React Flow needs owner approval** in its own pull request, with the design need that asks for it.

## Consequences

- One chart library covers launch. Recharts uses d3 parts inside, so `d3-hierarchy` adds little size.
- The tree is our own code. We own its layout edge cases (many forks in one year, deep trees) and its keyboard tests.
- Recharts draws SVG. Launch charts have about one point per year for a few series, so SVG speed is not a limit.
- Pin exact versions for Recharts and visx, and update each in its own pull request (same as TD-004 rule 4).
- Chart colors and styles are Phase 4 design work.

## Deferred: Monte Carlo (F-W6)

F-W6 is tier Later. This section keeps the chart route open; it is not launch scope.

- **Fan chart:** Recharts `Area` with `[low, high]` values for each percentile band (for example an outer band and an inner band), with a `Line` for the median. Rule 7 applies: bands also have labels.
- **The worker sends percentiles per year, not every path.** The chart never gets thousands of paths, so SVG stays fast.
- **Table alternative** (rule 3): the percentile values by year.

## Deferred: calculation trace flowchart (F-P11)

F-P11 is tier Later. When it is promoted, choose between React Flow and own SVG in a new ADR.

## Sources

Checked December 3, 2026. Versions are from the npm registry on that date.

- `recharts` 3.11.3 (November 29, 2026, MIT); `@visx/visx` 4.0.0 (June 11, 2026, MIT); `d3-hierarchy` 3.1.3 (November 3, 2026, ISC); `@xyflow/react` 13.0.3 (November 23, 2026, MIT). All support React 19.
- Recharts 3.11.3 package, `types/util/types.d.ts`: `accessibilityLayer` "Turn on accessibility support for keyboard-only and screen reader users", `@defaultValue true`.
- Recharts, [Area API](https://recharts.github.io/en-US/api/Area/): a `dataKey` that returns a tuple of two values renders a ranged Area.
- D3, [d3.tree](https://d3js.org/d3-hierarchy/tree): Reingold–Tilford "tidy" layout; assigns `x` and `y` to each node.
- Apache ECharts, [Web accessibility](https://echarts.apache.org/handbook/en/best-practices/aria): "turned off by default"; turn on with `aria.show`.
- Highcharts, [Shop](https://shop.highcharts.com/): Core 366 USD per seat; a public website needs a SaaS licence.
