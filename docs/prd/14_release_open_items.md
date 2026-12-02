# §14–§15 Release gates, Phase 3 handoff, open questions

> Part of the [PathCaster PRD](README.md). This file has the gates that each release step must pass, the handoff to Phase 3 (TAD / TDD), and the open questions and deferred items.

## 14. Release gates

Base: D14, D17, D18, D19. Decision text is in the [decision log](../foundation/planning/decisions_and_hypotheses.md).

| Gate | Must be true before… | Items | Status (December 1, 2026) |
|---|---|---|---|
| G-1 PRD approval | Phase 3 starts | D17 approvals: launch journeys (1), branch semantics (2), support matrix (3), annual orchestration (4), outcome definitions (5); assumptions A1–A12 closed; §7 scored | Approvals 1–5 done November 30, 2026; A1–A12 closed; §7 done December 1, 2026; open items O-1 to O-9 closed December 1, 2026 (§15.1); review findings 1–19 closed December 1, 2026. **Met:** owner approved the PRD December 1, 2026 (PR #28 merged to `dev`) |
| G-2 Rule verification | A rule drives a user-facing result | Each rule rechecked against its primary source (D18: category research must be reverified); reference cases pass; formula and boundary checks (D17) | Reference cases R01–R15 and HY1–HY7 (with variants) exist; product-wide verification open (Q49) |
| G-3 Privacy and security | Any real household data is used, including a beta | NF-4 to NF-11 and F-P8 defined and tested (D14, D19) | Not started (Phase 3) |
| G-4 Usability evaluation | Public launch | D17: usability evaluation of baseline creation and recursive fork / compare tasks; checks F-T2 / F-T3 Reach; accessibility check against NF-15 (WCAG 2.2 AA) | Not started |
| G-5 Specialist legal review | Public launch, marketing or public claims, monetization, compensation / referral arrangements; also before expanding functionality (D17, D19) | Securities / investment, tax, insurance and elder-law review of functionality, wording (F-P7, F-G1), marketing, compensation and referrals | Deferred by D17 / D19; required before public launch |
| G-6 Rule QA policy | Public launch | Source hierarchy, last-verified policy, review process (Q49, [§11.5](11_rule_data.md#115-rule-updates)) | Open |

Deferred and **not** gates now (D17): formal interviews with conventional pre-retirees and FIRE planners (including couples with different ages or work plans, and late-starter / self-employed stress cases).

### Phase 3 handoff

The TAD / TDD must cover these items from the PRD:

1. **Effort and the full RICE rank.** Phase 3 adds Effort to each §7 feature and ranks the features, after the TDD (approval of November 30, 2026, option A). The tier, Reach, Impact and Confidence in §7 are the product inputs.
2. **Calculation trace record (item 9b).** Every calculation step writes a structured trace record: stage, rule or parameter ID, source, labeled inputs, output and loop pass. The engine is deterministic, so a trace can be made on demand by re-running one year; storing traces for all years is not required. This extends D11 ("results retain calculation status and the input set"). Users see it as F-P10.
3. **Solver.** Tolerance, iteration cap, solver choice, rounding and payment ordering for the stage 7 loop (D11), with the non-convergence fixture for F-E2.
4. **Data model.** Schemas for the shared entities (synthesis §3.4) and the data contract (synthesis §3.3), including the fact / plan-choice class of every input (O-5) and the timeline snapshot, override, refresh and archive model (§6.4).
5. **Rule data store.** The fields in [§11.1](11_rule_data.md#111-what-every-rule-value-stores), rule versions, and the method for future-year values (O-8). **Home of the values** (approved December 2, 2026, docs reorganization Decision 6, option B): machine-readable data files in `rules/` at the repository root, one file per category, become the one home for parameter values. The TDD sets the schema. Then one pull request moves the values there; the category files keep the concepts and an ID list without values, and §11, PRD rule 2 and `CLAUDE.md` point to `rules/`. Parameter IDs do not change. Until that pull request, the category `## Parameters (United States)` tables stay the home.
6. **Stress cases.** The exact return and inflation paths of each named stress case, with sources (F-W5.4).
7. **Performance budget** for the what-if loop (NF-14).
8. **Privacy and security design** for gate G-3 (Q50).
9. **Test suite.** Reference cases as automated tests (NF-18); the banned-word check ([§12.3](12_advice_boundary.md#123-banned-words-check)).
10. **Documentation layout.** Proposal: the TDD uses the same 8 areas as [§7](07_features/README.md), one TDD file for each area file, so that a code change for one area touches one PRD file and one TDD file at most.

## 15. Open questions and deferred items

### 15.1 Items found while writing this draft

Each item needs the project owner's choice. The draft uses the proposed handling until then. A closed item shows the approved handling.

| # | Item | Proposed handling in this draft | Where |
|---|---|---|---|
| O-1 | Filing statuses at launch | **Closed December 1, 2026 (option A).** Single, and married filing jointly for a married couple. Unmarried couples, head of household (F-X14, Later), married filing separately (F-X15, Out) and qualifying surviving spouse (F-L2, D13) show an unsupported-case warning | F-H1.5–F-H1.7, F-X14, F-X15 |
| O-2 | Self-employment and consulting income | **Closed December 1, 2026 (option C).** The user enters net earnings; the engine calculates self-employment tax (wage base shared with that adult's wages) and deducts half from AGI. QBI, self-employed health insurance and SEP / solo 401(k) are Later (F-X16) | F-I2.2–F-I2.5, F-X16 |
| O-3 | Taxable part of a pension or annuity | **Closed December 1, 2026 (option B).** The user enters a fixed monthly tax-free amount and the cost not yet recovered; COLA increases are taxable; the tax-free part stops when the cost is recovered; empty means fully taxable, labeled. Calculation of the tax-free part is Later (F-I14) | F-I10.4–F-I10.6, F-I14 |
| O-4 | Quick-start balance groups (cash, taxable, tax-deferred, Roth) before the user gives account types | **Closed December 1, 2026 (option A).** Each group uses the strictest launch rule, labeled "assumed": taxable basis 0; tax-deferred as a Traditional IRA; Roth as a Roth IRA (earnings before 59½; 5-year period assumed met from 59½, the one labeled exception to "never too low", review finding 6) | F-H2.5, F-H2.6, F-P5.3 |
| O-5 | Fact or plan choice, for every input | **Closed December 1, 2026 (option A).** §6.3 has the classification rule (fact = today or the past, confirmed by a document; plan choice = the future; unclear = plan choice) and the hard cases. The TDD data model keeps the full field list | §6.3 |
| O-6 | HSA qualified premiums | **Closed December 1, 2026 (option B).** IRS Pub 969 (2025) premium list read word for word and put in the education text. Two warnings: a qualified draw larger than the year's entered health costs; a draw in a year with Marketplace or Medigap premiums. Not read: the spouse rule when the account holder is 65 or older | F-M9.3, F-M9.5 |
| O-7 | Projection while the return field is blank | **Closed December 1, 2026 (option B).** Cash-flow view for every year (stages 1–5, gap to fund from savings); no withdrawals, balances, RMDs or outcome strip until the user enters a return. The app never uses a return the user did not enter | F-W4.6, F-W4.AC2, F-P5.2 |
| O-8 | Indexed values for years with no published value (brackets, deductions, limits) | **Closed December 1, 2026 (option B).** Each rule value stores its index pattern and rounding. Indexed values grow with the timeline's inflation, labeled "projected"; values that are not indexed stay fixed; end dates in law apply. Own index for each pattern is Later (F-P12) | §11.1, §11.4, F-P12 |
| O-9 | Accessibility target | **Closed December 1, 2026 (option B).** WCAG 2.2 Level AA, checked at gate G-4 | NF-15 |

### 15.2 Open questions from the project list that the PRD does not close

Question text and status are in [open_questions.md](../foundation/planning/open_questions.md). The PRD narrows these; it does not close them:

| Question | What the PRD settles | Still open |
|---|---|---|
| Q1, Q2 (capability matrix) | §8 support matrix | Validation with users (D17) |
| Q5, Q26 (investment assumptions) | User assumptions; inflation pre-fill; return panel (8b) | Versioning of the panel sources |
| Q6 (multi-timeline UX balance) | Features F-T1–F-T9 | Phase 4 design |
| Q11 (benchmark premium data) | User-entered at launch (F-M4) | Data source (F-M5, Later) |
| Q13 (premium fields) | User-entered by coverage period (F-M2) | Exact fields; plan-year maintenance |
| Q18 (household benefit cases) | Spousal benefit user-entered (F-I8) | Spousal calculation (F-I9); divorced, child, family maximum |
| Q29 (spending flexibility) | Essential and desired tiers (F-W1) | Guardrails (F-W7), reserves, buckets |
| Q30 (withdrawal coordination) | Stage map and rule 4b (§9) | Category 4 and 6 detail |
| Q31 (advice boundary) | §12 | Specialist legal review (G-5) |
| Q36–Q40 (risk, legacy) | Out or Later (F-L1–F-L4) | Revisit with D13 |
| Q42 (branch semantics) | Approval 2 (§6.4) | Automatic rebase (F-T10) |
| Q43 (account matrix) | F-H4, §8 | Field definitions (TDD) |
| Q44 (RMD and inherited scope) | Original owner only (F-S12) | Inherited accounts (F-S15) |
| Q45 (date precision) | Month rules (F-I3, F-M6) | Domain validation of the event catalog |
| Q49 (rule QA) | §11 | Source hierarchy, policy, review (G-6) |
| Q50 (privacy) | §13.2, F-P8 | Controls, retention, vendors, threat model (G-3) |
| Q51 (persona validation) | Journeys A–C | Deferred interviews (D17) |

### 15.3 Deferred features

All Later and Out features are in the §7 area files, each with what the user gets at launch, the limit shown, and when to reconsider. To list them:

```sh
grep -rn "^| F-.*| Later |" docs/prd/07_features/
grep -rn "^| F-.*| Out |" docs/prd/07_features/
```
