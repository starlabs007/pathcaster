# TD-004 Frontend: React, React Aria Components and the React Compiler

**Status:** Accepted. Approved by the project owner December 2, 2026 (React).
**Uses:** TD-001, TD-002, D14, NF-1, NF-2, NF-3, NF-12, NF-15, NF-16, G-4.

## Context

- TD-001: a static single-page app that loads from local files (rule 6) and also runs in the Tauri 2 webview. TD-002: the engine runs in a Web Worker, so UI render speed is not the main speed limit.
- D14 and NF-1 to NF-3: a desktop planning canvas; phones and tablets show and review.
- NF-15: WCAG 2.2 Level AA, checked at gate G-4. NF-16: charts and the timeline tree have a text or table alternative.
- The P0 view needs strong chart and tree libraries (decision 5).

## Options

| | A. React + React Aria Components | B. Vue 3 + Reka UI | C. Svelte 5 + Bits UI | D. SolidJS + Kobalte |
|---|---|---|---|---|
| Ecosystem | Largest | Large | Medium | Smallest |
| Charts (decision 5) | Recharts (keyboard and screen-reader layer on by default), visx, ECharts, Plot | ECharts (accessibility off by default, canvas by default), Plot | Fewer | Few |
| Timeline tree | React Flow, or own SVG with d3-hierarchy | Vue Flow (same xyflow team), or own SVG | | |
| Accessible components | Publishes a screen-reader test matrix | Active; no test matrix found | WAI-ARIA claims | WAI-ARIA claims |
| Tauri 2 starter template | Yes | Yes | Yes | Yes |

The owner removed C and D, then chose A over B.

## Decision

- **React 19 with TypeScript**, built with **Vite** as a plain single-page app. No server framework (for example Next.js), because of TD-001.
- **React Aria Components** for interactive parts (buttons, menus, dialogs, lists, trees, tables, date and number fields). Styling is our own.
- **React Compiler 1.0** is on for all app code.

## Rules

Cite them as "TD-004 rule n".

1. **No manual memoization in new code.** The compiler adds it. Use `useMemo`, `useCallback` or `memo` only where a measurement shows a need, with a comment that says why.
2. **Follow the Rules of React.** No mutation of props, state or values during render. When the compiler finds code that may break the rules, it skips that component. A break it does not find can still cause a bug, so CI runs the `eslint-plugin-react-hooks` recommended preset, which includes the compiler rules, and fails on errors.
3. **`"use no memo"` is only for short debugging** and is removed before merge.
4. **Pin the compiler to an exact version**, as the React team recommends, and update it in its own pull request.
5. **Accessible parts first.** Use a React Aria component where one exists before writing a custom one. A custom interactive part (for example in the timeline tree) needs keyboard use and screen-reader labels, and a test (decision 11).
6. **No routing that needs a server.** Use hash or in-memory routing (TD-001 rule 6).

## Consequences

- **Compiler setup:** Vite 8 with `@vitejs/plugin-react` 6 no longer uses Babel by default. The stable route runs `babel-plugin-react-compiler` through a Babel plugin step before the React plugin. A native Oxc port (in `@vitejs/plugin-react` 6.1 and later) is about 10 times faster but was marked experimental in August 2026. Start with the stable route; move to Oxc in its own pull request when it is stable. The exact setup is part of decision 12 (build tools).
- **Libraries:** the compiler changes our code, not library code. d3 layout functions are pure and are safe. Imperative d3 or chart code runs in effects or refs. The compiler's `incompatible-library` lint flags known problem libraries.
- **Phones and tablets:** React Aria is tested with VoiceOver on iOS and TalkBack on Android, which helps the NF-3 checks.
- **State management and data fetching from the worker** are TDD items.

## Sources

Checked December 2, 2026. Versions are from the npm registry on that date.

- React 19.3.1 (October 2026); Vite 8.4.1 and `@vitejs/plugin-react` 6.3.1 (December 2, 2026); `react-aria-components` 1.23.0 (December 2, 2026); `reka-ui` 2.12.0 (November 2026).
- React, [React Compiler v1.0](https://react.dev/blog/2025/10/07/react-compiler-1) (October 7, 2025): production-ready; React 17 and later; keep or carefully test existing memoization; lint rules in `eslint-plugin-react-hooks`; pin the version without good test coverage.
- React, [Debugging the compiler](https://react.dev/learn/react-compiler/debugging): skipped components and `"use no memo"`.
- Oxc, [React Compiler support](https://oxc.rs/blog/2026-08-18-react-compiler-support) (August 18, 2026): native port, experimental Vite integration.
- recca0120, [React Compiler 1.0 + Vite 8](https://recca0120.github.io/en/2026/04/14/react-compiler-vite-v6/) (April 14, 2026): Babel plugin setup after `@vitejs/plugin-react` 6.
- React Aria, [Quality](https://react-aria.adobe.com/quality): screen readers tested (VoiceOver on macOS and iOS, JAWS, NVDA, TalkBack); 30+ languages.
- Tauri, [Create a project](https://v2.tauri.app/start/create-project) (November 2026): React and Vue templates.
- State of JS 2025, [Front-end frameworks](https://2025.stateofjs.com/en-US/libraries/front-end-frameworks/).
