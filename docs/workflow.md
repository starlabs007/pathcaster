# Feature-change workflow

> How to add, change, delay, promote or remove a feature, and keep research, PRD, TDD, design, code and tests aligned. Approved December 2, 2026 (docs reorganization, Decision 4, option B). The layer rule and the check script are in [Traceability](README.md#traceability).

## When to use this workflow

Use it for a change to **what the app does**: a feature, a requirement, an acceptance criterion, a tier or an advice flag.

Do not use it for:

- **Building a feature as written.** Code and tests cite the feature IDs; no PRD file changes (PRD rule 3).
- **A new value for a parameter** (for example, a new tax year). Use the [rule-update steps](#rule-updates) below. If a new law changes how a rule works, that is also a feature change: use both.
- **A fix that does not change the meaning** (a typo, a broken link, clearer words).

## Change types

| Type | Owner approval | PRD edits | Below the PRD |
|---|---|---|---|
| **Add** | Yes (scope) | Next free number in the area letter; summary row; section if Launch; §8 row; §12.2 row if Advice = Yes | New TDD section (`Implements:`), screen (`Serves:`), tests |
| **Modify** | Yes, if it changes scope or an approved rule | Edit the section. A new requirement or criterion gets a new number; never reuse or renumber one | Update the lines that `trace` lists |
| **Delay** (Launch → Later) | Yes (tier) | Keep the section in place with its IDs; add the tier line ([format](#delayed-feature-format)); add a row to the Later and Out table; §8 level → L; §12.2 tier if flagged | TDD, design: mark the part "deferred" or remove it. Code: remove it or put it behind a flag. F-P6 limit text |
| **Promote** (Later → Launch) | Yes (tier) | Write the section, or remove the tier line from a kept section; remove the Later and Out row; §8 row; §12.2 tier if flagged | Same as Add |
| **Remove** (→ Out) | Yes (scope) | Tier Out and the reason; keep the ID; §8 level → O; §12.2 tier if flagged | CI fails until no TDD, design, code or test file cites the feature |

## Steps

1. **Issue.** Open a [Feature change](../.github/ISSUE_TEMPLATE/feature_change.yml) issue. Give the type, the feature ID (or "new" and the area letter), the reason and the evidence with sources.
2. **Impact.** Run `python3 tools/docs_check.py trace <ID>` and paste the output in the issue. Fill the [layer checklist](#layer-checklist).
3. **Decision.** Write an options table with a recommendation in the issue. The project owner approves in the issue. Nothing is merged before the approval (PRD rule 8).
4. **Pull request.** One PR for the change. Edit from the top layer down. The [PR template](../.github/pull_request_template.md) repeats the checklist. In the feature's **Basis**, write the approval date and the issue number, for example "Tier Later, approved December 5, 2026 (#41)".
5. **Merge.** CI (`docs-check`) must pass. Close the issue. Delivery status ("built", release dates) stays in issues and milestones, not in the docs.

A large batch of changes (for example, a review with many findings) can use one issue with one row for each finding, and one PR. The [PRD approval record](prd/approvals.md) gets a row only for a batch or a release-level approval.

## Layer checklist

Check each layer, top down. Write "n/a" where a layer does not change.

| Layer | Check |
|---|---|
| Research | The parameters exist, with value, year and source (`Cn-Pnn`)? New research needed? Concepts kept apart from parameters? |
| Planning | A new decision (`Dn`) needed? A question (`Qn`) opened or closed? A reference case (`Rnn`, `HYn`) added or changed? |
| PRD | Area file row and section; §8 row; §12.2 row; Later and Out table |
| TDD | Sections that cite the ID; data model; rule store; a new ADR (`TD-nnn`) for a new tech choice; Effort and RICE scored again |
| Design | Screens that cite the ID (`Serves:`); limit and warning text for Later and Out items |
| Code and tests | Tests named with `Rnn` or `F-…ACn`; code removed or behind a flag for a delay or a removal |
| Handoff | `session_handoff.md` changes only if the phase or the next step changes |

## Delayed feature format

A delayed feature keeps its section and anchor, so its requirement and criterion IDs keep one home for a later promote. Add one line under its heading:

```markdown
<a id="f-x3"></a>
### F-X3 Standard deduction, 65+ addition, enhanced senior deduction

**Tier: Later.** Delayed December 5, 2026 (#41). The requirements below are kept for a later promote. They do not apply at launch.
```

Also change the summary row tier to Later, and add a row to the area file's Later and Out table that links to the section. A Later feature that never had a section has only its table row, as before. `docs_check.py check` gives an error for a Later or Out feature with a section but no tier line.

## Rule updates

Approved December 2, 2026 (docs reorganization, Decision 7, option B). A rule update changes **parameter values** (`Cn-Pnn`), not what the app does. It does not use the feature steps above, and it changes no PRD, TDD or design file.

**Where the values live:** now, the `## Parameters (United States)` table of each category file. After the Phase 3 move, the data files in `rules/` ([PRD §14](prd/14_release_open_items.md#phase-3-handoff), item 5). "Parameter home" below means the one that applies.

### Update types

| Type | Trigger | What changes | Owner approval |
|---|---|---|---|
| **Yearly update** | A new tax, benefit or premium year is published | The new year's values for parameters with change risk Annual | Review of the PR |
| **Law change** | A new law or final rule; a sunset date comes near | Values, end dates, change risk. If a rule works in a new way, also open a [feature change](#steps) and link the two | Yes |
| **Source refresh** | A new edition of a reference source (for example a Trustees Report or a return panel source, [PRD §11.3](prd/11_rule_data.md#113-assumption-reference-sources)) | One parameter each | Review of the PR |
| **Correction** | A value or a source is found wrong | One parameter | Review of the PR; say it in the release notes |

### Rule-update steps

1. **Issue.** Open a [Rule update](../.github/ISSUE_TEMPLATE/rule_update.yml) issue for one source group (IRS; SSA; CMS / Medicare; other). From Phase 3, a scheduled job opens the yearly issue and lists every Annual parameter with its source.
2. **Check against the primary source.** For each changed value, record the value, the year it applies to, the source link and its publication date, and the last-verified date (Pacific time). Keep the change risk current (Annual / Sunset YYYY / Pending / Stable).
3. **Pull request.** One PR for each source group, so that a reviewer checks it against one source. Values only.
4. **Checks.** `python3 tools/docs_check.py check` gives 0 errors. The reference cases keep their fixed 2026 values (rule 1A) and must still pass. From Phase 3, CI also checks every record in `rules/`: source and last-verified date are present; warning when a new value is far from the projected value (§11.4), when a sunset is less than 12 months away, when a Pending parameter has not been checked for 6 months, and when an Annual parameter has no next-year value after its expected publication date.
5. **Merge.** The merge makes a new rule-set version (F-P2, [PRD §11.5](prd/11_rule_data.md#115-rule-updates)).

### Publication calendar

Each parameter gets an "expected publication" field. It is filled at the first yearly update from the source's own past publication dates, not from memory. The scheduled job then opens one issue for each publication window.

### Still open (Q49)

The limits are proposals until the project owner sets them before public launch (gate G-6): how old a last-verified date may be; the sunset warning window (proposal: 12 months); the Pending check interval (proposal: 6 months); how far from the projected value a new value may be before a warning.
