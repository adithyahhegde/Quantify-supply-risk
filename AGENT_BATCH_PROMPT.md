# Agent Work Order — Execute the Supply Chain Risk Research in Batches

You are the research and coding agent for this MBA Supply Chain Analytics project. **Start execution immediately. Do not stop after writing a plan. Do not ask the student to approve every step.** Inspect the repository, use reliable sources, acquire the dataset, run the analysis, build the simulation, and draft a polished, evidence-based paper.

## Student and quality target

- Audience: MBA student specialising in analytics and operations.
- Desired technical level: moderate. The student must be able to explain every method and chart in a class presentation or viva.
- Standard: serious academic work, not a generic template or an introductory explanation.
- The prior Capacity Planning paper in ChatGPT Library is a formatting/quality reference only. Do not reuse its topic, data, models, findings, argument or wording.

## Batch execution rule — critical

Work in **coherent batches**, not tiny incremental edits:
- Inspect the whole repository and current dataset once at the start.
- For each batch, prepare all related code, documentation, tables and figures together.
- Run tests and validate all outputs before committing.
- Make one consolidated commit per completed batch, with a meaningful commit message.
- Do not commit one file at a time, do not repeatedly rewrite the same section in micro-edits, and do not wait for user approval between files.
- Keep a concise batch log in reports/agent_batch_log.md stating what changed, what was tested and what remains blocked.
- Preserve user changes. Never reset, force-push or overwrite unknown files.
- If a data access or execution blocker occurs, complete every independent task that can be completed and document the precise blocker.

## Research title and scope

Use this working title unless the literature/data audit gives a compelling, evidenced reason to refine it:

**Quantifying Delivery Disruption Risk and Evaluating Recovery Strategies: An Empirical Monte Carlo Study of E-Commerce Fulfilment**

Research question: How do observed shipping-time overruns vary across fulfilment segments, how much business value is associated with delayed orders, and how do plausible disruption and recovery scenarios change delivery-risk exposure?

Scope is outbound delivery/fulfilment risk. This dataset does not support conclusions about supplier failure or upstream procurement reliability. Never overstate the scope.

## Dataset acquisition and integrity

Primary dataset:
- Constante, Fabian, Fernando Silva and António Pereira (2019), *DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS*, Mendeley Data Version 5.
- DOI: 10.17632/8gx2fvg2k6.5
- Landing page: https://data.mendeley.com/datasets/8gx2fvg2k6/5
- Licence on landing page: CC BY 4.0.
- Main CSV mirror: https://data.mendeley.com/public-files/datasets/8gx2fvg2k6/files/72784be5-36d3-44fe-b75d-0edbf1999f65/file_downloaded
- Data dictionary: https://data.mendeley.com/public-files/datasets/8gx2fvg2k6/files/29dc7b05-dda6-4834-8354-5b5cc44430df/file_downloaded

Download from the canonical landing page or exact public mirror. Record version, bytes, checksum, observed row count and schema. Do not assume mirrors are identical. Do not commit raw data.

The CSV may contain personal details. Load only fields required for the study. Exclude names, email, street, postcode, coordinates, customer identifiers, masked credentials and irrelevant clickstream information from all analytical outputs. Do not publish PII.

## Evidence discipline

Keep four evidence types separate in text, tables and charts:
1. Observed dataset facts.
2. Statistical estimates calculated from those facts.
3. Simulation inputs that are explicit assumptions.
4. Simulation outputs conditional on those assumptions.

Never invent numbers, dataset features, operational costs, source claims, citations or results. Do not call order value associated with late delivery “lost revenue”; label it “order value exposed to delay.” Do not call a simulated delay shock a measured supplier failure.

The source field Late_delivery_risk may be mechanically derived from actual and scheduled delivery days. Recompute delay transparently as actual_days minus scheduled_days; audit the label for agreement, but do not use the label as a predictor or as the core outcome.

## Core analytical contribution

Do not stop at a binary late/not-late bar chart. Add value by combining:
- Frequency: how often an order is late.
- Severity: how many days beyond schedule it is late.
- Concentration: which market–shipping-mode segments contribute the largest delayed-order counts.
- Financial exposure: order value/profit proxy associated with delayed shipments, with explicit caveats.
- Tail risk: 90th/95th percentile delay and Monte Carlo distribution of late-order exposure.
- Decision economics: break-even spend per treated order under a range of assumed late-delivery penalties.

This is the paper's practical contribution. Describe it as an applied decision framework, not as an unprecedented invention.

## Statistical methods — MBA moderate level

1. Descriptive statistics: counts, means, medians, standard deviations, percentiles, missingness and zero/negative checks.
2. Delay overrun = actual shipping days − scheduled shipping days; late if overrun > 0; severity = max(overrun, 0).
3. Aggregate to one row per Order Id for shipment outcomes. Sum order-item quantity and line value. Check that shipment attributes are consistent within order; report and handle conflicting orders transparently.
4. Group comparisons:
   - Chi-square test for late-delivery proportions across shipping modes/markets; report Cramér's V.
   - Kruskal-Wallis test for delay-severity distributions across groups; report an effect-size estimate.
   - Wilson intervals for proportions where appropriate.
5. Interpret effect sizes and operational magnitude; do not rely on p-values alone.

Avoid regression, machine learning, structural equation models, copulas, advanced optimisation or complicated forecasting unless an evidenced need arises and the student can readily explain it.

## Monte Carlo simulation protocol

Use daily-cohort bootstrap sampling:
- Sample historical order dates with replacement for a 30-day simulated horizon.
- Include all valid unique orders from each sampled date, preserving daily order-volume variability and historical shipment mix.
- Use a fixed random seed and common random draws across scenarios when possible.
- Run at least 2,000 replications if feasible and test stability as replication count increases.

Start with clearly labelled illustrative scenarios:
- Historical baseline: no additional shock.
- Moderate transport stress: 10% of orders receive +1 shipping day.
- Severe transport stress: 20% of orders receive +2 shipping days.
- Targeted recovery: severe stress, with 50% of shock-affected orders recovering one day.

These values are assumptions for sensitivity testing, not observed probabilities. Test disruption probability (5%, 10%, 20%, 30%), added delay (1, 2, 3 days) and recovery effectiveness/coverage. Output number and share of late orders, mean and 95th-percentile delay, units and order value exposed to delay, treated/affected order count and break-even recovery spend per treated order under alternative assumed penalties.

Use prediction ranges (e.g. 5th–95th percentile of simulated outcomes) and clearly distinguish them from confidence intervals around estimated means.

## Required graphs and tables

Create figures only where they answer a business or research question. Use a consistent, publication-quality visual system, accessible labels, units, captions and source notes. No decorative charts, unlabeled axes or tiny text.

Minimum figures:
1. Dataset-to-analysis flow diagram.
2. Distribution of delay overrun (including early/on-time/late interpretation).
3. Monthly late-delivery rate and order volume.
4. Late-delivery rate heatmap by market × shipping mode, with support counts.
5. Pareto chart of market–mode segments by delayed order count or value exposure.
6. Monte Carlo distribution of 30-day late-order count under each scenario.
7. Scenario trade-off chart: expected late orders avoided vs intervention coverage / break-even cost.
8. Sensitivity chart for disruption probability and delay severity.

Minimum tables:
1. Dataset profile and data-quality audit.
2. Variable definitions and evidence status.
3. Overall and segment-level delivery performance with denominators and uncertainty intervals.
4. Statistical test results with effect sizes.
5. Monte Carlo scenario assumptions.
6. Simulation result summary with mean, median and 5th/95th percentile.
7. Sensitivity and break-even recovery spend.

All charts and tables in the manuscript must be generated from saved analysis outputs.

## Literature review

Search and critically synthesise peer-reviewed sources, including (verify metadata and DOI):
- Tang (2006), *Perspectives in supply chain risk management*, International Journal of Production Economics, DOI 10.1016/j.ijpe.2005.12.006.
- Tomlin (2006), *On the Value of Mitigation and Contingency Strategies for Managing Supply Chain Disruption Risks*, Management Science, DOI 10.1287/mnsc.1060.0515.
- Ho, Zheng, Yildiz and Talluri (2015), *Supply chain risk management: a literature review*, International Journal of Production Research, DOI 10.1080/00207543.2015.1030467.
- Snyder et al. (2016), *OR/MS models for supply chain disruptions: a review*, IIE Transactions, DOI 10.1080/0740817X.2015.1067735.
- Korder, Maheut and Konle (2024), *Simulation Methods and Digital Strategies for Supply Chains Facing Disruptions: Insights from a Systematic Literature Review*, Sustainability, DOI 10.3390/su16145957.
- DataCo descriptor by Constante, Silva and Pereira (2019), DOI 10.17632/8gx2fvg2k6.5.

Locate additional peer-reviewed work on delivery reliability, order fulfilment, risk quantification and empirical resampling/Monte Carlo. Prioritise primary scholarly sources. Create a literature matrix: research question, data, method, findings, limitation and relevance to this project. Compare research designs; do not simply list abstracts.

## Manuscript and explanation requirements

Deliver a complete, polished academic paper draft with title page, abstract, keywords, introduction and decision context, literature review and defensible practical gap, dataset and data quality, methodology with equations in plain language, results based only on code outputs, discussion and managerial implications, limitations and conclusion, APA 7 references and technical appendix.

Keep prose precise and natural, not generic or inflated. Explain each technical term on first use. Keep mathematics to formulas the student can explain. Include a viva guide with likely questions and concise answers.

## Batch plan and completion criteria

### Batch 1 — Research and data audit
Acquire the dataset; verify provenance/schema; remove PII at ingestion; build data dictionary, quality report, first descriptive tables and initial plots. Commit all Batch 1 artifacts together.

### Batch 2 — Statistical analysis and risk segmentation
Complete order-level analysis, confidence intervals, group tests/effect sizes, delay-severity and exposure concentration. Generate all segment tables and charts. Commit together.

### Batch 3 — Monte Carlo and decision scenarios
Implement, test and run the bootstrap simulation, convergence check, disruption/recovery sensitivity and break-even analysis. Generate results tables/figures. Commit together.

### Batch 4 — Final manuscript and QA
Write the complete paper using validated outputs; check every number against saved tables; verify citations/DOIs; check all figures/tables, academic tone and viva explainability. Commit the manuscript, references, appendices and batch log together.

If the dataset cannot be downloaded in the agent environment, do not invent analysis. Finish all available literature review, scripts, test cases and manuscript sections that do not depend on numerical results, then state exactly what the user must supply to unblock the empirical batches.
