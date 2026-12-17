# Quantifying Supply Chain Risk Using Simulation

**Programme:** MBA — Supply Chain Analytics  
**Level:** Moderate, decision-oriented and viva-friendly  
**Status:** Research design and reproducible analysis scaffold. Empirical findings are pending execution on the source dataset.

## Working title

**Quantifying Delivery Disruption Risk and Evaluating Recovery Strategies: An Empirical Monte Carlo Study of E-Commerce Fulfilment**

## Research question

How do observed shipping-time overruns vary across fulfilment segments, how much business value is associated with delayed orders, and how do plausible disruption and recovery scenarios change delivery-risk exposure?

## What makes the study more than a generic simulation

1. Measure the size of delivery overruns, not only a yes/no late-delivery label.
2. Identify where late shipments are concentrated by market and shipping mode, showing sample sizes and uncertainty.
3. Distinguish late-shipment counts from order value and estimated order-profit proxy associated with delayed orders.
4. Use Monte Carlo resampling of observed daily order cohorts to estimate the distribution of 30-day late-order exposure.
5. Stress-test added transport delays and quantify the potential value of a targeted recovery intervention.
6. Calculate a break-even recovery spend under explicitly stated late-delivery penalty assumptions.

The practical output is a decision guide: where to focus attention, how severe exposure could become, and what an intervention could be worth under different assumptions.

## Selected dataset

**DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS**, Constante, Silva and Pereira (2019), Mendeley Data, Version 5, DOI: https://doi.org/10.17632/8gx2fvg2k6.5.

The source describes provisioning, production, sales and commercial distribution activities. Its data dictionary includes actual and scheduled shipping days, shipping mode, market, order region, order quantities, item totals and profit-ratio information. The source page lists a CC BY 4.0 licence.

The primary analysis is at **unique order level**, not raw order-item-row level. Several product lines can belong to one order, so treating every line as an independent shipment would overstate the sample size.

### Important scope boundary

This dataset supports analysis of **outbound fulfilment and delivery-delay risk**. It does not provide a clean supplier-level failure history or procurement lead-time record. The paper will not claim to measure supplier failure or upstream procurement reliability.

Historical shipping times are measured from the dataset. Added disruption days, disruption probabilities, recovery effectiveness and penalty values are simulation assumptions and will be labelled as such.

## Core method

- Data audit and privacy-safe cleaning.
- Descriptive statistics and group comparisons.
- Delay overrun: actual shipping days minus scheduled shipping days.
- Chi-square test for differences in late-delivery proportions, with Cramér's V.
- Kruskal-Wallis test for differences in delay distributions, with an effect-size estimate.
- Monte Carlo simulation using resampled historical daily order cohorts.
- Scenario and sensitivity analysis.

No machine learning, advanced stochastic optimisation, copulas or complex proofs are required.

## Research package

- AGENT_BATCH_PROMPT.md: execution instructions for a coding/research agent.
- docs/research_design_and_viva_guide.md: approved scope, methods and explainers.
- docs/literature_review_matrix.md: starting evidence matrix with verified DOI links.
- data/README.md: source, download and privacy instructions.
- src/run_analysis.py: reproducible EDA, statistical tests, charts and Monte Carlo scaffold.

## Run the analysis

1. Download the CSV from https://data.mendeley.com/datasets/8gx2fvg2k6/5.
2. Place it at data/raw/DataCoSupplyChainDataset.csv.
3. Install packages: pip install -r requirements.txt.
4. Run: python src/run_analysis.py --data data/raw/DataCoSupplyChainDataset.csv.

The script writes aggregated, privacy-safe tables and charts under results/. It does not write personal customer details to output files.

## Research integrity

- The source field Late_delivery_risk is audited for consistency only. It is not used as a predictor or as a substitute for a transparent delay calculation.
- Revenue or profit associated with a delayed order is called **value exposed**, not actual loss.
- Counterfactual recovery scenarios are not causal estimates. Mode assignment and route mix may be confounded.
- No statistical finding is included in the paper until it is generated from the downloaded source data and independently checked.
- The Capacity Planning paper in the user's Library is a formatting benchmark only. Its data, method, argument and results are not reused.
