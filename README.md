# Quantifying Supply Chain Risk Using Simulation

MBA Supply Chain Analytics | Moderate technical level | Decision-oriented empirical research

## Working title

Quantifying Replenishment Disruption Risk for Industrial Spare Parts: An Empirical Monte Carlo Study Using B2B Procurement Transactions

## Research question

How does historical purchase-event demand at customer–item level, combined with uncertain replenishment delays, affect the probability of uncovered demand events for industrial spare parts?

## Dataset selected

B2B-Parts-Rec is an anonymised dataset of real-world industrial B2B procurement transactions collected from an industrial partner. The current Zenodo record describes 24,532 orders, 285,941 order lines and 238 industrial client companies across six years. Its benchmark subset uses 219 customers with at least three interactions (24,512 orders and 285,919 order lines); do not conflate the subset with the full release.

- Zenodo record: https://doi.org/10.5281/zenodo.19492687
- Dataset repository and documentation: https://github.com/Infraste03/B2B-Parts-Rec

## Why this dataset and research angle

M5 is a retail sales dataset and has already been used in a 2025 European Journal of Operational Research study on forecasting and inventory performance. Olist is real e-commerce data, but multiple recent 2026 studies already examine delivery delays, promise windows and service recovery. DataCo has useful shipping fields, but the provenance and realism of its shipping-duration fields are less straightforward to defend.

B2B-Parts-Rec is a better domain fit: real industrial spare-parts procurement across multiple client companies, machine and production-line context, repeat purchase history and item-price information. The paper will not duplicate the source repository's recommender-system benchmarks or its price/repeat-purchase analyses. It will use historical purchase-event intervals to quantify exposure to uncertain replenishment delays.

## What makes the paper useful

The contribution is an interpretable decision analysis combining:
1. Demand frequency: how often a customer requests a particular item.
2. Demand irregularity: how consistently or unpredictably those purchase events occur.
3. Operational reach: how many distinct machines and production lines appear with the item. This is a use-breadth proxy, not proof of engineering criticality.
4. Price exposure: recorded item-price amounts associated with purchase events, used as an exposure proxy rather than a loss estimate.
5. Disruption simulation: Monte Carlo resampling of observed inter-arrival gaps, with clearly labelled late-replenishment probability and delay-duration scenarios.
6. Protection trade-off: compare 0, 1, 2 and 3 demand-event equivalents of reserve cover to show how much simulated exposure remains uncovered.

This is more specific than simply stating that simulation can manage uncertainty. It creates a practical risk map for spare-parts demand patterns and tests how reserve protection performs under different replenishment-delay assumptions.

## Evidence boundaries

The dataset contains transaction/order-line events, dates, item identifiers, customer identifiers, machine/line context, location and item price. The source documentation says request dates have been shifted by a fixed offset for anonymisation.

The dataset does not provide physical order quantities, supplier identifiers, actual procurement lead times, inventory-on-hand, stockout flags or observed supplier failure events. Accordingly:
- Demand is measured as purchase-event frequency, not physical units consumed.
- Simulated reserve cover is measured in demand-event equivalents, not physical stock units.
- Late-replenishment probabilities and delay durations are assumptions, not observed supplier statistics.
- Outputs must be called simulated uncovered demand-event exposure, not actual stockouts or supplier failure rates.
- The time shift means use elapsed intervals, not calendar seasonality or claims about exact calendar-year trends.

## Methods and difficulty level

Descriptive statistics, purchase-event inter-arrival analysis, frequency/irregularity segmentation, Spearman association, transparent Monte Carlo simulation, confidence intervals and sensitivity analysis. No machine learning, complex stochastic optimisation or advanced probability theory.

## Project files

- AGENT_BATCH_PROMPT.md: batch-based instructions for the research/coding agent.
- docs/research_design_and_viva_guide.md: research questions, methods and viva explanations.
- docs/literature_review_matrix.md: literature synthesis starting point and references.
- docs/research_paper_outline.md: final manuscript structure and visual plan.
- data/README.md: dataset provenance, download process and limitations.
- src/run_analysis.py: reproducible analysis and Monte Carlo pipeline.

## Data acquisition

Clone the source repository with Git LFS enabled, as the CSV files are large. See data/README.md. Do not copy the raw dataset into this repository. The Zenodo record lists a Creative Commons Attribution 4.0 International (CC BY 4.0) licence. Cite the dataset creators and DOI. Raw records are kept outside this project repository; publish only aggregated, privacy-safe outputs.

## Run the pipeline

    pip install -r requirements.txt
    python src/run_analysis.py --data-dir path/to/B2B-Parts-Rec/00-DATA/1_anonymous_dataset

Generated tables and graphs are written under results/, which is git-ignored.

## Research integrity

All empirical results must be generated from the selected source files. Observed transaction facts, statistical estimates, simulation assumptions and conditional simulation results must be labelled separately. No numerical finding may be placed in the manuscript unless it can be traced to a saved table or output file.

The user's Capacity Planning paper in ChatGPT Library is a formatting benchmark only. Do not reuse its subject, dataset, methods, argument or findings.
