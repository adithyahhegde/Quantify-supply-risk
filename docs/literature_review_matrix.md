# Literature review matrix — starting evidence base

This is a source-checked starting point, not a completed systematic review. The agent must expand it, read primary sources and confirm bibliographic metadata before final submission.

| Source | Focus and contribution | Relevance here | Important distinction |
|---|---|---|---|
| Tang (2006), International Journal of Production Economics, 103(2), 451–488. DOI: https://doi.org/10.1016/j.ijpe.2005.12.006 | Reviews quantitative supply-chain risk-management strategies and how firms respond to uncertainty. | Establishes the risk-management framework and mitigation context. | Broad review; does not provide empirical estimates for this industrial procurement sample. |
| Tomlin (2006), Management Science, 52(5), 639–657. DOI: https://doi.org/10.1287/mnsc.1060.0515 | Analyses the value of mitigation and contingency strategies under supply disruption. | Supports comparing the cost/effort of protection with potential exposure. | Formal supplier-disruption model; this project has no supplier IDs or actual interruption observations. |
| Ho, Zheng, Yildiz & Talluri (2015), International Journal of Production Research, 53(16), 5031–5069. DOI: https://doi.org/10.1080/00207543.2015.1030467 | Synthesises supply-chain risk definitions, drivers and mitigation practices. | Provides taxonomy and context for the literature review. | Review covers a broad set of risk types; only demand and replenishment exposure are in scope. |
| Snyder et al. (2016), IIE Transactions, 48(2), 89–109. DOI: https://doi.org/10.1080/0740817X.2015.1067735 | Reviews operations-research models for supply-chain disruptions. | Positions scenario and simulation methods within disruption analysis. | Many reviewed models are more complex than needed; this project intentionally uses transparent resampling. |
| APQC, Percentage of supplier orders received by original request date (on time). https://www.apqc.org/resources/benchmarking/open-standards-benchmarking/measures/percentage-supplier-orders-received | Benchmark page reports a median of 81% across a stated sample of 2,205 companies. | Provides an external reference point for a 19% not-on-time scenario. | Not a dataset-specific calibration and not the probability of complete supplier failure. Use only as a scenario anchor with sensitivity tests. |
| Stefano, Zanichelli & Jannach (2026), B2B-Parts-Rec [Data set]. https://doi.org/10.5281/zenodo.19492687 | Anonymised real-world industrial B2B procurement transaction data. | Provides empirical purchase-event history and item/customer/machine context. | No quantities, suppliers, procurement lead times or stock records; purchase events are not physical unit demand. |

## Emerging research gap and contribution

Supply-chain risk research has established the value of mitigation and contingency planning. However, the data available for this applied MBA project cannot identify supplier-level reliability or actual stockouts. The defensible contribution is narrower and transparent: use industrial spare-parts purchase-event history to classify demand frequency and irregularity, relate those profiles to machine/line use breadth, then quantify conditional demand-event exposure under explicit late-replenishment scenarios.

The paper must not claim a new general theory or causal effect of inventory buffers. It should show why average demand frequency alone can hide irregular timing, and how the risk ranking changes when a replenishment window is extended.

## Mandatory further literature review

Add peer-reviewed research on:
- intermittent and irregular spare-parts demand;
- inventory buffers for slow-moving/critical maintenance parts;
- empirical modelling of replenishment lead-time variability;
- supplier disruption mitigation and contingency stocks;
- simulation/Monte Carlo for inventory risk.

For each additional source, capture question, data, method, findings, limitation and relevance. Verify all DOI links. Do not overreach beyond the dataset's observed variables.
