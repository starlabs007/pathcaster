# Preliminary regulatory product boundary

> **Decision status (November 23, 2026):** This note predates the product decisions. **D15** sets the accepted advice and strategy-discovery boundary (user-directed education and scenario comparison; no security selection, personalized allocation, transactions, tax / legal opinions, insurance recommendations or legal determinations). **D17** defers specialist legal review to a later phase; **D19** resolves the timing: specialist review is not required for building, internal testing or a limited, non-public beta without real customer data, but is required before public launch, marketing or other public claims, monetization, or compensation / referral arrangements. Canonical text is in [`decisions_and_hypotheses.md`](../planning/decisions_and_hypotheses.md). This note is not a legal opinion.

The SEC's investor guidance describes an investment adviser as a person or firm that, for compensation, is in the business of providing advice about securities or issuing analyses about securities as part of a regular business. The SEC also describes robo-advisers as investment advisers using algorithms to provide online advisory services. An adviser with less than $100 million in assets under management generally registers with its state, not the SEC ([15 U.S.C. 80b-3a(a)(2)](https://www.law.cornell.edu/uscode/text/15/80b-3a)); SEC Rule 203A-1 adds a buffer: an adviser with $100 million to less than $110 million may choose SEC registration, and an adviser already registered with the SEC need not withdraw unless it has less than $90 million ([17 CFR 275.203A-1](https://www.law.cornell.edu/cfr/text/17/275.203A-1)(a)(1)). The buffer does not apply to an adviser to a registered investment company or business development company, or to an adviser eligible for a Rule 203A-2 exemption ((a)(2)). Exceptions apply; being outside SEC registration does not necessarily mean being outside financial regulation.

Potentially lower-risk product direction for counsel to evaluate:

- General financial education with reputable source links.
- User-controlled calculators and scenario projections based on clearly disclosed assumptions.
- General explanations of tax and retirement rules.
- Contextual reminders about possible eligibility or planning topics, phrased as issues to investigate rather than personalized instructions.
- No portfolio management, trade execution, custody, or individualized security / fund / ETF buy-sell-hold recommendations.

Higher-risk features to avoid in an initial version until counsel has reviewed the model:

- Recommending specific securities, funds, ETFs, portfolios, or individualized asset allocations.
- Telling a user to buy, sell, or hold a security based on their personal facts.
- Managing or rebalancing an account or directing transactions.
- Monetization arrangements that create product-sales conflicts or compensated referrals without appropriate analysis and disclosures.

Important: a subscription fee, disclaimers, or describing output as "education" does not automatically settle the legal question. Personalization, the nature of the recommendation, compensation, marketing, and actual product behavior matter. State investment-adviser laws and other regimes can also matter. Before product launch, obtain advice from a lawyer experienced in investment-adviser / fintech regulation. This note is not a legal opinion.

## Sources (checked November 14, 2026)

- SEC / Investor.gov, definition and description of investment advisers: https://www.investor.gov/introduction-investing/getting-started/working-investment-professional/investment-advisers
- SEC, Robo-advisers guidance and investor bulletin announcement: https://www.sec.gov/news/press-release/2017-52
- 15 U.S.C. 80b-3a (Investment Advisers Act §203A, state and federal responsibilities; mid-sized advisers in (a)(2); Cornell LII copy, opened December 2, 2026): https://www.law.cornell.edu/uscode/text/15/80b-3a
- 17 CFR 275.203A-1 (SEC Rule 203A-1, $100–110 million registration buffer and $90 million withdrawal threshold in (a)(1), exceptions in (a)(2); Cornell LII copy, opened December 2, 2026): https://www.law.cornell.edu/cfr/text/17/275.203A-1
- SEC, small-business glossary (secondary; registration overview): https://www.sec.gov/resources-small-businesses/glossary
