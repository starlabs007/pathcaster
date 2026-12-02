# §7 Features: household, accounts, timelines and scenarios (F-H, F-T)

> Part of the [PathCaster PRD](../README.md). Scales and entry rules: [07_features/README.md](README.md). Household and branch rules in full: [§6](../05_journeys_household.md#6-household-accounts-and-the-timeline-tree).

## Summary

| ID | Feature | Tier | R | I | C | Required by | Advice |
|---|---|---|---|---|---|---|---|
| F-H1 | Household of 1 or 2 adults. Each adult has a birth date, work-exit date and planning horizon | Launch | 1.0 | 3 | 80% | Synthesis §5.1 #1, D3 | No |
| F-H2 | Quick-start baseline: about 12 fields; a missing field shows "not entered" | Launch | 1.0 | 1 | 80% | Approval 1 | No |
| F-H3 | Shared facts profile: a fact edit updates all timelines, with a notice | Launch | 1.0 | 1 | 80% | Approval 2b | No |
| F-H4 | Account model: cash, taxable (aggregate basis), Traditional, SEP, SIMPLE and Roth IRA, 401(k)/403(b) and governmental 457(b), each pre-tax and designated Roth, HSA. One owner for each account; only cash and taxable can be joint | Launch | 1.0 | 3 | 80% | Synthesis §5.1 #4, D6 | No |
| F-H5 | Dependents, used only for tax-family size and household income | Launch | 0.25 | 2 | 80% | A9 | No |
| F-H6 | Account linking: aggregation, holdings, credentials | Out | 0.75 | 0.5 | 50% | n/a | No |
| F-H7 | Child and multi-generation planning (education costs, dependent benefits) | Out | 0.25 | 0.5 | 50% | n/a | No |
| F-T1 | Primary timeline in calendar-year steps | Launch | 1.0 | 3 | 80% | Vision §1.1, D4 | No |
| F-T2 | Fork a timeline at a selected year | Launch | 0.75 | 3 | 80% | Vision §1.1, D4 | No |
| F-T3 | Recursive forks (fork a fork) | Launch | 0.5 | 1 | 80% | Vision §1.1 (P0) | No |
| F-T4 | Tree view of all timelines, with navigation | Launch | 0.75 | 1 | 80% | Vision §1.1 (P0) | No |
| F-T5 | Compare 2 or more timelines: divergence year, changed inputs, yearly and whole-horizon deltas | Launch | 0.75 | 3 | 80% | D4, D2 (B), Approval 5a | No |
| F-T6 | Local overrides, marked on screen. An edit before the fork year moves the divergence year back | Launch | 0.75 | 1 | 80% | D4, Approval 2d | No |
| F-T7 | "Parent changed" badge, change list and manual refresh. On a conflict, the user picks the value | Launch | 0.5 | 1 | 80% | Approval 2a | No |
| F-T8 | Archive with undo. The user archives or re-parents the children. The primary timeline cannot be deleted | Launch | 0.5 | 0.5 | 80% | Approval 2c | No |
| F-T9 | Each scenario action has a name, a source and an undo. Undo recalculates the branch and its children | Launch | 0.75 | 1 | 80% | D4, D15, synthesis §5.1 #8 | No |
| F-T10 | Automatic rebase: parent edits flow into children without a manual refresh | Later | 0.5 | 0.5 | 50% | n/a | No |

## Launch features

<a id="f-h1"></a>
### F-H1 Household of 1 or 2 adults

**Basis:** all users. Journeys A–C cannot run without ages and dates.
**Links:** D3, D5; synthesis §4 ("Work exit" seam); [§6.1](../05_journeys_household.md#61-household); matrix [household](../08_support_matrix.md#household-and-accounts); cases HY1–HY7 (household H1).

**Requirements**
- F-H1.1 A household has 1 adult or 2 adults.
- F-H1.2 Each adult has their own birth date, work-exit date (and phased-work dates, F-I2), benefit start, coverage, account ownership and planning horizon (D3).
- F-H1.3 Dates that change eligibility, premiums or benefits are stored as month and day, not only as a year (D5).
- F-H1.4 There is no single household "retirement age" field. Each date belongs to one adult.
- F-H1.5 Filing status at launch (O-1, option A, approved December 1, 2026): single for 1 adult; married filing jointly for 2 adults who are married to each other. The user confirms that the 2 adults are married. The app does not assume a joint return from the number of adults.
- F-H1.6 These cases show an unsupported-case warning (F-P6) and get no joint-return result: 2 adults who are not married to each other (each partner files their own return), head of household (F-X14, Later), married filing separately (F-X15, Out) and qualifying surviving spouse (with survivor scenarios, F-L2, Out under D13).
- F-H1.7 The user selects the filing status. The app does not say which status a user qualifies for (D7, D15).

**Acceptance criteria**
- F-H1.AC1 For 2 adults with different birth and exit dates, each year shows each adult's own age and work status. Case HY1 (staggered retirement) gives its expected result.
- F-H1.AC2 For 1 adult, case HY7 gives its expected result.
- F-H1.AC3 A household of 2 adults that the user marks as not married gets the unsupported-case warning on every year, and no joint-return tax result.

<a id="f-h2"></a>
### F-H2 Quick-start baseline

**Basis:** gives the first result fast (pillar 3). Walkthrough finding 8: products ask for 3 to 250+ inputs. The Impact scale measures the answer, not drop-off.
**Links:** Approval 1 ([§5](../05_journeys_household.md#5-user-journeys)); F-P5; item 8b (F-W4).

**Requirements**
- F-H2.1 The first projection needs only these inputs (about 12): household (1 or 2 adults); birth dates; work-exit years; wages; essential and desired spending; balances in 4 groups (cash, taxable, tax-deferred, Roth) for each owner; Social Security estimate at one claim age; coverage before 65; return and inflation assumptions.
- F-H2.2 A field the user has not filled shows "not entered". The engine does not put in a hidden default.
- F-H2.3 The return assumption starts blank; inflation starts with the pre-filled official value (item 8b, F-W4).
- F-H2.4 The user can add detail later (account types, basis, plan types, pension terms) without starting again.
- F-H2.5 A balance group with no account type uses the strictest launch rule, so tax and additional tax can be too high but not too low (O-4, option A, approved December 1, 2026). One exception: from 59½ the Roth group assumes the 5-year period is met, so tax can be too low if the first Roth contribution was less than 5 years earlier ([IRS Pub 590-B](https://www.irs.gov/publications/p590b): earnings in a distribution that is not qualified may be taxable). This exception is kept so that the quick start does not tax whole Roth withdrawals; the label shows it (review finding 6, option B, approved December 1, 2026). Each rule is labeled "assumed" on the results that use it, with a prompt to add the detail (F-P5):
  - Cash: a cash account.
  - Taxable: a taxable account with basis 0, so every sale is all gain (F-X2). Label: "basis not entered".
  - Tax-deferred: a Traditional IRA with no IRA basis. The additional tax applies before 59½ (F-S5). The Rule of 55 and the governmental 457(b) exception do not apply. RMDs follow the IRA rules (F-S12). Label: "IRA rules assumed".
  - Roth: a Roth IRA. Before 59½, a withdrawal counts as earnings: taxable, with the additional tax (F-S8). From 59½, withdrawals are qualified. Labels: "Roth basis not entered" and "5-year period assumed met".
- F-H2.6 When the user enters accounts with types for an owner, they replace that owner's group. The user does not enter a balance twice. A label never suggests that the user move money between account types (D15).

**Acceptance criteria**
- F-H2.AC1 A user who fills only the quick-start fields gets a year-by-year projection.
- F-H2.AC2 Each missing quick-start field shows "not entered" next to the results that use it (F-P5).
- F-H2.AC3 A person aged 56 who left work at 55 withdraws $10,000 from the tax-deferred group: the year shows $10,000 taxable, $1,000 additional tax and the label "IRA rules assumed". After the user changes the group to a 401(k) from that employer with the Rule of 55 confirmed (F-S6), the additional tax is $0.

<a id="f-h3"></a>
### F-H3 Shared facts profile

**Basis:** typo fixes and yearly balance updates take one edit. ProjectionLab shares household edits across plans, with a warning (walkthroughs §2).
**Links:** Approval 2b ([§6.3](../05_journeys_household.md#63-facts-and-plan-choices)); D4.

**Requirements**
- F-H3.1 Facts about today live in one household profile that all timelines share. Facts include birth dates, current balances with their valuation date, SSA statement amounts, and account owner and type.
- F-H3.2 A fact edit updates all timelines. A notice lists the timelines that changed. The change is never silent (D4).
- F-H3.3 A timeline can test a different value for a fact only as an explicit local override (F-T6).
- F-H3.4 Plan choices (work-exit year, spending, claim age, conversions, return and inflation) are not facts. They follow the timeline rules (F-T2, F-T7).

**Acceptance criteria**
- F-H3.AC1 A birth-date edit changes every timeline and shows one notice that lists them.
- F-H3.AC2 A timeline with a local override for a fact keeps the override after the fact edit, and the notice names it.

<a id="f-h4"></a>
### F-H4 Account model

**Basis:** tax, early access and RMDs need the account type and the owner.
**Links:** D6; synthesis §5.1 #4; A10–A12; [§6.2](../05_journeys_household.md#62-accounts); matrix [household](../08_support_matrix.md#household-and-accounts); 26 U.S.C. §408(a) (an IRA is "for the exclusive benefit of an individual"), opened November 30, 2026.

**Requirements**
- F-H4.1 Supported account types: cash; taxable brokerage; Traditional IRA; SEP IRA; SIMPLE IRA; Roth IRA; 401(k) / 403(b) pre-tax; 401(k) / 403(b) designated Roth; governmental 457(b) pre-tax; governmental 457(b) designated Roth; HSA.
- F-H4.2 Each account stores owner, ownership type, account type, tax registration, plan type where relevant, balance, valuation date and provenance (D6, F-P4).
- F-H4.3 An account has one owner. Only cash and taxable accounts can be joint. The app does not accept a joint IRA or a joint workplace plan.
- F-H4.4 Taxable accounts store one aggregate cost basis (used by F-X2). No tax lots.
- F-H4.5 Roth accounts store the contribution and conversion basis needed by F-S8. A designated Roth account stores its own first contribution year and contribution basis (F-S8.5).
- F-H4.6 HSA money is kept apart from general portfolio spending (F-M9).
- F-H4.7 Pensions and annuities are income streams (F-I10), not account balances.
- F-H4.8 The app does not infer tax or access rules for an asset type it does not support (D6). Such an asset gets an unsupported warning (F-P6).
- F-H4.9 Each workplace plan stores the job (employer and exit date) that it belongs to, and the user flag "allows in-service withdrawals" (F-W3.5).
- F-H4.10 Each person stores one Traditional IRA basis: the after-tax amount in all of that person's traditional IRAs (a fact, §6.3; from the person's last Form 8606, line 14). It belongs to the person, not to one account, because all of a person's traditional IRAs make one pool (C2-P23, F-X6.2). Blank means no basis, labeled "no IRA basis entered". The engine carries the remaining basis to the next year (review 2 P1-03).
- F-H4.11 SEP and SIMPLE IRAs follow every Traditional IRA rule in the app: withdrawals are taxable (less the basis share), the additional tax before 59½ (F-S5), the basis pool (F-X6.2, F-X6.6), RMDs added together with the owner's other traditional IRAs (F-S12.3), and conversions (F-X6). "Traditional IRA" includes SEP and SIMPLE IRAs for the basis pool ([Form 8606 instructions](https://www.irs.gov/instructions/i8606), category 2 research). Contributions to them are not modeled (F-X16, Later). A SIMPLE IRA withdrawal or transfer before 59½ shows a warning: within 2 years of the first participation in the employer's SIMPLE IRA plan, the additional tax is higher and a transfer to a non-SIMPLE IRA counts as a withdrawal ([IRS, SIMPLE IRA withdrawal and transfer rules](https://www.irs.gov/retirement-plans/simple-ira-withdrawal-and-transfer-rules), opened December 1, 2026). The engine does not calculate that higher tax (review 2 P1-03, option A, approved December 1, 2026).

**Acceptance criteria**
- F-H4.AC1 An attempt to mark a Roth IRA as joint is refused with a short reason.
- F-H4.AC2 Test household H1 (with one Roth IRA for each owner) loads, and cases HY1–HY6 give their expected results.

<a id="f-h5"></a>
### F-H5 Dependents

**Basis:** only some households have dependents. Without this input, the premium tax credit is wrong.
**Links:** D3; A9; F-M3.

**Requirements**
- F-H5.1 The user can enter dependents for tax-family size and household income only.
- F-H5.2 No other calculation uses dependents. The app does not imply child, dependent-benefit or multi-generation planning (D3).

**Acceptance criteria**
- F-H5.AC1 Adding a dependent changes the tax-family size that F-M3 uses, and changes no other result.

<a id="f-t1"></a>
### F-T1 Primary timeline

**Basis:** all users start here. All journeys need it.
**Links:** vision §1.1 (P0); D4; D5.

**Requirements**
- F-T1.1 The quick-start baseline (F-H2) creates the primary timeline.
- F-T1.2 The timeline steps by calendar year, from the current year to the end of the last planning horizon.
- F-T1.3 The primary timeline cannot be archived or deleted (F-T8).

**Acceptance criteria**
- F-T1.AC1 A new household has exactly one primary timeline, with one row for each calendar year of the horizon.

<a id="f-t2"></a>
### F-T2 Fork at a selected year

**Basis:** journey B cannot finish without it. Some users only look at the baseline.
**Links:** vision §1.1; D4; [§6.4](../05_journeys_household.md#64-timeline-tree-and-branch-rules).

**Requirements**
- F-T2.1 The user can fork any timeline at any year of its horizon.
- F-T2.2 A fork records its parent, its fork year and a snapshot of the inherited plan choices and events (D4).
- F-T2.3 A fork shares the parent's history up to the divergence year, and has its own changes after it.
- F-T2.4 A strategy that the user applies can create a fork (F-G2).

**Acceptance criteria**
- F-T2.AC1 A fork with no changes gives the same results as its parent in every year.
- F-T2.AC2 A fork that changes spending from its fork year differs from the parent only from that year.

<a id="f-t3"></a>
### F-T3 Recursive forks

**Basis:** journey B can finish with one level. Deeper trees add understanding.
**Links:** vision §1.1 (P0); D4.

**Requirements**
- F-T3.1 A fork can itself be forked, to any depth the TDD supports.
- F-T3.2 If the TDD sets a depth or count limit, the app tells the user the limit before the user reaches it.

**Acceptance criteria**
- F-T3.AC1 A user can make baseline → fork → fork of the fork, and each one calculates.

<a id="f-t4"></a>
### F-T4 Tree view

**Basis:** the core P0 view. It makes the family of paths clear.
**Links:** vision §1.1; Phase 4 design.

**Requirements**
- F-T4.1 One view shows all active timelines as a tree, with each parent link and fork year.
- F-T4.2 The user can open any timeline from the tree.
- F-T4.3 Archived timelines are hidden from the tree but can be shown and restored (F-T8).

**Acceptance criteria**
- F-T4.AC1 For a tree of 3 levels, the view shows every timeline once, under its parent, with its fork year.

<a id="f-t5"></a>
### F-T5 Compare timelines

**Basis:** journey B is "done" only when the user sees the deltas.
**Links:** D4; D2 (B); Approval 5a, 5b ([§10](../09_calculation_outcomes.md#10-outcome-definitions)); F-E4.

**Requirements**
- F-T5.1 The user can compare 2 or more timelines.
- F-T5.2 The compare view shows the divergence year, the list of changed inputs, the yearly deltas and the whole-horizon deltas.
- F-T5.3 The compare view shows the outcome strip (F-E4) for each timeline, with deltas.
- F-T5.4 Amounts follow the display-dollar rules (F-E6).

**Acceptance criteria**
- F-T5.AC1 Comparing a fork with its parent shows the fork year as the divergence year and lists each changed input.
- F-T5.AC2 Each of the 4 strip measures shows a value for each timeline and the delta.

<a id="f-t6"></a>
### F-T6 Local overrides and the divergence year

**Basis:** shows what a branch changed. Keeps the shared history true.
**Links:** D4; Approval 2d ([§6.4](../05_journeys_household.md#64-timeline-tree-and-branch-rules)).

**Requirements**
- F-T6.1 A local change applies only to its own timeline and is marked on screen.
- F-T6.2 The divergence year of a timeline is the earliest year with a local change.
- F-T6.3 If the user makes a change that takes effect before the fork year, the app allows it, moves the divergence year back to the first year the change affects, and shows a notice: "<timeline> now differs from <parent> from <year>." The timeline keeps its other changes.
- F-T6.4 The children of that timeline are checked by the same rule.

**Acceptance criteria**
- F-T6.AC1 A fork at 2033 with a new retirement date that takes effect in 2030 gets divergence year 2030 and the notice; compare views start at 2030.

<a id="f-t7"></a>
### F-T7 "Parent changed" badge and manual refresh

**Basis:** prevents compares with out-of-date children.
**Links:** D4 (no silent rewrite; snapshot preferred); Approval 2a; Q42.

**Requirements**
- F-T7.1 A parent edit does not change its children. Each child keeps its fork-time snapshot.
- F-T7.2 A child whose parent changed shows a "parent changed" badge with the list of changes.
- F-T7.3 "Refresh from parent" re-applies the child's own changes on top of the parent's current inputs.
- F-T7.4 If the parent and the child changed the same input, the user picks the value. The app does not pick.

**Acceptance criteria**
- F-T7.AC1 After a parent spending edit, the child results do not change, and the child shows the badge.
- F-T7.AC2 After refresh, the child has the parent's new spending and its own other changes.
- F-T7.AC3 A conflict on one input stops the refresh until the user picks a value.

<a id="f-t8"></a>
### F-T8 Archive with undo

**Basis:** cleanup and safety.
**Links:** D4 (actions are reversible); Approval 2c.

**Requirements**
- F-T8.1 "Delete" moves a timeline to an archive. The user can restore it.
- F-T8.2 If the timeline has children, the user picks: archive it with all its children, or archive only it and move its children up to its parent.
- F-T8.3 When children move up, the archived timeline's own changes become part of each child's changes, and each child's divergence year is set again by F-T6.2.
- F-T8.4 The primary timeline cannot be archived.

**Acceptance criteria**
- F-T8.AC1 Archive beta with "move children up": beta-1 and beta-2 now have the baseline as parent, keep beta's changes, and give the same results as before.
- F-T8.AC2 Restore puts beta back with its children as before.

<a id="f-t9"></a>
### F-T9 Named, reversible scenario actions

**Basis:** changes stay visible and reversible.
**Links:** D4; D15; synthesis §5.1 #8.

**Requirements**
- F-T9.1 Each scenario action (a change the user applies, or a strategy applied by F-G2) has a name, a source (user edit or strategy) and an undo.
- F-T9.2 Undo recalculates the branch and all its descendants.
- F-T9.3 An action never changes the primary timeline without the user doing it on that timeline.

**Acceptance criteria**
- F-T9.AC1 Apply a Roth conversion action to a fork, then undo it: the fork and its children give the results they had before.

## Later and Out features

| Feature | At launch in its place | What the user sees | Reconsider when |
|---|---|---|---|
| [F-H6](#summary) Account linking | Manual entry (D6) | No import or link option | D6, D14 privacy gates are met and research shows the need |
| [F-H7](#summary) Child and multi-generation planning | Dependents for tax only (F-H5) | No education costs or child benefits | A later scope decision (D3) |
| [F-T10](#summary) Automatic rebase | Manual refresh (F-T7) | Badge and refresh button | Usability research shows that manual refresh is not enough (D4, D17) |

Basis for the Later and Out rows: F-H6: D6, D14; convenience only; Reach is a guess. F-H7: D3. F-T10: D4 defers it until research shows users need it. F-T2 and F-T3 Reach are persona guesses; the D17 usability test can check them.
