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
4. Descriptive unit-price context: median recorded unit price, used only as a descriptive field because quantities are unavailable; no spend, shortage cost or price-weighted exposure is estimated.
6. Disruption simulation: Monte Carlo resampling of paired observed inter-arrival gaps and arrival-date event counts under clearly labelled late-replenishment assumptions.
7. Protection trade-off: compare 0, 1, 2 and 3 demand-event equivalents of reserve cover to show how much simulated exposure remains uncovered.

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

- `paper/research_paper_draft.md`: consolidated manuscript source, including empirical results, limitations, references and viva preparation.

- AGENT_BATCH_PROMPT.md: batch-based execution specification.
- reports/empirical_results.md: verified data audit, demand profiles, statistical associations and Monte Carlo outputs.
- results/figures/ and results/tables/: reproducible, aggregated analysis outputs.
- reports/agent_batch_log.md: executed batches, validation and completion log.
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

Generated tables and graphs are written under results/. The GitHub Actions workflow downloads and checksum-verifies the six Zenodo CSVs, runs the analysis, and commits aggregated outputs only. See the Actions run linked below for the validated execution.

## Validated analysis

- GitHub Actions run: https://github.com/adithyahhegde/Quantify-supply-risk/actions/runs/50237836176 (completed successfully on 18 December 2026).
- Data audit: 285,941 source rows, 45,245 exact duplicate rows removed, 221,886 consolidated purchase-event keys, 238 customers and 21,143 items; no missing identifiers/request dates were excluded.
- Reference scenario: modelled probability of at least one uncovered purchase event was 14.88% with no event-equivalent reserve and 4.54% with a one-event-equivalent reserve in the balanced 60-series simulation panel.
- These are conditional simulation outputs, not observed stockout probabilities, supplier failure rates, physical inventory service levels or financial losses.

## Manuscript and submission files

The current generated manuscript files are committed on `main`:

- [Editable Word manuscript](paper/final/research_paper.docx)
- [PDF manuscript](paper/final/research_paper.pdf)
- [Markdown source](paper/research_paper_draft.md)

The DOCX/PDF were generated from the committed Markdown source by GitHub Actions run [50630513263](https://github.com/adithyahhegde/Quantify-supply-risk/actions/runs/50630513263). Both the empirical-analysis and render-manuscript jobs passed. Automated QA confirmed six or more embedded figures, a PDF of at least eight pages, and presence of required findings and viva content. This is automated document QA, not a substitute for faculty-specific formatting review or page-by-page human proofreading.

## Research integrity

All empirical results must be generated from the selected source files. Observed transaction facts, statistical estimates, simulation assumptions and conditional simulation results must be labelled separately. No numerical finding may be placed in the manuscript unless it can be traced to a saved table or output file.

The previously supplied Capacity Planning paper was used for formatting conventions only. Its subject, dataset, methods, argument and findings were not reused.
