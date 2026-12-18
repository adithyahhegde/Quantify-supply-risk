# Dataset provenance and handling

## Primary dataset

Stefano, F., Zanichelli, F., & Jannach, D. (2026). *B2B-Parts-Rec* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.19492687

Zenodo identifies this as a fully anonymised, real-world industrial B2B procurement dataset collected from an industrial partner. It concerns procurement of spare parts, machinery components and catalog supplies in food and beverage manufacturing. The record provides six yearly CSV files, each semicolon-separated, totalling about 193.5 MB. The Zenodo record lists a Creative Commons Attribution 4.0 International (CC BY 4.0) licence; users must attribute the creators and DOI and review the current record terms before reuse.

**Important metadata reconciliation:** the Zenodo landing-page description and indexed metadata have displayed inconsistent aggregate counts for orders/customers. Do not copy a headline count into the paper. The analysis must compute row counts, distinct order IDs, distinct customers, distinct items and distinct customer-item-order events directly from the six downloaded files and report the definitions used.

## Files

- `2024_full_anonymus_v2_final.csv`
- `2025_full_anonymus_v2_final.csv`
- `2026_full_anonymus_v2_final.csv`
- `2027_full_anonymus_v2_final.csv`
- `2028_full_anonymus_v2_final.csv`
- `2029_full_anonymus_v2_final.csv`

The repository uses Git LFS for large files. A reproducible GitHub Actions workflow downloads the six public Zenodo files directly and checks their published MD5 checksums before analysis. Raw rows remain outside this project repository.

## Fields used

- `ORDER_ID`: anonymised order identifier.
- `CUSTOMER_ID`: anonymised industrial customer.
- `REQUEST_DATE`: transaction date shifted by a fixed offset for anonymisation.
- `ITEM_ID`: anonymised part/catalog item.
- `LINE_ID`, `MACHINE_ID`, `PRODUCT_MODEL_ID`: operational-use context.
- `LOCATION`: anonymised macro-region.
- `PRICE_EXACT`: recorded unit price.

Text-vector fields are not required for this study.

## Evidence boundaries

The dataset does not supply physical order quantity, supplier identifiers, actual procurement lead times, on-hand inventory, reorder points, shortage costs or observed stockout/failure labels. Therefore, empirical demand is purchase-event frequency, not consumed units. Reserves are measured in demand-event equivalents. Machine/line breadth is an observed-use proxy, not proof of criticality. Recorded price is an exposure proxy, not a loss estimate. Delay probabilities and added days are scenario assumptions.

Because `REQUEST_DATE` is shifted by a fixed offset, analyse elapsed intervals between dates, not original dates, seasonality or named calendar periods.

## Privacy and quality

Do not commit raw customer/item/order identifiers or row-level simulation outputs. Public outputs should be aggregated and use ranked labels rather than source IDs. Audit file sizes, source checksums, row counts, exact duplicate rows, duplicate event keys, missing identifiers/dates, invalid dates, price missingness and distinct entity counts.
