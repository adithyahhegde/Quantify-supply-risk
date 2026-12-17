# Dataset provenance and handling

## Primary dataset: B2B-Parts-Rec

Creators: Francesca Stefano, Francesco Zanichelli and Dietmar Jannach (2026).  
Zenodo: https://doi.org/10.5281/zenodo.19492687  
Source repository: https://github.com/Infraste03/B2B-Parts-Rec

The Zenodo record describes anonymised real-world B2B industrial procurement transactions collected from a real industrial partner. It reports 24,532 orders, 285,941 order lines, 238 client companies and six years of activity in food/beverage manufacturing supply chains, involving spare parts, machinery components and catalog supplies.

The dataset is distributed as six semicolon-separated CSV files, one per year:
- 2024_full_anonymus_v2_final.csv
- 2025_full_anonymus_v2_final.csv
- 2026_full_anonymus_v2_final.csv
- 2027_full_anonymus_v2_final.csv
- 2028_full_anonymus_v2_final.csv
- 2029_full_anonymus_v2_final.csv

The source repository uses Git LFS for large data files. Clone it using:

    git lfs install
    git clone https://github.com/Infraste03/B2B-Parts-Rec.git

Use the files under 00-DATA/1_anonymous_dataset/ as the raw input directory. Do not upload the source data to this project repository.

## Fields used

- ORDER_ID: anonymised order identifier.
- CUSTOMER_ID: anonymised industrial customer.
- REQUEST_DATE: transaction date, shifted by a fixed offset for anonymisation.
- ITEM_ID: anonymised spare part or catalog item.
- LINE_ID and MACHINE_ID: production-line and machine context.
- PRODUCT_MODEL_ID: associated machine/product model.
- LOCATION: anonymised macro-region.
- PRICE_EXACT: item price recorded for the transaction.

Text embedding/vector fields and descriptive embeddings are not required for this study and should not be loaded.

## Critical limitations

The dataset does not contain physical order quantity, unit consumption, supplier identity, actual supplier lead time, stock-on-hand, reorder point or observed stockout/failure records. Thus, the empirical outcome is purchase-event demand, not physical units consumed. Simulation reserves are measured in demand-event equivalents and must not be presented as units of inventory. Late-replenishment probability and additional delay duration are explicitly stated scenario inputs.

REQUEST_DATE has been shifted by a fixed offset. Relative time gaps can be analysed, but absolute calendar dates, named months/seasons and original event dates must not be interpreted.

## Privacy and licensing

The records are anonymised. Keep raw records outside the public project repository. Aggregate or pseudonymise output tables; do not publish individual order records. The Zenodo metadata reviewed did not clearly show a separate open-data licence field. Check the record's current access and reuse terms before redistributing any source file or substantial extract. Cite the dataset creators and DOI in the paper.

## Audit requirements

Record downloaded filenames, byte sizes, checksums, row counts, date range, distinct order/customer/item counts, missing values, duplicate order-item keys and date parsing failures. Confirm the exact schema before analysis. Do not assume row counts or field types without checking the files.
