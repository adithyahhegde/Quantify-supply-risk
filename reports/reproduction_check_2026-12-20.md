# Independent source-data reproduction check — 20 December 2026

## Scope

The six yearly CSVs in the user-supplied `B2B-Parts-Rec dataset.zip` were independently opened and parsed. This check reproduces the source-data audit and purchase-event key counts. It does not claim a fresh execution of the complete Monte Carlo pipeline.

## Results

- ZIP integrity test: passed.
- Files parsed: six, UTF-8 with semicolon delimiter and the expected 14 source columns.
- Raw rows: 285,941.
- Exact duplicate rows removed across the pipeline's nine analytical fields: 45,245.
- Rows excluded for missing customer, item, order IDs or invalid request dates: zero.
- Consolidated ORDER_ID–CUSTOMER_ID–ITEM_ID event keys: 221,886.
- Distinct orders: 24,532; customers: 238; items: 21,143.
- Parsed shifted request-date range: 2024-01-02 through 2029-12-20.
- Each file's SHA-256 matched the corresponding entry in `results/data_quality_audit.json`.

## Duplicate-count reconciliation

A separate comparison across all 14 source columns returns 44,781 exact duplicate rows. The pipeline compares the nine analytical fields and returns 45,245. The difference is caused by the comparison definition; no additional rows were excluded in this reproduction check.

## Scope boundary

The repository's existing GitHub Actions run `50237836176` completed successfully on 18 December 2026. The current environment independently reproduced the source-data parsing, duplicate rule and event-key counts, but did not rerun `src/run_analysis.py` end-to-end. The committed simulation tables therefore remain supported by the successful recorded workflow run, not by a new local Monte Carlo run on 20 December.

## Interpretation safeguards

Demand is purchase-event frequency, not physical consumption. Reserve cover is measured in demand-event equivalents. Scenario probabilities and additional-delay durations are assumptions. Simulation outputs are conditional uncovered demand-event exposure, not observed stockouts, supplier failure probabilities, service levels or financial losses. PRICE_EXACT is descriptive median unit-price context only.
