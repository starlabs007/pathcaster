# Competitor workflow walkthroughs (D17)

> **Status:** complete, November 29, 2026. Desk review (Part A) of eight products is complete. Hands-on runs (Part B): FIRECalc, FIREcalc (firecalc.ai) and Boldin Basic done; Pralana not run (its trial needs a payment card). This file is the D17 "consistent competitor walkthroughs" work item. It is a dated snapshot of public vendor pages, not a market-validation result. Recheck prices and features before any business-model (D16) or positioning decision.

## 1. Method

**Products.** The seven products in [`competitor_landscape.md`](competitor_landscape.md): Boldin, ProjectionLab, MaxiFi, Pralana, Empower, Fidelity tools and FIRECalc (`firecalc.com`). The owner added an eighth on November 29, 2026: FIREcalc (`firecalc.ai`), a different and newer tool with a similar name.

**Dimensions (from D17).** Onboarding, data burden, scenario handling, transparency, strategy discovery, accessibility and pricing. One extra column helps PathCaster decisions: the advice / upsell model (D15). Implications for PathCaster are in §3 and in each §4 run.

**Evidence levels.** Every cell uses one of these labels:

| Label | Meaning |
|---|---|
| **Doc** | The vendor's own public page says it. The URL is in §6. |
| **Run** | Observed in a hands-on run with made-up data (Part B). |
| **Not found** | The pages read do not say it. This does not mean the product lacks the feature. |

Marketing claims (review counts, awards, user numbers) are not used as evidence.

**Common task script.** Each hands-on run uses one made-up household (H1) and five tasks. H1 is also the seed for calculation reference case 1 (D17 item 2), so walkthrough results and PathCaster results can be compared later. H1 values are test inputs, not parameters or facts.

| H1 input | Value (test data) |
|---|---|
| Adults | Adult A, born 1968 (age 58 in 2026); Adult B, born 1971 (age 55 in 2026); married filing jointly |
| Work exit | A stops work at 62 (2030); B stops work at 60 (2031). Staggered retirement with a pre-Medicare gap |
| Accounts | A: 401(k) $650,000. B: traditional IRA $250,000. A: Roth IRA $40,000. B: Roth IRA $40,000 (corrected November 30, 2026: an IRA has one owner, 26 U.S.C. §408(a); the earlier text said a joint Roth IRA of $80,000). Joint: taxable brokerage $200,000 (cost basis $120,000), cash $40,000 |
| Spending | Essential $60,000 and desired $25,000 per year, in 2026 dollars |
| Social Security | Made-up estimates at full retirement age: A $2,800 per month, B $1,900 per month |
| State | No state income tax, to keep the first comparison federal-only |

| Task | D2 journey | What to record |
|---|---|---|
| T1. Build the baseline | A | Steps and required fields before the first projection; time; can the user start with totals? |
| T2. Compare A's exit at 62 and at 64 | A | How the second case is made; what the compare view shows |
| T3. Fork at 2030 and add $40,000 Roth conversions per year for 2030–2034 | B | Fork or copy? Delta shown? Can the user revert? |
| T4. Inspect years 2030–2036 | C | Year-by-year tax detail; ACA premium / subsidy in gap years; IRMAA lookback; RMD start; adverse sequence view |
| T5. Strategy discovery | B / C | Does the tool surface strategies without a prompt? Does it explain why, the eligibility conditions and the trade-offs? Does it say "best" or "optimal"? |

## 2. Part A: desk review summary

Checked November 29, 2026 from the URLs in §6. All cells are **Doc** unless they say otherwise.

| Product | Onboarding and data burden | Scenario handling | Transparency | Strategy discovery | Accessibility | Pricing (checked 2026-11-29) | Advice / upsell model |
|---|---|---|---|---|---|---|---|
| **Boldin** | 4-step flow ("Get organized", "See where you stand", "Explore", "Stay on track"). Basic: 100+ inputs; PlannerPlus: 250+ inputs. Connected accounts in PlannerPlus only. | "What if" scenarios in a Scenario Manager. The pricing page lists "Run scenarios" for Basic, but in Basic, "Add New Scenario" and "Compare scenarios" need PlannerPlus (**Run**); Basic has one plan with an assumptions drawer. PlannerPlus keeps up to 10 scenarios. | Federal and state tax projections, Monte Carlo, reports and export are PlannerPlus only. The pricing page marks "Adjustable plan assumptions" as PlannerPlus; Basic still has an assumptions drawer with preset rate choices (**Run**). A "Retirement Success Score" (chance of success) is the headline metric. | Explorers for Roth conversion, Social Security, Medicare / IRMAA, tax and withdrawal; "digital coach alerts"; says it shows "opportunities and optimizations". | Statement: Not found on the pages read. | Basic free. PlannerPlus $14/month or $168/year, 14-day trial. Boldin Advisors $3,200 flat fee. | Free planner leads to paid planner, coaching and a fee-only CFP service. The Advisors tier gives "Roth conversion recommendations". Form CRS on the site. |
| **ProjectionLab** | Three start paths: guided walkthrough, example plan, blank plan. Steps: about you, finances, stop-work and plan-until ages. "Round totals are fine." No linked accounts required. | Premium: "What If" from a saved plan; baseline dashed, edits solid; per-year "Show metrics" gives current value, difference and compared value; "Revert", "Keep" or "Save as new plan". Household and net-worth edits are shared across plans, with a warning. | Monte Carlo and historical backtesting are in the free tier. Cash-flow projections and tax estimation are Premium. Year values come from a chart year picker; a table view: Not found. | Premium features for Roth conversions, withdrawal strategies, ACA subsidies, tax optimization and capital-gains harvesting. Unprompted strategy surfacing: Not found. | Statement: Not found. Security page: TLS, AES-256 at rest, export and in-app deletion, "We never sell your data". | Basic $0/year. The page meta text says no signup is needed, but on November 29, 2026 "Try for free" opened a signup page (**Run**). Premium $129/year. Pro (advisors) $549/year. Trial length: Not found. | Self-directed. Pro tier and an advisor directory serve advisors and coaches. |
| **MaxiFi** | Asks the user to gather SSA earnings history (XML), birth dates, salaries, housing, balances and pensions before start. | "Base Plan" plus "what if" alternative profiles and comparison reports. | Federal, state and FICA tax each year; IRMAA; PDF and Excel export. Default assumptions shown and editable (July 2026: nominal return 5.00%, inflation 2.25%). Headline metric is "Lifetime Discretionary Spending", not a success rate. | Optimizers for Social Security ("optimal benefit collection strategy"), Roth conversions ("minimizes your lifetime taxes") and withdrawals. | Aims at WCAG 2.1 AA for website and apps; one known gap (1.2.5); no statement date. | Standard $109/year, Premium $149/year, Premium Plus $359/year (adds a planner session). No free tier or trial found. Promo code to December 3, 2026. | Optimizer outputs are framed as "suggestive and informative educational inputs". Paid planner services (Flight Check, Co-Pilot, Concierge). |
| **Pralana** | Quick Start page for first use (basic facts, up to 10 balances, real returns, work, pension, Social Security, expenses); placeholders suggested for the rest. Demo plan in the trial. No account linking. | Up to 3 scenarios per plan. Plan-wide demographics and balances are shared. "Compare Scenario Inputs" highlights differences; charts compare to another scenario. Manual pages disagree on how much a new scenario copies. | Strongest of the eight: year-by-year income, expense, cash-flow and balance tables; "Metric MRIs" show how each value is calculated; about 19 federal forms and schedules estimated each year; Excel and PDF export. | Roth conversions with user-set limits (tax bracket, IRMAA, ACA poverty-level multiple); Social Security start-age and withdrawal-priority optimization; earliest safe retirement date; 7 variable-spending methods. | Statement: Not found. | Pralana Online $129 first year, then $99/year. Family (5 plans) $199, then $159. Pro (advisors) $399–$599 first year. Free one-time 3-day trial; checkout asks for a payment card (**Run**). | Self-directed; a Pro tier for advisors. No referral funnel found. |
| **Empower** | Signup and "Connect my accounts" are the main entry points. Data entry details: Not found. | "Test-drive" different retirement ages; mechanics: Not found. | Assumptions, Monte Carlo and tax detail: Not found on the planner page. | Withdrawal setup and "how much you'll need"; mechanics: Not found. | Footer link to an accessibility page (not read). | Planner price: Not found on the page. Advisory: Personal Strategy above $250,000 invested; fees based on assets managed. | Advisor funnel. Discloses a paid lead arrangement (up to $250 per lead) as "a material conflict of interest". |
| **Fidelity tools** | Many separate calculators; most open without login; "Explore strategies" and net-worth tools need login. Some tools run on third-party domains. | Per-tool; not one shared household model. Details: Not found (the Retirement Income Calculator page is a script shell with no readable text). | Projections "hypothetical in nature"; methods: Not found on the pages read. | Tools for Roth conversion, RMD, tax by withdrawal strategy, pre-Medicare health insurance and Social Security. Planning center offers "suggestions where your next dollar might have the most impact". | "Substantial conformance" to WCAG (no version) for web and mobile; text-size controls; phone, email and relay contacts. | No fee to generate a plan. | Provider ecosystem: tools link to advisors, accounts and products. |
| **FIRECalc (firecalc.com)** | Three required inputs (spending, portfolio, years); optional tabs for Social Security, pensions, savings years, spending models and portfolio. No login; data not stored. | "Investigate" tab: change allocation, fees or retirement year; solve for spending or portfolio at a target success rate. | Every historical start year from 1871 is a cycle; success rate is cycles survived. Data dates and rebalancing are stated. Taxes not modeled. | None beyond education (4% rule, Trinity study). | Statement: Not found. | Free; optional supporter tier. | Ads and an affiliate book link; no advisor funnel. |
| **FIREcalc (firecalc.ai)** | Two tools: a savings planner and a retirement stress test. Retirement test: 4 main fields (retirement age, length, portfolio, after-tax spending) plus optional Social Security, pension and tax panels. Presets ("Classic 4% check", "Historical villains"). No account; runs in the browser. | "Pin to compare" keeps a result; a compare table lists each pinned scenario. "What moves the odds" reruns the same paths at other spending or stock mixes. Share link holds inputs and the random seed. | Data 1975–2024 (Damodaran); the page states what is excluded (1966, 1973–74) and that it is "not a full-history Trinity or Bengen study". Flat or 2025-bracket tax mode. Does not model early-withdrawal penalties, RMDs, NIIT, IRMAA or ACA premiums. Every path, year by year, in a table. | None; presets and guides only. "A planning sketch, not financial advice". | "Skip to content" link; chart text descriptions and a table. No statement. | Free. | No advisor or affiliate links found; optional email signup (sending "not connected yet"). |

## 3. Part A: findings

1. **Price snapshot changes since November 14, 2026.** Boldin ($168/year) and ProjectionLab ($129/year) are unchanged. MaxiFi now has three tiers ($109, $149, $359); the old document lists one "Unlocked" tier at $149. Pralana now has public prices ($99–$129 for one plan). See §5.
2. **Free entry is common.** Boldin, ProjectionLab, Fidelity, FIRECalc and FIREcalc let a user see a projection without paying; Boldin and ProjectionLab need an account first. Pralana has a $0 trial, but its checkout asks for a payment card (**Run**). MaxiFi is the only paid-only product of the eight.
3. **Scenario fork-and-compare exists, but not as recursive branches, and it is usually paid.** Compare is a paid feature at ProjectionLab and Boldin; firecalc.ai has a free "Pin to compare" table. ProjectionLab is the closest to D2 journey B: a "What If" from a baseline, a per-year delta and revert / keep / save-as-new. Pralana caps a plan at 3 scenarios. No product on the pages read shows a tree of scenarios forked from scenarios. This supports the D2 branch model as a possible difference, but only usability work can show whether users want it (D17).
4. **Transparency splits the market.** Pralana (forms, "Metric MRIs") and MaxiFi (yearly tax detail, stated defaults) show their calculations. Boldin's free tier and Empower show a headline score with few visible assumptions. PathCaster's D11 calculation status and input set fit the transparent group.
5. **Strategy discovery is mostly "optimizer" or "explorer", not "why this may apply".** Products offer named tools that the user must open. MaxiFi and Pralana optimize a goal. No page read shows eligibility conditions as met / unmet / unknown, which is the D15 pattern. The differentiation hypothesis in `competitor_landscape.md` is still open, not confirmed.
6. **Headline metrics differ.** Chance of success (Boldin, FIRECalc, Pralana analyses) and lifetime discretionary spending (MaxiFi) are different measures. D17 asks PathCaster to approve its own coverage, shortfall and depletion definitions; this shows that the choice is a product decision, not a standard.
7. **Accessibility claims are weak or absent.** Only MaxiFi names a WCAG version and level (2.1 AA, as an aim). Fidelity claims "substantial conformance" without a version. The others have no statement on the pages read. A clear accessibility target is a low-cost way for PathCaster to be different; it is a later PRD / design item.
8. **Data burden ranges widely.** FIRECalc needs 3 inputs. Boldin Basic gives a result after 11 chat questions (**Run**). ProjectionLab accepts round totals. MaxiFi asks for SSA earnings records first. Boldin's paid tier lists 250+ inputs. This supports a progressive baseline (start with totals, add detail later) for D2 journey A.

### Advice-territory flags (D15)

These competitor patterns cross or approach the D15 boundary. PathCaster should not copy them without specialist review (D19):

| Pattern | Seen at | Why it is a flag |
|---|---|---|
| "Best" or "optimal" claiming strategy | MaxiFi ("best Social Security filing strategy", "optimal benefit collection strategy") | D15 forbids calling a strategy "best". |
| An optimizer that picks one answer for a goal | MaxiFi, Pralana (start-age and withdrawal-priority optimization) | Close to an app-selected strategy; D10 and D15 keep the choice with the user. |
| A specific conversion plan from a person | Boldin Advisors ("Roth conversion recommendations") | Personalized tax-strategy advice; regulated-advice territory. |
| "Where your next dollar might have the most impact" | Fidelity planning center | Personalized action suggestion tied to the provider's products. |
| A dollar gain from a strategy on default data ("$2,777,344 more in your estate") | Boldin dashboard (**Run**) | Close to an implied-savings claim; D15 forbids implied guaranteed savings. |
| "Best time to claim" wording | Boldin Social Security explorer card (**Run**) | D15 forbids calling a strategy "best". |
| Paid lead or advisor referral | Empower (up to $250 per lead) | Compensation / referral arrangement; D19 requires specialist review first. |

## 4. Part B: hands-on runs

All runs use H1 test data only. No account was made unless this section says so.

### 4.1 FIRECalc (firecalc.com), November 29, 2026

| Task | Result (**Run**) |
|---|---|
| T1 | 9 fields on 3 tabs: spending $85,000, portfolio $1,220,000 (the sum of all H1 balances), end year 2063, two Social Security amounts and start years (A 2035, B 2038, in today's dollars), retirement year 2030, savings 0. No login. About 5 minutes. Result: "119 possible 37 year periods", "0 cycles failed, for a success rate of 100.0%". |
| T2 | Possible only as a full rerun with a new retirement year. There is no side-by-side view. |
| T3 | Not possible. FIRECalc has one portfolio and no account types, so it cannot model Roth conversions. |
| T4 | Not possible. No taxes, healthcare costs, IRMAA or RMDs. Output is a chart of all cycles plus end-balance range; the year-by-year spreadsheet is for 30-year terms only (**Doc**). |
| T5 | None. |

**Read for PathCaster.** A 100% historical success rate here ignores tax, ACA premiums in the 2030–2034 gap years and all account rules. The same household can look much weaker after those costs. This supports D11 (one shared annual layer for tax, healthcare and withdrawals) and the D17 need to define outcomes carefully.

**Usability note.** The submit button posts to a new window. In Claude's built-in browser the new window did not open, and the results page loaded only after the form was posted in the same tab.

### 4.2 FIREcalc (firecalc.ai), November 29, 2026

| Task | Result (**Run**) |
|---|---|
| T1 | Retirement tab: retirement age 62, length 33 years (to A's age 95), portfolio at retirement $1,220,000, after-tax spending $85,000, Social Security on ($2,800 and $1,900 per month at 67, both claimed at 67), defaults otherwise (60% stocks, flat 15% tax, 1,000 shuffled paths). No account. About 3 minutes. Result: "94%" of paths lasted; first-year draw $100,000 (8.2%) after tax; median end balance about $3.04M in today's dollars; earliest depletion at age 76; 6 of 6 named stress periods survived. |
| T2 | "Pin to compare", then retirement age 64 and length 31: 98% (pinned 62 case: 94%). The compare table shows money lasted, median end balance and first-year draw for each scenario. The portfolio does not grow for the extra work years unless the user changes it. |
| T3 | Not possible. A detailed tax mode splits the portfolio into pre-tax, Roth and taxable shares, but there is no conversion input. |
| T4 | Year-by-year table of every path is available. No ACA, IRMAA or RMD modeling (**Doc**). |
| T5 | None. |

**Read for PathCaster.** The household has two adults, but the tool asks for one age. The spouse's claiming age 67 is not tied to the spouse's own birth year, so a 3-year age gap is not modeled. The compare table and the "what moves the odds" view are good, low-cost patterns for D2 journey C. Like FIRECalc, the high success rate leaves out the pre-Medicare gap.

### 4.3 Boldin Basic, November 29, 2026

The owner created the account. Claude entered H1 test data only (test names "Alex" and "Blake").

| Task | Result (**Run**) |
|---|---|
| T1 | A chat-style onboarding ("Boldin AI") with 11 questions: first name, goal (6 choices), planning style ("I love financial planning" to "I'm not much of a planner"), birth month and year, retirement age, "Roughly how much do you have in retirement savings?" (entered $980,000, the H1 tax-advantaged total), sex ("Life expectancy varies"), who else is in the plan, then the spouse's name, birth month and year, retirement age and sex. About 8 minutes. It did not ask for spending, income, Social Security, account types or the taxable account. An upsell dialog for PlannerPlus ($168/year after a 14-day trial) opened before the dashboard. |
| T1 output | With only those inputs, the dashboard showed "RETIREMENT CHANCE OF SUCCESS 99%", "Safe spending target $5,001" per month, average retirement expenses "$2.6k / mo" (a default; H1 spending is about $7.1k per month) and "You're in good shape!". A "PLAN ACCURACY" card next to it said "< 15%" and "Some of your plan inputs are missing or outdated." |
| T2 | "Add New Scenario" and "Compare scenarios" in the Scenario Manager are PlannerPlus features (up to 10 scenarios). Basic has one plan and an "Assumptions" drawer: today's or future dollars, optimistic / average / pessimistic rates, retirement ages as month and year (Jun 2030, Mar 2031), withdrawal strategy (spending needs, max spending, fixed percentage). A change there edits the one plan; there is no saved compare. |
| T3 | Not possible in Basic. The Roth conversion explorer is PlannerPlus. |
| T4 | Not tested. Tax projections and Monte Carlo detail are PlannerPlus (**Doc**). The Basic cash-flow chart lists categories such as IRMAA, RMDs and medical, but this run entered no data for them. |
| T5 | Unprompted: "Coach suggestions" (6), for example "Have you included all your healthcare expenses in your plan?". A dashboard card for the paid Roth conversion explorer said "We calculate that you could have $2,777,344 more in your estate." on the default data. "Social security explorer: When is the best time to claim?". Paid help: a planning coach ($250 per 50 minutes, "not financial advice") and a CFP® advisor ($3,200). |

**Read for PathCaster.**

- **Fast start, weak result.** A headline 99% after 11 questions and default spending can give false comfort. The "plan accuracy" card is a good counterweight, but it is less visible than the score. PathCaster should not show a success figure until essential spending is entered, and should show completeness next to every result (D17 outcome definitions).
- **Context-sensitive onboarding exists.** The planning-style question changes the tone of onboarding. This is the D1 idea of context-sensitive onboarding; it is not new.
- **Month-level dates for retirement** match the D5 choice (annual rows, stored month dates).
- **Advice-territory flag.** A dollar estate gain from a Roth conversion strategy, shown before the user enters tax facts, is close to an implied-savings claim. D15 forbids implied guaranteed savings and "best" language ("When is the best time to claim?").

### 4.4 Pralana

Not run. The 3-day trial checkout asks for a payment card (owner, November 29, 2026). Pralana stays desk-only unless the owner decides otherwise.

## 5. Changes to `competitor_landscape.md` (made with this file)

- MaxiFi price row: replace "Unlocked listed at $149/year" with the three current tiers.
- Pralana row: add public prices and the 3-day trial.
- FIRECalc source: the old snapshot links `firecalc.ai`, but its text describes the long-running FIRECalc at `firecalc.com`. They are different tools (owner confirmed November 29, 2026). Fix the row to `firecalc.com` and add a separate FIREcalc (`firecalc.ai`) row.

## 6. Sources (all opened November 29, 2026)

- Boldin pricing: https://www.boldin.com/retirement/pricing/
- Boldin how it works: https://www.boldin.com/retirement/how-it-works/
- Boldin planner tour (page text only; the video was not watched): https://www.boldin.com/retirement/video-get-started-series-1-a-tour-of-the-boldin-planner/
- ProjectionLab pricing: https://projectionlab.com/pricing
- ProjectionLab getting started (modified November 18, 2026): https://projectionlab.com/help/how-to-get-started
- ProjectionLab compare / What If (modified November 18, 2026): https://projectionlab.com/help/using-what-if
- ProjectionLab security (updated August 12, 2026): https://projectionlab.com/security
- MaxiFi pricing: https://www.maxifi.com/pricing
- MaxiFi getting started (modified January 22, 2026): https://support.maxifi.com/support/solutions/articles/35000151021-getting-started
- MaxiFi inflation and rate of return (modified July 12, 2026): https://support.maxifi.com/support/solutions/articles/35000159069-inflation-and-rate-of-return-data
- MaxiFi FAQ: https://maxifi.com/resources/faq
- MaxiFi accessibility statement: https://www.maxifi.com/accessibility-statement
- Pralana key features: https://pralana.online/static/prc_manual/topic_002_key-features.html
- Pralana getting started (manual dated November 26, 2026): https://pralana.online/static/prc_manual/topic_009_getting-started.html
- Pralana scenarios (manual dated October 2, 2026): https://pralana.online/static/prc_manual/topic_003_scenarios-in-pralana.html
- Pralana purchase page (modified November 26, 2026): https://pralanaretirementcalculator.com/purchase-pralana-online/
- Empower retirement planner: https://www.empower.com/tools/retirement-planner
- Fidelity retirement calculators hub: https://www.fidelity.com/calculators-tools/retirement-calculator
- Fidelity Planning & Guidance Center: https://www.fidelity.com/what-we-offer/planning
- Fidelity accessibility: https://www.fidelity.com/accessibility/overview
- FIRECalc: https://firecalc.com/ and https://www.firecalc.com/intro.php
- FIREcalc: https://firecalc.ai/

**Could not read:** Fidelity Retirement Income Calculator (https://digital.fidelity.com/stgw/digital/planning/retirement/retirement-income-calculator/) is a script shell with no readable text. The Empower and Boldin accessibility pages and the Boldin help center were not opened.
