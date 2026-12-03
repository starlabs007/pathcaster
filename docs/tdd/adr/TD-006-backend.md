# TD-006 Backend: none at launch

**Status:** Accepted. Approved by the project owner December 3, 2026 (option A).
**Uses:** TD-001, TD-002, D16, F-P2, F-P8, NF-4 to NF-11, G-3.

## Context

- TD-001: a local-first static web app. No server, no accounts. Rule 4: no server calls; rule data is bundled into the build.
- F-P8: the user's data stays on the device; export and backup use the plan file.
- F-P2: a new rule set ships as a new app version.
- D16: no business model yet. One developer; no hosting if possible.
- G-3 (NF-4 to NF-11): each place that holds user data needs privacy and security controls.

## Options

| | A. No backend | B. Serverless functions | C. API server and database | D. Backend service |
|---|---|---|---|---|
| What it is | Static files only | Small functions (for example Cloudflare Workers) that hold no user data | Own API (for example Rust Axum or Python FastAPI) and a database | Hosted sign-in, database and sync (for example Supabase or Firebase) |
| Launch features that need it | None | None | None (it is for accounts, sync or sharing, which are not in the PRD) | Same as C |
| Cost to run | None | Free plan has daily request and CPU limits | Server cost and operations work | Free plans have limits; a free Supabase project pauses after 1 week with no use |
| Privacy (G-3) | No user data leaves the device | No user data, but one more service to secure | User data on a server: NF-4 to NF-11 apply to it | User data with a vendor |
| Fit with TD-001 | Yes | Changes rule 4 | Replaces TD-001 | Replaces TD-001 |

## Decision

**A. No backend at launch.** The app is static files only. It has no API, no server database, no server functions and no backend service.

## Rules

Cite them as "TD-006 rule n".

1. **No backend code in the launch build.** A feature that needs a server needs a new ADR, approved by the project owner, and a check of G-3 for the data it sends.
2. **The app works with no network** after it loads (TD-001 rules 4 and 6).
3. **Rule updates ship as a new app version** (F-P2, TD-001 rule 4). The app never downloads rule data.

## Consequences

- No server cost, no operations work, and no user data off the device. For NF-4 to NF-11, the G-3 design covers only the device and the plan file.
- No sync between devices. The user moves a plan with the plan file (F-P8).
- Error reports and telemetry with no server are decision 13.
- **If a server comes later:** the engine crate is pure (TD-001 rule 1, TD-002), so a native Rust server can use it without changes. The plan file (TD-001 rule 3) is the natural unit for any sync.

## Sources

Checked December 3, 2026.

- Cloudflare, [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/): Free plan limits per day and CPU time per call.
- Supabase, [Pricing](https://supabase.com/pricing): free projects pause after 1 week with no use.
- Firebase, [Pricing](https://firebase.google.com/pricing): no-cost plan includes Firestore and Authentication, with daily limits.
- Versions from crates.io and PyPI: `axum` 0.8.9 (April 14, 2026); `fastapi` 0.165.1 (December 3, 2026).
