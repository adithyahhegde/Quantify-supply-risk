# Agent batch log

## Urgent execution run - 18 December 2026

- Deadline: 6:00 PM IST, 18 December 2026.
- Verified current repository head before changes: `05c586348591ce8804fe2ca86e835ae6bb1f0991`.
- Verified B2B-Parts-Rec Zenodo record, source repository schema and public CSV file names/checksums. The Zenodo landing page/metadata currently surfaces conflicting aggregate count descriptions; the paper must compute counts from raw CSVs rather than repeat disputed headline counts.
- Verified the dataset licence on the Zenodo record as CC BY 4.0. Updated the data guide accordingly.
- The six CSVs are not attached in this conversation or present in the searchable Library. The execution container has no external DNS/network access, so direct local download failed. No empirical statistics or Monte Carlo outputs have been produced in this runtime.
- Updated the analytical simulation to resample each inter-arrival gap together with the observed event count on its arrival date, avoiding independent resampling of timing and event size. Changed Monte Carlo sample selection to stratify across frequency/irregularity profiles, added Wilson Monte Carlo intervals, removed row-level replication export and source identifiers from the generated item chart.
- Added a GitHub Actions workflow that downloads the six public Zenodo files, verifies published MD5 checksums, runs the analysis, uploads a run artifact and commits only aggregate outputs. The workflow is triggered by the code/workflow push. Its run must be checked before treating any result as complete.
- Literature matrix expanded using publisher/institutional records. A page-range detail for Turrini & Meissner remains to be checked against the publisher before final APA use.

## Remaining critical work

1. Confirm the GitHub Actions run actually downloads, audits and analyses all six files.
2. Inspect and validate every generated result and rerun reproducibly.
3. Write the final empirical manuscript with actual observed results, export DOCX/PDF, and complete final QA.
4. If the workflow cannot access Zenodo, the user must upload a ZIP containing all six files:
   `2024_full_anonymus_v2_final.csv` through `2029_full_anonymus_v2_final.csv`.


## Additional methodological correction - 18 December 2026

- Removed price summation and price-weighted simulation output because the source field is unit price and the dataset has no quantity. The analysis now uses median recorded unit price as a separate descriptive variable only; it does not estimate money lost or inventory value.
- Corrected Turrini and Meissner (2019) metadata to *European Journal of Operational Research*, 273(1), 118-130.
- Reconciled Zenodo full-dataset totals (24,532 orders / 285,941 lines / 238 companies) against the stricter benchmark subset (24,512 orders / 285,919 lines / 219 customers with at least three interactions). The analysis will compute actual counts directly from downloaded CSVs.
