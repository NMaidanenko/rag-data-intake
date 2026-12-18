# Evidence and measurement

## Inspect the underlying records

- Presentations — follow slide order, native tables and charts, embedded data, speaker notes and important image-only charts. Check chart labels against cached series. PDFs — extract text and tables and inspect rendered pages where layout or legends matter. Word — examine paragraphs, methodology, tables and embedded screenshots.
- Workbooks — inspect sheet names, headers, formulas, stored results, structured ranges, raw rows and pivots. Record stale caches, errors and unavailable external dependencies. Do not run source macros or refresh external links. CSV and text — check units, row grain, companion definitions and exceptions.
- Validate fiscal windows using content, including raw dates, period labels and recap overlap. A quarterly workbook labeled P3 might contain Q3. Separate publication dates from revision metadata and reporting windows. Do not assume a client uses calendar quarters.

## Classify individual findings

Use a stable client prefix and immutable evidence number, for example [AC-E001 | reported | SRC-001, Results B4:F9]. Each primary master citation uses one source and locator. Put additional supporting references alongside. Preserve IDs in guides. Every significant fact, number and recommendation needs support. Include period, geography, population, channel, metric, unit, limitations and denominator where relevant.

| Type | Meaning |
|---|---|
| planned | Proposal, forecast target, proposed budget or test. Label analyst suggestions separately and cite their basis. |
| executed | Verified activation or delivery. Keep booking and delivered spend distinct. |
| reported | Descriptive results, actual costs, attributed metrics and preliminary comparisons. |
| modeled | Statistical estimates or calculated forecasts. Retain methodology, assumptions, scope and uncertainty. |
| experimentally_measured | Outcome from a documented experiment. Preserve assignment method, control, group sizes, survey wording, dates, lift units and uncertainty where available. |

An RFP establishes a proposal. Reported ROAS does not establish incrementality. A matched observational comparison is different from random assignment. Brand awareness and stated intent do not measure sales. Distinguish performance estimates from guarantees. Avoid using historical model averages as marginal return curves. Each planning suggestion should state the decision it informs, supporting source, limitation, alternative and how to measure success.

## Structured data when useful

For recurring numeric questions, retain reliable existing rollups. Where useful and within scope, generate compact UTF-8 CSVs for investment, performance, market tiers or specialist channels. Prefer explicit period start/end, reporting grain, market, channel, tactic, objective, cost basis, currency, unit, numerator, denominator, evidence type, source ID and locator. Include only supported columns. Supply a companion definition file covering calculations, totals versus components, attribution lag, exclusions, missing values and quality flags. Repeat critical caveats in the relevant guide. Do not place raw workbook dumps in the index.

## Three validation passes

1. **Integrity** — reconcile source count and SHA-256, locators, units, coverage, formulas, totals and revisions against originals. Key duplicates by period, metric, cohort, geography, tactic, basis and value. Keep changed versions visible and explain which applies. Do not add nested reports, net and client cost, planned and actual, or repeated total rows. Never sum overlapping reach. Recompute ratios from compatible totals, e.g. CPM = 1,000 × spend / impressions. Blanks stay unknown. Quantify unreconciled differences.
2. **Marketing** — check decisions against client objectives, constraints, eligibility, creative, seasonality and evidence strength. Separate observed business results from attributed, modeled and experimental results. Maintain the distinction between proposed and executed work. Flag unknown confidence, incomplete reporting, mix shifts and small samples.
3. **Retrieval** — test the seven guides without relying on the master. Split by heading and paragraph or table row, carrying header context. Run local keyword retrieval on the eight questions below. Inspect the top results for the correct period, evidence IDs, caveats and answerability. Record the query, section, supporting IDs, rank or miss, short answer and remaining gap. Where permitted, verify finer details against originals. Revise weak chunks and repeat. Label local testing accurately. Do not claim live search behavior from a local simulation.

- What are the client's documented marketing priorities?
- What was the historical channel strategy?
- What evidence supports a specific channel recommendation?
- What are the latest business and media results?
- Which lift findings come from documented experiments?
- What is the opportunity for a priority audience, market or channel?
- Which vendor proposals lack execution evidence?
- What constraints and uncertainties matter for the next plan?

Tailor terms to the client. Use unavailable when evidence is absent. Report the pass outcomes, unresolved issues, counting method, changed paths and retrieval tests in validation_report.md.
