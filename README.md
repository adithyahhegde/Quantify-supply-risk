# Quantifying Supply Chain Risk Using Simulation

**Research level:** MBA Supply Chain Analytics — moderate, decision-oriented, and viva-friendly.

## Research direction

**Working title:** *Quantifying Demand and Replenishment Risk in Retail Supply Chains: A Monte Carlo Simulation Approach*

The study will use real historical retail demand from the **M5 Walmart Forecasting dataset** as its empirical foundation. It will examine how demand variability interacts with uncertain replenishment lead times and how practical inventory policies change stockout risk and cost.

### Important evidence boundary

The M5 dataset contains historical product-store sales, calendar information and prices. It does **not** record supplier failures or procurement lead times. Therefore:
- Demand patterns and demand variability will be measured from the real dataset.
- Replenishment lead-time uncertainty and supplier disruption events will be explicit simulation assumptions/scenarios, not claimed as observed facts.
- Results will be described as conditional simulation outcomes, not forecasts of actual Walmart supplier failures.

The research will not claim that the dataset directly measures supplier reliability.

## Planned analysis

1. Data audit and cleaning; select a manageable, defensible subset of product-store series.
2. Descriptive statistics: mean, standard deviation, coefficient of variation, zero-demand frequency and seasonality.
3. Segment products by demand variability/intermittency where appropriate.
4. Build an interpretable inventory simulation using empirical demand resampling and clearly stated lead-time scenarios.
5. Compare a baseline replenishment policy with practical safety-stock and contingency-buffer policies.
6. Report average inventory cost, stockout frequency, service level/fill rate, shortage units and high-percentile cost.
7. Use confidence intervals and sensitivity analysis to show how conclusions change when disruption assumptions change.

## Complexity guardrails

- No advanced stochastic optimization, complex copulas, deep learning or opaque models.
- Use Python with pandas, NumPy, SciPy and Matplotlib.
- Explain every metric and method in plain language, with a short viva explanation.
- Keep measured dataset findings separate from assumed scenario inputs and simulated outputs.
- Do not insert numerical findings until the analysis has actually been run and checked.

## Data

Primary source: [M5 Forecasting - Accuracy (Kaggle)](https://www.kaggle.com/competitions/m5-forecasting-accuracy/data)

A convenient daily-data mirror is [skforecast/m5_daily on Hugging Face](https://huggingface.co/datasets/skforecast/m5_daily).

The raw competition files are not committed to this repository. See [data/README.md](data/README.md) for download and handling instructions.

## Project structure

- `data/raw/`: locally stored original data (not committed)
- `data/processed/`: reproducible cleaned extracts
- `notebooks/`: exploratory and simulation notebooks
- `src/`: reusable analysis and simulation code
- `results/figures/`: publication-ready figures
- `results/tables/`: result tables
- `docs/`: research design, data dictionary and viva notes
- `paper/`: manuscript drafts and references

## Reproducibility and integrity

All charts and tables in the paper must be generated from retained analysis outputs. Record the dataset version, filters, date range, random seed, simulation count and parameter assumptions. Do not commit personal data or large raw files.

## Current status

Project scaffold and research direction only. No empirical findings or simulation results are claimed yet.
