# Data directory

## Primary dataset: M5 Forecasting - Accuracy

Source: https://www.kaggle.com/competitions/m5-forecasting-accuracy/data

Daily-format mirror: https://huggingface.co/datasets/skforecast/m5_daily

The dataset includes daily unit sales for 3,049 products across 10 Walmart stores (30,490 product-store time series), product/store hierarchy, calendar events and weekly selling prices. The daily mirror documents 1,969 days from 2011-01-29 through 2016-06-19.

### Files likely to be used

- `sales_train_validation.csv` or the daily Parquet mirror: historical sales
- `calendar.csv`: date and event information
- `sell_prices.csv`: weekly item-store prices

### Download and handling

Download the original files from Kaggle after accepting the competition/data terms, or use the daily-format mirror. Place raw files in `data/raw/`. Do not commit large raw files to GitHub. Keep the original data unchanged and write cleaned extracts to `data/processed/`.

### Important limitation

The dataset does not include supplier identities, purchase orders, procurement lead times, inventory-on-hand, stockout flags or supplier-failure events. Demand is empirical; replenishment lead times, disruption probability and cost parameters in the simulation must be separately sourced or explicitly labelled as scenario assumptions.

### Citation

Kaggle. (2019). *M5 Forecasting - Accuracy* [Data set]. https://www.kaggle.com/competitions/m5-forecasting-accuracy/data

The mirror describes the underlying M5 competition data and its structure: https://huggingface.co/datasets/skforecast/m5_daily
