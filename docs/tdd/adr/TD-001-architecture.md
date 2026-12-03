# TD-001 Architecture: local-first static web app, with a Tauri 2 desktop route

**Status:** Accepted. Approved by the project owner December 2, 2026 (option A, desktop route Tauri 2).
**Uses:** D6, D14, D16, D19, NF-1, NF-2, NF-3, NF-4 to NF-11, NF-12, NF-13, NF-17, F-P2, F-P8, G-3, Q50.

## Context

- Solo build. The owner prefers no hosting if possible, and there is no business model yet (D16).
- D14 and NF-1 to NF-3: a responsive web app with a desktop planning canvas; phone and tablet show and review.
- NF-12 and NF-13: the what-if loop updates in real time or near real time.
- G-3 (NF-4 to NF-11, F-P8): privacy and security controls must be defined and tested before any real household data is used, including a beta (D14, D19).
- The owner wants a viable route to a desktop app later, decided now.

## Options

| | A. Static web app, data only in the browser | B. Desktop app now (Tauri 2) | C. Server app with accounts |
|---|---|---|---|
| Engine runs | Browser | On the computer | Browser or server |
| Data is stored | Browser storage (IndexedDB), plus a plan file the user saves and opens | Files on disk | Server database |
| Hosting | Static files only, no server code | None | Server, database, backups, sign-in |
| Privacy scope (G-3) | Smallest: financial data does not leave the device | Small | Full: NF-5 to NF-8 on our side |
| Main risks | Safari deletes script-written data after 7 days with no visit; no sync between devices | Changes D14; app signing and updates for each OS; no phone view | Ongoing cost and security work for one person |
| PRD changes | F-P8 "account" wording (issue #53) | D14, NF-1 to NF-3 | None |

## Decision

**Option A.** PathCaster is a static web app. The engine and all user data stay in the browser on the user's device. There is no server code, no user account and no user data on a server at launch.

**Desktop route: Tauri 2.** A later desktop app wraps the same web build in Tauri 2 and stores plan files on disk. It is not a launch commitment (D14).

| Desktop route option | Why not chosen |
|---|---|
| Tauri 2 (chosen) | Small builds; uses the OS webview (WebKit on macOS and Linux, WebView2 on Windows); also builds iOS and Android |
| Electron | Ships its own Chromium, so builds are much larger |
| "Install as app" only (Safari Add to Dock, Chrome install) | Not a real desktop app; data stays in browser storage. Users can still do it as a free interim step |

## Rules that keep the desktop route open

Code reviews check these rules. Cite them as "TD-001 rule n".

1. **The engine is a pure library.** It makes no page (DOM), storage, network or clock calls. The web app runs it in a Web Worker; the desktop app runs the same code the same way. This also supports NF-17 (deterministic).
2. **One storage interface.** All reads and writes of user data go through it. Web: IndexedDB, plus the plan file. Desktop: plan files on disk.
3. **One plan-file format, with a version number.** The same format is the export (F-P8.1), the user's backup, and the desktop app's own file.
4. **No server calls.** Rule data (`rules/`) is bundled into the build. A new rule set ships as a new app version (F-P2).
5. **No Chromium-only API as the only path** (for example, the File System Access API). Browser tests run on Chromium and WebKit; WebKit also covers the Tauri webview on macOS.
6. **The build loads from local files.** No server routing and no absolute URLs to our own host.

## Consequences

- **Later decisions:** backend (decision 6) and sign-in (decision 8) are "none at launch". Storage (decision 7) is browser storage plus the plan file. Hosting (decision 9) is a static file host only. The engine language (decision 2) must run in the browser.
- **Privacy (G-3):** the privacy design maps each of NF-4 to NF-11 to this architecture. Open items for that design: how "encrypted at rest" (F-P8.3, NF-5) is met on the user's device; incident response for a bad build or a compromised dependency (NF-8); a content security policy and no third-party scripts at run time; telemetry (decision 13, NF-9).
- **Data loss risk:** Safari can delete the data of a site with no user interaction in the last 7 days of browser use ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria)). Controls: the app asks for persistent storage (`navigator.storage.persist()`), tells the user to save the plan file, and shows when the plan file was last saved. Clearing browser data also deletes plans.
- **No sync between devices at launch.** The user moves a plan with the plan file.
- **PRD:** F-P8.2 and F-P8.AC1 name an account. Issue #53 proposes the change; it needs the owner's approval (docs/workflow.md).
- **Reversible:** optional sync (option C) can be added later behind the storage interface (rule 2). That needs a new ADR and the full G-3 scope for server data.

## Sources

Checked December 2, 2026.

- MDN, [Storage quotas and eviction criteria](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria): Safari 7-day rule; `persist()` behavior in Safari, Chromium and Firefox.
- WebKit, [Updates to Storage Policy](https://webkit.org/blog/14403/updates-to-storage-policy/) (2023).
- Cloudflare, [Pages Functions pricing](https://developers.cloudflare.com/pages/functions/pricing): requests to static assets are free and unlimited on all plans.
- GitHub, [About GitHub's plans](https://docs.github.com/en/get-started/learning-about-github/githubs-plans): GitHub Pages on a private repository is not on GitHub Free.
- Tauri, [Tauri 2.0 stable release](https://v2.tauri.app/blog/tauri-20/) (October 2, 2024) and [Webview versions](https://v2.tauri.app/reference/webview-versions/).
- Better Stack, [Tauri vs. Electron vs. Deno Desktop vs. Electrobun](https://betterstack.com/community/guides/scaling-nodejs/tauri-vs-electron-vs-deno-vs-electrobun/) (July 2026): macOS test build sizes, Tauri 57 MB and Electron 323 MB.
- Apple, [Use Safari web apps on Mac](https://support.apple.com/en-au/104996): web apps keep website data separate from Safari; macOS Sonoma 14 or later.
