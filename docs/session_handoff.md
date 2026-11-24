# Session handoff

**Project:** PathCaster
**Last updated:** November 23, 2026
**Current phase:** Phase 2 — PRD discovery and product decisions (not yet PRD approval); Phase 1 closed by D18
**Working scope:** United States retirement and tax system

## Current status

- Categories 1–8 have completed working passes. The broad catalog contains 76 strategy entries. Detailed research remains in `docs/research/categories/`.
- `docs/planning/cross_category_synthesis.md` is the cross-category integration reference: category ownership, calculation dependencies, the annual projection flow, data contracts, candidate first-release scope, release sequencing and scope rules. Its November 21 PRD-readiness history is in `docs/archive/prd_readiness_review_2026-11-21.md`. The former priority register is archived at `docs/archive/implementation_priorities.md`. All category priorities remain provisional, not approved release scope or engineering estimates.
- The PRD discovery / decision pass is archived at `docs/archive/prd_discovery_decision_pass.md` (history and rationale only). The project owner dispositioned all of D1–D17 on November 23, 2026: D1–D12 and D14–D16 accepted (D16 as a deferral of the business-model choice), D17 accepted with modifications (formal target-user interviews and specialist legal reviews deferred to a later phase), and D13 (survivor / care scope) deferred to a later release. Two follow-up decisions were added the same day: D18 closes Phase 1, and D19 sets when specialist legal review is required. The canonical decision text is in `docs/planning/decisions_and_hypotheses.md`; do not restate it here.
- `docs/planning/open_questions.md` holds questions 1–52. Many are now fully or partially resolved, or deferred, by D1–D17 and are tagged inline; the disposition table at the end gives current status by question group.
- Domain category research is sufficiently complete for Phase 2 PRD discovery. Persona / market validation and deeper competitor workflow research remain incomplete. D18 closes Phase 1 and carries these items forward: competitor walkthroughs continue under D17, and formal interviews stay deferred.
- The launch journeys are accepted (D2). The candidate first-release capability scope (synthesis §5.2, moved there from the archived PRD pass §5) is still a working baseline, not an approved decision.

## Context to preserve

- The P0 experience is a year-stepped, recursively forkable multi-timeline planning model. Users can apply strategies at a year along a path, fork scenarios, and compare outcomes. Keep the base plan distinct from scenario descendants and make scenario changes reversible.
- The three pillars remain visuals-first, approachable without sacrificing analytical depth, and a fast what-if loop. Proposed category priorities are working recommendations, not approved release scope.
- Category ownership and cross-category handoffs live in `docs/planning/cross_category_synthesis.md` §2 and §4; check them before assigning a calculation to a category. One shared annual projection layer coordinates tax, income-sensitive healthcare effects and gross withdrawals (D11); no category may run its own gross-up loop.
- Annual display does not mean annual-only date precision. Use month/day dates behind the timeline where eligibility, coverage, plan or tax rules require them.
- Medicaid LTSS and estate recovery are state-administered and fact-sensitive. The app must not suggest asset transfers, trust arrangements, or other actions to qualify for public benefits without individualized elder-law advice.
- Beneficiary designations and asset ownership may control transfers independently of a will. Category 8 can provide a user-maintained inventory / review checklist, but must not make or change designations or infer legal outcomes.
- Preserve the distinction between verified facts, product recommendations, open hypotheses, and deferred decisions. Keep dated source URLs in category documents. Tax, benefit, insurance, Medicaid, and state-law assumptions require re-verification before user-facing calculations.

## Recommended files for the next session

Follow the reading order in `docs/README.md` ("Start here"). For the D17 validation work, the most relevant are the decision log, open questions and the cross-category synthesis. Use `docs/archive/` only when source-preservation or historical context is needed.

## Next step

D1–D17 are all dispositioned. Next, carry out the validation and release work accepted in D17: competitor workflow walkthroughs; product / usability evaluation of baseline creation and recursive fork / compare; representative calculation reference cases; formula / boundary validation against dated primary sources and documented fixtures; regression tests; explicit unsupported-case handling; approval of launch journeys, branch semantics and support matrix; approval of annual calculation orchestration and outcome definitions; and privacy / security, export / deletion and retention controls before real household data is used. Formal interviews are deferred (D17). Specialist legal review is not needed for building, internal testing or a limited non-public beta without real customer data, but is required before public launch, marketing / public claims, monetization or compensation / referral arrangements (D19). D15's prohibited-activity boundary remains in force.

Record only explicitly accepted decisions in `docs/planning/decisions_and_hypotheses.md`; keep unresolved scope and evidence questions in `docs/planning/open_questions.md`. Under D17, competitor walkthroughs, representative calculation validation, usability evaluation and privacy / security controls are required, while formal interviews are deferred and specialist legal review follows D19; neither is a PRD-approval gate. Do not begin detailed implementation planning or treat provisional category priorities as committed scope.
