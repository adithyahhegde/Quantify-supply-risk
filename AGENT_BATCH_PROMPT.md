# Agent Work Order — Complete the Supply Chain Risk Research in Coherent Batches

You are the research and coding agent for this MBA Supply Chain Analytics project. Start execution immediately. Do not stop after writing a plan, and do not ask for approval after every file. Inspect the repository, acquire the data, analyse it, run the simulation, review the literature and draft the paper.

## Student and quality target

- Audience: MBA student specialising in analytics and operations.
- Technical level: moderate. The student must be able to explain every method, metric, graph and assumption in a viva.
- Academic standard: evidence-based and specific, not generic, but not a computer-science or advanced stochastic-optimisation paper.
- The prior Capacity Planning paper in ChatGPT Library is a formatting/quality benchmark only. Do not reuse its subject, dataset, methods, argument, findings or wording.

## Batch execution rule — mandatory

Work in coherent, complete batches rather than incremental micro-edits:
- Inspect the whole repository and dataset once at the beginning of each batch.
- Group all related code, documentation, outputs, tables and figures into one integrated change set.
- Finish the whole batch, run tests, validate the outputs and reconcile every reported number before committing.
- Make one consolidated commit per completed batch, not one commit per file.
- Do not repeatedly rewrite the same paragraph or create a sequence of small commits.
- Keep reports/agent_batch_log.md current with batch scope, files changed, validation, findings and blockers.
- Preserve existing user work. Never reset, force-push or overwrite unknown files.
- Do not wait for user approval between files or independent tasks.
- If a blocker affects one task, complete all independent work in the batch and document the exact blocker.

## Approved working title and question

Quantifying Replenishment Disruption Risk for Industrial Spare Parts: An Empirical Monte Carlo Study Using B2B Procurement Transactions

Research question: How does historical purchase-event demand at customer–item level, combined with uncertain replenishment delays, affect the probability of uncovered demand events for industrial spare parts?

The scope is demand-event exposure to replenishment delays. Do not claim to measure actual supplier failure, physical inventory stockouts or unit shortages.

## Primary dataset

B2B-Parts-Rec
- Dataset creators: Francesca Stefano, Francesco Zanichelli and Dietmar Jannach (2026).
- Zenodo DOI: 10.5281/zenodo.19492687
- Record: https://zenodo.org/records/19492687
- Source code/data repository: https://github.com/Infraste03/B2B-Parts-Rec
- Six semicolon-separated yearly CSVs are in 00-DATA/1_anonymous_dataset/ in that repository.
- The Zenodo record reports 24,532 orders, 285,941 order lines, 238 industrial client companies and six years of transactions in food/beverage manufacturing supply chains.
- It is described as anonymised real-world industrial procurement data covering spare parts, machinery components and catalog supplies.
- The source repo uses Git LFS. Install Git LFS before cloning.

Data fields documented by the source:
ORDER_ID, CUSTOMER_ID, REQUEST_DATE, ITEM_ID, PROJECT_ID, LINE_ID, MACHINE_ID, PRODUCT_MODEL_ID, LOCATION, PRICE_EXACT, plus embedding fields not needed here.

REQUEST_DATE is time-shifted by a fixed offset for anonymisation. Analyse elapsed intervals only; do not claim real calendar dates, named seasonal effects or original calendar trends.

The dataset has no physical purchase quantity, supplier identity, actual supplier lead time, stock-on-hand, reorder point, stockout flag or actual disruption events. The demand measure is therefore purchase-event frequency, not physical units consumed. The simulation measure is uncovered demand-event exposure, not actual stockouts.

The Zenodo record did not clearly surface a separate open-data licence during this review. Check current reuse terms before redistribution. Do not commit or republish raw dataset files. Use aggregated results only and cite the record DOI.

## Core contribution — do not make this generic

Do not merely state that uncertainty creates risk. Combine:
1. Purchase-event frequency at customer–item level.
2. Inter-arrival irregularity for the same customer–item series.
3. Machine and production-line use breadth as an operational-reach proxy.
4. Observed item-price exposure as a value proxy, not a loss estimate.
5. Monte Carlo resampling of observed inter-arrival gaps.
6. A comparison of event-equivalent reserve cover under routine and delayed-replenishment scenarios.

Avoid creating an opaque composite risk score. Present component dimensions and explain why a profile deserves attention. Do not call machine breadth engineering criticality; it is only a use-breadth proxy.

## Data processing and privacy

- Clone the source with Git LFS enabled.
- Use only analytical columns; do not load high-dimensional text embeddings unnecessarily.
- Combine six yearly CSVs only after schema checks.
- Record source filenames, bytes, checksums, row counts and date ranges.
- Inspect duplicate rows, duplicate ORDER_ID/CUSTOMER_ID/ITEM_ID keys, missing IDs/dates/prices and inconsistent fields.
- Define one demand event as one unique customer–item–order occurrence, after checking duplicate keys. Explain choice and exclusions.
- Never publish raw transactions, order-level data or source identifiers. Export aggregate tables only.
- Do not infer physical quantity from a row count.

## Statistical methods — moderate level

- Descriptive profile: unique orders, order lines, customers, items, machine/line breadth, prices and data quality.
- Customer–item demand frequency and rate over observed span.
- Inter-arrival gaps (days between active request dates), median/mean gaps and coefficient of variation.
- Quantile-based frequency/irregularity segmentation, with cut-offs shown in a table.
- Spearman rank correlation for event frequency versus machine/line breadth and price exposure.
- Confidence intervals or bootstrap intervals where they improve interpretation.
- No machine learning, advanced optimisation, copulas, neural networks, Granger causality or complex probability proofs.

## Monte Carlo model

For a selected sample of customer–item series with enough distinct request dates:
1. Resample empirical positive inter-arrival gaps with replacement.
2. Generate purchase events over a replenishment coverage window.
3. Draw whether replenishment is late.
4. If late, extend the window by a scenario-specific number of days.
5. Compare the number of generated demand events with reserve cover of 0, 1, 2 or 3 demand-event equivalents.
6. Report probability of at least one uncovered event, mean and 95th-percentile uncovered events, and price proxy associated with uncovered events.

The APQC benchmark page reports a median 81% of supplier orders received by the original requested date across a stated sample of 2,205 companies:
https://www.apqc.org/resources/benchmarking/open-standards-benchmarking/measures/percentage-supplier-orders-received

The complement, 19%, may be used as a reference not-on-time scenario, not as an estimated supplier failure probability for B2B-Parts-Rec. Use sensitivity scenarios such as 10%, 19% and 30% probability of late replenishment. Additional delay durations (7, 14 and 30 days) and base coverage windows (7, 14 and 30 days) are assumptions. State that clearly.

Do not call the result a stockout probability or physical shortage. Label it probability of uncovered demand events or event-level exposure. Reserves are demand-event equivalents, not physical units.

## Required outputs and visuals

Use a clean, publication-quality visual identity: warm white/light background, charcoal typography, restrained muted green and amber accents, clear chart annotation, source notes and generous whitespace. Avoid dark-blue corporate templates, 3D charts and decorative graphics.

Minimum figures:
1. Dataset and analysis workflow diagram.
2. Distribution of inter-arrival gaps, with median and 90th percentile annotation.
3. Demand frequency versus inter-arrival irregularity risk matrix, with marker size for machine/line breadth.
4. Pareto chart of items by purchase-event frequency and/or price proxy.
5. Monte Carlo distribution of events during replenishment coverage windows.
6. Probability of uncovered demand events by scenario and event-equivalent reserve.
7. Sensitivity heatmap for late-replenishment probability × additional delay or coverage window.
8. Optional convergence plot if simulation runs are large enough to warrant it.

Minimum tables:
1. Dataset profile and data-quality audit.
2. Variable definitions and observed-versus-assumed status.
3. Customer–item demand profile summary.
4. High-exposure item/profile table with support counts.
5. Statistical association results with effect sizes.
6. Simulation scenario assumptions.
7. Simulation outcome summary with mean, median and 5th/95th percentiles.
8. Sensitivity and reserve-coverage comparison.

Every figure/table must answer a question. All manuscript tables and figures must be generated from saved analysis outputs. Include captions, units, data source and explicit assumption labels.

## Literature review

Critically synthesise the following verified sources and expand with peer-reviewed research on intermittent spare-parts demand, inventory buffers and replenishment disruption:
- Tang (2006), Perspectives in supply chain risk management, International Journal of Production Economics. DOI 10.1016/j.ijpe.2005.12.006.
- Tomlin (2006), On the Value of Mitigation and Contingency Strategies for Managing Supply Chain Disruption Risks, Management Science. DOI 10.1287/mnsc.1060.0515.
- Ho, Zheng, Yildiz & Talluri (2015), Supply chain risk management: a literature review, International Journal of Production Research. DOI 10.1080/00207543.2015.1030467.
- Snyder et al. (2016), OR/MS models for supply chain disruptions: a review, IIE Transactions. DOI 10.1080/0740817X.2015.1067735.
- APQC supplier on-time benchmark measure, URL above.
- Stefano, Zanichelli & Jannach (2026), B2B-Parts-Rec [Data set]. DOI 10.5281/zenodo.19492687.

Read the B2B-Parts-Rec documentation and existing analysis pipeline. Do not reproduce its sequential recommender benchmarks, price-elasticity/Granger analyses, mutual-information analysis or generic repeat-purchase analysis. The distinct contribution here is how item-specific demand intervals translate into disruption-window exposure under explicit replenishment assumptions.

For each source, confirm title, authors, year, venue and DOI against the primary source. Build a literature matrix recording question, data, method, finding, limitation and relevance. Do not invent sources or cite secondary GitHub analyses as academic evidence.

## Manuscript and viva requirements

Write a coherent, complete research paper:
- Title page, abstract and keywords.
- Introduction and managerial context.
- Literature review and practical research gap.
- Dataset provenance and audit.
- Methodology, variable definitions and equations in accessible language.
- Results generated exclusively from verified output files.
- Discussion and managerial implications.
- Limitations and conclusion.
- APA 7 reference list.
- Appendices for data dictionary, assumptions, robustness and code.
- A short viva guide explaining each formula, graph, metric and key limitation.

Academic style should be natural, precise and substantive. Avoid inflated novelty claims and generic language. Explain technical terms on first use. The paper must not claim generalisability beyond what this anonymised sample supports.

## Batch plan — execute all independent tasks, commit once per batch

### Batch 1 — Data acquisition and audit
Clone source with Git LFS, confirm terms and schema, calculate checksums, clean duplicates/missing values, build a data dictionary and quality report. Run initial descriptive statistics and first plots. Commit all related files together.

### Batch 2 — Demand-risk profiling
Compute inter-arrival measures, frequency/irregularity segments, machine/line breadth, item-price proxies, correlations and risk profiles. Produce segment tables and risk matrix/Pareto charts. Commit one consolidated batch.

### Batch 3 — Monte Carlo simulation
Implement, test and run empirical gap resampling, base/delayed replenishment scenarios, event-equivalent reserve comparison, sensitivity and convergence checks. Validate with deterministic unit tests and sanity checks. Commit code, assumptions, outputs and charts together.

### Batch 4 — Manuscript and final QA
Write the complete paper using validated tables/figures. Trace every reported number to saved output. Verify citations, APA formatting, visual consistency, limitations and viva explanations. Commit the manuscript and final batch log together.

If data download fails, do not invent analysis. Finish all independent literature and code tasks, document the exact blocker, and state what files must be placed in data/raw/ to continue.
