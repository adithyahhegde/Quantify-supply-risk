# Agent batch log

## Research setup batch — 17 December 2026

Scope: reassessed dataset fit and moved the project from the provisional DataCo delivery-risk direction to B2B-Parts-Rec industrial purchase-event demand. Added/updated the research brief, data handling guide, design/viva guide, literature matrix, manuscript outline, batch agent prompt and reproducible analysis pipeline.

Reason for dataset decision: B2B-Parts-Rec is documented as anonymised real-world industrial procurement data from a real industrial partner, covering spare parts, machinery components and catalog supplies. The source includes transaction dates, item/customer identifiers and machine/production-line context. The dataset does not include physical quantity, suppliers, lead times or inventory. The project therefore measures purchase-event demand and simulates conditional replenishment-delay exposure, rather than claiming actual stockouts or supplier failures.

Validation: repository structure and dataset-source metadata reviewed. Analysis code is designed to inspect the six semicolon-separated Git-LFS CSVs and fail clearly if data are missing. Numerical analysis has not yet been run because the raw dataset has not been downloaded into this repository/runtime.

Next: run Batch 1 after obtaining the raw files locally; verify data schema and terms before reporting any empirical result.
