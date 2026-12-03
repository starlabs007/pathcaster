# Category 1 — Accumulation and savings optimization

> Working-pass research extracted from the November 14, 2026 handoff. Rule values and sources are historical snapshots and must be reverified before product use.

**Status:** Working pass complete.

> **Decision status (November 23, 2026):** This research predates the recorded product decisions. Where they conflict, the decisions in [`decisions_and_hypotheses.md`](../../planning/decisions_and_hypotheses.md) govern. Most relevant here: **D6** (manual entry; account, plan and Roth distinctions) and **D7** (federal-only tax estimates, relevant to Traditional / Roth comparisons). The Priority 1/2/3 lists below are pre-decision working recommendations; the current candidate launch boundary for this category is in [cross-category synthesis §5.2](../../planning/cross_category_synthesis.md#52-candidate-first-release-capability-boundary).

**Objective:** Help users maximize the resources available to fund retirement through effective savings, contribution, and account-selection decisions during their working years.

**Audience fit:**
- **Conventional pre-retirees:** maximize contributions during the final high-earning years, use catch-up provisions, and improve tax efficiency.
- **FIRE planners:** maximize savings rates, use tax-advantaged accounts efficiently, and build enough accessible assets to support an earlier retirement.

## Category boundary — what belongs here and what does not

- **Roth conversions** belong primarily in Category 2 (Tax optimization), not here. Traditional-versus-Roth contribution decisions remain in Category 1 because they concern the initial contribution choice.
- **Tax-loss harvesting and tax-gain harvesting** belong primarily in Category 2.
- **Asset allocation and rebalancing** belong primarily in Category 7, although fee effects may be cross-linked to this category.
- **Rule of 55, 72(t), and Roth conversion ladders** belong primarily in Category 4 (Early retirement and bridge funding), with relevant tax cross-links.
- **ACA coverage and Medicare planning** belong primarily in Category 5; HSA accumulation is listed here because it is an accumulation/account strategy.
- **Taxable brokerage accumulation** belongs here, with a strong Category 4 bridge-funding relationship.
- **Spending reduction** is better treated as a cross-cutting planning lever than as an account-specific accumulation strategy.

## Strategy inventory

Retain the following 12 strategies in the broad catalog. This is catalog coverage, not a commitment to implement full calculations for every strategy in the first release.

| # | Strategy | What it addresses | Primary audience / fit |
|---|---|---|---|
| 1 | Employer match maximization | Capturing the full employer match while accounting for match formulas, eligible compensation, vesting, and true-up provisions | Both; workplace-plan participants |
| 2 | Contribution-rate optimization | Setting and changing the savings rate, including annual increases and changes as income or work status changes | Both; especially useful for FIRE and shorter-runway planners |
| 3 | Traditional vs. Roth workplace contributions | Comparing tax deferral now with potentially tax-free qualified Roth distributions later | Both |
| 4 | Catch-up contributions | Using age-based additional contribution limits, including the higher age-60–63 window (C1-P03) where available | Conventional pre-retirees; also older FIRE planners |
| 5 | IRA contribution optimization | Evaluating deductible Traditional IRA, nondeductible Traditional IRA, direct Roth IRA, and spousal IRA contribution routes | Both; subject to compensation, income, filing-status, and workplace-plan rules |
| 6 | Backdoor Roth IRA | Potential Roth contribution route for people over the direct Roth income limit, with attention to existing pre-tax IRA balances and pro-rata taxation | Higher-income users; advanced |
| 7 | Mega backdoor Roth | Using after-tax contributions to a qualifying employer plan and eligible in-plan Roth conversion or in-service rollover features | Higher earners with suitable plan provisions; advanced |
| 8 | HSA as a long-term savings vehicle | Accumulating and potentially investing HSA funds for qualified future healthcare expenses | Both; requires HSA eligibility |
| 9 | Self-employed retirement plans | Comparing Solo 401(k), SEP IRA, and SIMPLE IRA arrangements and their contribution/administrative characteristics | Self-employed and small-business owners |
| 10 | Defined benefit / cash balance plans | Evaluating potentially substantial tax-advantaged contributions through an actuarially designed plan | High-income self-employed people and business owners; advanced |
| 11 | Taxable brokerage accumulation | Building flexible assets outside retirement accounts, including assets that may help bridge early retirement | Both; especially FIRE planners |
| 12 | Investment and plan fee optimization | Understanding the long-term effect of plan administration fees, advisory fees, and investment expenses | Both |

## Strategy notes and modeling implications

1. **Employer match maximization:** Model the employer's matching formula, compensation definition, contribution timing, vesting, and true-up rules. Show the potential value of capturing the match and the potential cost of leaving match dollars unclaimed. A headline match percentage alone is insufficient to determine the value to a specific user.

2. **Contribution-rate optimization:** Support current savings rate, target savings rate, annual contribution increases, income-linked increases, and contribution changes as retirement approaches or work becomes part-time. A useful output is the effect on projected balances, cash flow, and potential retirement timing.

3. **Traditional vs. Roth workplace contributions:** Compare current-year tax effects with modeled future after-tax outcomes. Inputs may include household income, filing status, current tax situation, state, expected retirement income, account balances, and time horizon. Avoid treating current versus future marginal tax rates as known facts; they are assumptions to expose and test. Cross-link to Category 2 (Tax optimization) and later Roth conversion planning.

4. **Catch-up contributions:** Evaluate age, tax year, plan type, plan participation, and employer-plan provisions. The higher age-60–63 catch-up (C1-P03) is not a universal limit across every plan type. The SECURE 2.0 Roth catch-up requirement for certain higher-wage participants also needs effective-dated logic and careful treatment of the applicable prior-year FICA-wage threshold (C1-P08).

5. **IRA contribution optimization:** Distinguish contribution eligibility from deductibility. Evaluate compensation, filing status, household income, workplace-plan coverage, and the rules for spousal contributions. Direct Roth IRA contribution eligibility and Traditional IRA deductibility are separate determinations.

6. **Backdoor Roth IRA:** Model the nondeductible contribution and conversion path, but explicitly capture existing Traditional, SEP, and SIMPLE IRA balances and after-tax basis. The pro-rata calculation and Form 8606 reporting are central (Category 2 owns the rule: [IRA basis and the pro rata rule](category_02_tax_optimization.md#ira-basis-and-the-pro-rata-rule)); this is not simply a generic “contribute then convert” workflow.

7. **Mega backdoor Roth:** Treat this as plan-feature-dependent. Required plan questions include whether after-tax employee contributions are permitted and whether in-plan Roth conversions or in-service distributions are allowed. Respect annual additions limits and potential taxation of earnings before conversion.

8. **HSA accumulation:** Check HSA-qualified coverage and eligibility by month, coverage tier (C1-P06, C1-P07), employer contributions, age-based catch-up eligibility (C1-P09), and Medicare enrollment. For months beginning after December 31, 2025, a bronze or catastrophic plan available as individual coverage through an Exchange counts as a high-deductible health plan, and a direct primary care service arrangement within the statutory monthly fee limit is not disqualifying other coverage ([26 U.S.C. 223(c)(2)(H) and (c)(1)(E)](https://uscode.house.gov/us/usc/119-121/t26/s223/), added by P.L. 119-21 §§71307–71308; [IRS Notice 2026-5](https://www.irs.gov/pub/irs-drop/n-26-05.pdf)). This matters for early retirees on Marketplace coverage. Cross-link to Category 5 (Healthcare planning), especially for future medical spending and the Medicare transition.

9. **Self-employed plans:** Compare Solo 401(k), SEP IRA, and SIMPLE IRA options, while accounting for business structure, net self-employment earnings/compensation, employees, plan eligibility, contribution calculations, deadlines, and administrative requirements. Contribution calculations should not be reduced to a simplistic percentage of gross business revenue.

10. **Defined benefit / cash balance plans:** Include broad educational coverage and perhaps a preliminary suitability screen. Defer full actuarial calculations and plan-design modeling unless there is a compelling product case and appropriate specialist support.

11. **Taxable brokerage accumulation:** Capture contributions, balances, cost basis, dividends/distributions, gains, and planned withdrawals where supported. This is especially important for FIRE users who need liquidity before some retirement-account access rules apply. Cross-link to Category 4 (Early retirement and bridge funding) and Category 2 (Tax optimization).

12. **Fee optimization:** Let users model expense assumptions and their cumulative effects. Keep this user-controlled and educational; do not turn it into security- or fund-specific buy/sell recommendations. It may also cross-link to Category 7 (Withdrawal and portfolio strategies).

## Trigger and timing classification

Use more than age-only triggers when surfacing strategies. Base trigger types are defined once in the [strategy catalog index](../strategy_catalog_index.md#trigger-types). Each label below shows its base type in brackets. Category 1 uses:

- **Continuous:** [Continuous] can be adjusted or evaluated across many years (e.g., contribution rate, taxable savings, fees).
- **Age-triggered:** [Age] becomes available or changes at a relevant age (e.g., catch-up contributions).
- **Condition-triggered:** [Condition / threshold] depends on income, filing status, account type, health-plan coverage, employer plan provisions, or employment status.
- **Event-triggered:** [Event] becomes relevant after a life or work event (e.g., changing employers, leaving employment, becoming self-employed, or enrolling in a qualifying health plan).

A strategy may have multiple trigger types.

## Proposed first-release prioritization

The discussion produced the following working priorities:

**Priority 1 — core accumulation strategies with meaningful initial calculation/simulation support**
- Employer match maximization.
- Contribution-rate optimization.
- Traditional vs. Roth workplace contributions.
- Catch-up contributions.
- IRA contribution optimization.
- HSA accumulation.
- Taxable brokerage accumulation.

**Priority 2 — advanced or plan-specific strategies; include in the catalog, but allow deeper calculation support to follow**
- Backdoor Roth IRA.
- Mega backdoor Roth.
- Self-employed retirement plans.
- Defined benefit / cash balance plans.

**Priority 3 — accumulation efficiency**
- Investment and plan fee optimization.

These are proposed product priorities for discussion, not finalized engineering estimates or immutable release commitments.

## Parameters (United States)

Values as checked November 14, 2026. They are snapshots: reverify each value against its source before product use. Parameter IDs are permanent; other documents refer to them.

**Change risk:** *Annual* = indexed or reset each year. *Sunset YYYY* = ends by law after that year. *Pending* = legislation or a proposed rule may change it. *Stable* = set by law, not indexed.

| ID | Parameter | Value | Year | Source | Change risk |
|---|---|---|---|---|---|
| C1-P01 | Employee elective deferral limit — 401(k) / 403(b) / governmental 457(b) / TSP | $24,500 (2026); $25,500 (2027) | 2026, 2027 | [IRS Notice 2025-67](https://www.irs.gov/pub/irs-drop/n-25-67.pdf); [IRS Notice 2026-66](https://www.irs.gov/pub/irs-drop/n-26-66.pdf) | Annual |
| C1-P02 | General catch-up limit for most such plans (age 50 or older) | $8,000 (2026); $8,500 (2027) | 2026, 2027 | [IRS Notice 2025-67](https://www.irs.gov/pub/irs-drop/n-25-67.pdf); [IRS Notice 2026-66](https://www.irs.gov/pub/irs-drop/n-26-66.pdf) | Annual |
| C1-P03 | Higher catch-up limit for eligible participants attaining age 60–63 | $11,250 (2026); $11,750 (2027) | 2026, 2027 | [IRS Notice 2025-67](https://www.irs.gov/pub/irs-drop/n-25-67.pdf); [IRS Notice 2026-66](https://www.irs.gov/pub/irs-drop/n-26-66.pdf) | Annual |
| C1-P04 | IRA annual contribution limit | $7,500 (2026); $7,500 (2027) | 2026, 2027 | [IRS Notice 2025-67](https://www.irs.gov/pub/irs-drop/n-25-67.pdf); [IRS Notice 2026-66](https://www.irs.gov/pub/irs-drop/n-26-66.pdf) | Annual |
| C1-P05 | IRA catch-up limit (age 50 or older) | $1,100 (2026); $1,100 (2027) | 2026, 2027 | [IRS Notice 2025-67](https://www.irs.gov/pub/irs-drop/n-25-67.pdf); [IRS Notice 2026-66](https://www.irs.gov/pub/irs-drop/n-26-66.pdf) | Annual |
| C1-P06 | HSA contribution limit — self-only coverage | $4,400 (2026); $4,500 (2027) | 2026, 2027 | [IRS Rev. Proc. 2025-19](https://www.irs.gov/pub/irs-irbs/irb25-21.pdf); [IRS Rev. Proc. 2026-24](https://www.irs.gov/irb/2026-25_irb) | Annual |
| C1-P07 | HSA contribution limit — family coverage | $8,750 (2026); $9,000 (2027) | 2026, 2027 | [IRS Rev. Proc. 2025-19](https://www.irs.gov/pub/irs-irbs/irb25-21.pdf); [IRS Rev. Proc. 2026-24](https://www.irs.gov/irb/2026-25_irb) | Annual |
| C1-P08 | Roth catch-up prior-year FICA-wage threshold | $150,000 for 2026 (based on 2025 wages); $155,000 for 2027 (based on 2026 wages) | 2026, 2027 | [IRS Notice 2025-67](https://www.irs.gov/pub/irs-drop/n-25-67.pdf); [IRS Notice 2026-66](https://www.irs.gov/pub/irs-drop/n-26-66.pdf) | Annual |
| C1-P09 | HSA additional (catch-up) contribution, age 55 or older by the end of the tax year | $1,000 (fixed in law since 2009; not indexed) | 2026 onward | [26 U.S.C. 223(b)(3)](https://uscode.house.gov/us/usc/119-121/t26/s223/) (opened December 2, 2026) | Stable |

### Concept notes for these parameters

- Certain SIMPLE plan limits and catch-up amounts differ from the general 401(k) / 403(b) / governmental 457(b) figures. They are not recorded here.
- The age-60–63 catch-up (C1-P03) depends on plan type and plan provisions; it is not universal.
- This is not a complete limits table. All statutory limits, income thresholds, plan rules and effective dates must be maintained as tax-year-specific source data and reverified before use.

**Sources consulted for these examples and rules:** IRS 2027 retirement-plan announcement (November 12, 2026); IRS Notice 2026-66; IRS Notice 2025-67; IRS Revenue Procedure 2025-19 (2026 HSA limits); IRS Revenue Procedure 2026-24 (2027 HSA limits); IRS Instructions for Form 8606; IRS Publications 590-A and 560.

**Source URLs (checked November 14, 2026):**

- IRS, 401(k) and profit-sharing plan contribution limits: https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-401k-and-profit-sharing-plan-contribution-limits
- IRS, 2026 and 2027 cost-of-living adjustments: https://www.irs.gov/retirement-plans/cola-increases-for-dollar-limitations-on-benefits-and-contributions
- IRS, 2027 401(k) and IRA contribution limit announcement (published November 12, 2026): https://www.irs.gov/newsroom/401k-limit-increases-to-25500-for-2027-ira-limit-remains-7500
- IRS, Notice 2026-66 (2027 retirement-plan and IRA limits; includes age-60–63 catch-up and 2027 Roth catch-up wage-threshold adjustment): https://www.irs.gov/pub/irs-drop/n-26-66.pdf
- IRS, Notice 2025-67 (2026 retirement-plan and IRA limits; includes 2026 age-60–63 catch-up and Roth catch-up wage threshold): https://www.irs.gov/pub/irs-drop/n-25-67.pdf
- IRS, 2026 HSA limits, Revenue Procedure 2025-19: https://www.irs.gov/pub/irs-irbs/irb25-21.pdf
- IRS, 2027 HSA limits, Revenue Procedure 2026-24: https://www.irs.gov/irb/2026-25_irb
- 26 U.S.C. 223 (health savings accounts; catch-up in (b)(3), Medicare rule in (b)(7), bronze / catastrophic plans in (c)(2)(H), direct primary care in (c)(1)(E); text through P.L. 119-21, opened December 2, 2026): https://uscode.house.gov/us/usc/119-121/t26/s223/
- IRS, Notice 2026-5 (HSA provisions of P.L. 119-21: telehealth, bronze and catastrophic plans, direct primary care; opened December 2, 2026): https://www.irs.gov/pub/irs-drop/n-26-05.pdf
- IRS, Instructions for Form 8606 (nondeductible IRA contributions, IRA basis, conversions, and distributions): https://www.irs.gov/instructions/i8606
- IRS, Publication 560 (retirement plans for small business): https://www.irs.gov/publications/p560
- IRS, Publication 590-A, IRA contributions and Roth IRA eligibility: https://www.irs.gov/publications/p590a
- IRS, one-participant / Solo 401(k): https://www.irs.gov/retirement-plans/one-participant-401k-plans

## Category 1 conclusions

- Keep all 12 strategies in the broad catalog.
- Do not equate catalog breadth with first-release calculation depth. The catalog can explain a strategy even when the app initially supports only a basic estimate or an external professional referral.
- Use the Priority 1/2/3 grouping above as the current working implementation sequence.
- Treat strategy entries as structured, versioned records with eligibility conditions, tax-year/effective-date validity, required inputs, potential effects, trade-offs, dependencies, calculation capability, and primary references.
- Use tags and cross-links so users can discover a strategy from multiple objectives or life stages without creating duplicate records.
