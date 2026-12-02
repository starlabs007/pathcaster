# §2–§4 Problem, users and goals

> Part of the [PathCaster PRD](README.md). This file has the product promise, the target users, and the goals, non-goals and success measures. It changes rarely.

## 2. Problem and product promise

**Problem.** People who are about 5–10 years from leaving work, and people who plan to retire early (FIRE), must make linked choices: when to stop work, when to claim Social Security, how to pay for health coverage before Medicare, which accounts to draw from, and how taxes change. Each choice changes the others. A 2026 Federal Reserve report found that 73% of adults aged 55–64 had tax-preferred retirement accounts, but only 35% of non-retirees said their retirement savings were on track ([personas file](../foundation/research/personas_and_market_observations.md), source checked November 14, 2026). This shows a planning gap; it does not by itself prove demand for a new app.

**Promise (D1).** Help households understand how other retirement choices change projected cash flows, health coverage, taxes and portfolio outcomes, and explain the assumptions and trade-offs. The app does not claim to predict outcomes and does not decide for the user.

**How PathCaster is different (hypotheses, not validated):**

- A tree of timelines: the user forks a plan at a year, forks the fork, and compares any two. No product in the walkthroughs shows a tree of scenarios forked from scenarios (walkthrough finding 3).
- Transparent results: year detail, "why this number", and a full calculation trace (walkthrough finding 4 puts PathCaster with Pralana and MaxiFi in the transparent group).
- Strategy discovery that says why a strategy may apply, with conditions met / not met / unknown (D15; walkthrough finding 5). Its value as a difference is not validated (decision log, open hypotheses).

**Product pillars** (vision §1): visuals first; approachable but not shallow; a fast what-if loop. The P0 experience is the multi-timeline view (vision §1.1).

## 3. Target users

D1 sets two primary research cohorts with one shared household model. Personas are hypotheses, not validated segments (D18). Formal interviews are deferred (D17).

| Cohort or use case | Role in the PRD | Planning needs most used in scoring |
|---|---|---|
| Conventional pre-retiree, about 5–10 years from work exit (often 50–64) | Primary (D1) | Work-exit timing, Social Security claim, coverage to Medicare, IRMAA, RMDs |
| FIRE / early-retirement planner | Primary (D1) | Long horizon, access before 59½, Marketplace credit, Roth ladder, sequence risk |
| Couple with different ages or work plans | Cross-cutting (D1) | Two sets of dates, staggered exits, one spouse on Medicare |
| Analytical DIY user | Interaction depth (D1) | Year detail, "why this number", calculation trace |
| Late starter; self-employed planner | Secondary test cases (D1) | Catch-up limits; irregular income (partly unsupported, O-2) |

Reach scores in §7 use these cohorts: "share of target households (both D1 cohorts)". Persona detail: [personas file](../foundation/research/personas_and_market_observations.md).

## 4. Goals, non-goals and success measures

### 4.1 Goals

1. Answer the three D2 questions for a household of 1 or 2 adults: "Can I retire, and when?", "What changes if I take a different path?", "Can the plan fund my spending in bad times?" ([§5](05_journeys_household.md#5-user-journeys)).
2. Let the user build, fork and compare a tree of timelines with visible, reversible changes (vision §1.1, D4).
3. Give common-case federal tax, health-cost and income results with dated, sourced rules (D7–D10, F-P1).
4. Explain each result: inputs, rules, sources and the trace (pillar 2).
5. Surface strategies that may apply, with eligibility and timing context, without telling the user what to do (vision §1 goals, D15).

### 4.2 Non-goals for the first release

- No investment, tax, legal or insurance advice; no product recommendations; no trades or custody (D15, [§12](12_advice_boundary.md)).
- No state income-tax calculation (D7).
- No survivor, first-death, longevity or care-cost scenarios (D13).
- No account linking or import (D6).
- No Monte Carlo or single success score (D12).
- No native mobile app (D14).
- No business-model choice; the model is deferred (D16).

### 4.3 Success measures

These measures apply to the internal build and the limited non-public beta. Numeric targets are set with the D17 usability plan, because there is no user data yet.

| Measure | How it is checked | Linked gate |
|---|---|---|
| Calculation accuracy: every reference case (R01–R15 and HY1–HY7, with all their variants such as HY2-S and HY5-b) gives its expected result | Automated regression tests (NF-18) | G-2 |
| Journey completion: test users finish journeys A, B and C to their "done" point | D17 usability evaluation | G-4 |
| Tree understanding: test users can fork a fork and say what changed and from which year | D17 usability evaluation; checks F-T2 / F-T3 Reach | G-4 |
| Time to first result with the quick start | Usability evaluation | G-4 |
| No advice wording: zero matches in the banned-word check | Automated test ([§12.3](12_advice_boundary.md#123-banned-words-check)) | G-5 |
| No silent wrong answer: each unsupported input in the test set shows its warning | Automated test of F-P6 | G-2 |
| Privacy gates pass before real data | G-3 checklist | G-3 |
