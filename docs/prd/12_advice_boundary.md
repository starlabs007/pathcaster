# §12 Advice boundary

> Part of the [PathCaster PRD](README.md). This file has the rules that keep the product user-directed and educational (D15), and the list of features with an advice flag. It is product research, not a legal opinion.

Base: D15 (advice and strategy discovery), D19 (when specialist legal review is required), [regulatory considerations](../foundation/research/regulatory_considerations.md), and the [walkthrough advice-territory flags](../foundation/research/competitor_walkthroughs.md#advice-territory-flags-d15). D15 and D19 text is in the [decision log](../foundation/planning/decisions_and_hypotheses.md).

## 12.1 Rules for every feature

1. **The user decides.** The app compares hypothetical outcomes. It never calls a strategy, claim age, account order or amount "best", "optimal" or "recommended", and never says "you should" (D15).
2. **No automatic action.** A strategy is applied only by an explicit user action, as a reversible scenario action or fork, with visible deltas (D15, F-G2, F-T9).
3. **No implied savings.** No promised or guaranteed saving, and no dollar gain shown before the user applies a strategy (D15; Boldin "$2,777,344 more in your estate" flag).
4. **User assumptions.** The user sets return, inflation and fee assumptions for broad asset classes. The app shows published reference values without picking one (item 8b; F-W4, F-W10, F-M13). The standard method is the reference-panel input pattern ([§11.3](11_rule_data.md#pattern-reference-panel-input)).
5. **Prohibited at launch** (D15): selecting securities; personal asset allocation; buy / sell recommendations; managing or holding assets; executing trades; choosing account sources or strategy actions for the user; tax returns or tax / legal opinions; insurance or annuity product recommendations; coverage applications; legal documents; beneficiary or title changes; Medicaid eligibility decisions.
6. **Notices are needed but not enough.** Results and strategy cards carry a notice (F-P7). A label, a disclaimer or a subscription price does not settle the regulatory question (D15, regulatory considerations).
7. **Specialist legal review** (securities / investment, tax, insurance, elder law) is not required to design, build, test internally, or run a limited non-public beta with no real household data. It **is** required before public launch, marketing or public claims, monetization, or compensation / referral arrangements (D19). See [§14](14_release_open_items.md#14-release-gates).

## 12.2 Flagged features

These features have **Advice = Yes** in §7. To list them from the files: `grep -rn "^| F-.*| \*\*Yes\*\* |$" docs/prd/07_features/`.

| Feature | Tier | Why it is near the boundary | Control |
|---|---|---|---|
| [F-I6](07_features/income_work_timing.md#f-i6) Claim-age comparison | Launch | Users ask "when should I claim"; MaxiFi and Boldin use "best" wording | Only with dated SSA amounts; compare, never rank; banned-word check |
| [F-X6](07_features/tax.md#f-x6) Roth conversion scenario | Launch | A conversion plan for a person is tax-strategy advice (Boldin Advisors flag) | User enters the amount; no "bracket room" suggestion (that is F-G4) |
| [F-S2](07_features/accumulation_access.md#f-s2) Traditional or Roth contribution | Launch | A common "which is better" question | User-made fork; no "best" |
| [F-W3](07_features/withdrawals_risk.md#f-w3) Account order and the 4b note | Launch | A note that other accounts exist, shown when the additional tax applies, is close to choosing the account source for the user (D15) | The note is an F-G1 card with F-G1 controls; the engine never changes the order (F-W3.3, F-W3.4) |
| [F-W4](07_features/withdrawals_risk.md#f-w4) Return, inflation and fee assumptions | Launch | A pre-filled return looks like a forecast by the app (MaxiFi pre-fills) | Return blank; inflation from one labeled official source (item 8b) |
| [F-W10](07_features/withdrawals_risk.md#f-w10) Return reference panel | Launch | Showing values can look like a suggestion | Several sources with dates; nothing pre-selected; no "use this" button |
| [F-M13](07_features/healthcare.md#f-m13) Health-cost growth assumption | Launch | Showing projections can look like a suggestion | Reference-panel input: blank start; several dated sources; nothing pre-selected; no "use this" button |
| [F-G1](07_features/withdrawals_risk.md#f-g1) Strategy surfacing | Launch | Highest risk: the app picks topics from personal facts | D15 card format (why, conditions met / not met / unknown, risks, sources); no amounts; wording reviewed before public launch |
| [F-G2](07_features/withdrawals_risk.md#f-g2) Apply a strategy | Launch | Connects a surfaced strategy to the user's plan | Explicit action only; reversible; deltas shown |
| [F-P7](07_features/rules_transparency.md#f-p7) Notices | Launch | Notices alone do not settle the question | Final wording after D19 review |
| [F-G4](07_features/withdrawals_risk.md#later-and-out-features) Suggested amounts | Later | Close to personal advice ("convert $X") | Only after D19 legal review |
| [F-I12](07_features/income_work_timing.md#later-and-out-features) Annuity quotes and ranking | Out | Product recommendation | Excluded (D15) |
| [F-X13](07_features/tax.md#later-and-out-features) Tax preparation and opinions | Out | Tax advice | Excluded (D7, D15) |
| [F-M10](07_features/healthcare.md#later-and-out-features) Plan selection and enrollment | Out | Insurance recommendation | Excluded (D8, D15) |
| [F-M11](07_features/healthcare.md#later-and-out-features) Medicaid and state eligibility | Out | Eligibility decision | Excluded (D8, D15) |
| [F-W8](07_features/withdrawals_risk.md#later-and-out-features) Account-order optimizer | Out | The app picks account sources | Excluded (D10, D15) |
| [F-W9](07_features/withdrawals_risk.md#later-and-out-features) Allocation and security selection | Out | Investment advice | Excluded (D15) |
| [F-G5](07_features/withdrawals_risk.md#later-and-out-features) "Best strategy" ranking, auto-apply | Out | The app decides for the user | Excluded (D15) |
| [F-L4](07_features/withdrawals_risk.md#later-and-out-features) Estate tax, legal documents, insurance products | Out | Legal and insurance advice | Excluded (D15) |

Totals on December 1, 2026: 19 flagged features (10 Launch, 1 Later, 8 Out).

## 12.3 Banned words check

The TDD must include an automated text check that runs on **every user-facing string**: screens, labels, warnings, notes, strategy cards, education text and exports. It finds "best", "optimal", "recommended", "you should" and guaranteed-saving wording. A match fails the build. A string that must name a banned word (for example, a glossary entry that explains why the app never says "best") is on a reviewed allow list. The final word list and the allow list are set with the D19 review.

## 12.4 How to change this file

Add or remove a row only when a feature's Advice flag changes in §7. The rules in §12.1 change only with a change to D15 or D19.
