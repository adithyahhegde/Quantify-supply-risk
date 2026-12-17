# Data source and handling

## Primary dataset

**DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS**  
Authors: Fabian Constante, Fernando Silva and António Pereira  
Mendeley Data, Version 5 (2019)  
DOI: https://doi.org/10.17632/8gx2fvg2k6.5  
Landing page: https://data.mendeley.com/datasets/8gx2fvg2k6/5  
Licence displayed on the source page: CC BY 4.0

The source page describes structured supply-chain data and an accompanying variable-description file. The data dictionary defines:
- Days for shipping (real): actual shipping days.
- Days for shipment (scheduled): scheduled delivery days.
- Delivery Status and Late_delivery_risk.
- Shipping Mode, Market and Order Region.
- Order Item Quantity, Order Item Total and Order Item Profit Ratio.

The data is commonly distributed as a 180,519-row, 53-column CSV, but the analysis script must verify the exact downloaded file's shape and fields rather than assume all mirrors are identical.

## Download

1. Open the Mendeley Data landing page above.
2. Download the latest Version 5 files.
3. Place DataCoSupplyChainDataset.csv in this folder's raw/ subfolder.
4. Do not commit the raw CSV to GitHub.

Main file mirror:
https://data.mendeley.com/public-files/datasets/8gx2fvg2k6/files/72784be5-36d3-44fe-b75d-0edbf1999f65/file_downloaded

Data dictionary:
https://data.mendeley.com/public-files/datasets/8gx2fvg2k6/files/29dc7b05-dda6-4834-8354-5b5cc44430df/file_downloaded

## Data privacy

The raw file may contain customer names, email addresses, customer identifiers, street details, postcodes, coordinates and masked credential fields. The project must load only the fields needed for the study. Do not export or commit these identifiers or attributes. Outputs must be aggregated or de-identified.

## Key modelling limitation

The dataset captures outbound order fulfilment. It does not give a reliable supplier-level failure variable, purchase-order lead time, inventory-on-hand or warehouse stockout history. The paper must not describe shipping delay as supplier failure.

## Provenance and quality checks

Record the file name, version, byte size and SHA-256 checksum. Check the exact row and column counts, missingness, duplicate order IDs, multiple item lines per order, inconsistent shipping attributes within an order, cancellations and date parsing. Test how the supplied late-delivery label relates to the actual-versus-scheduled shipping-day calculation. Never silently repair or discard rows; quantify each exclusion.
