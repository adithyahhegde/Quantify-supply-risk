# Research Design and Viva Guide

## 1. Research question

How does observed retail demand variability, combined with uncertain replenishment lead times, affect inventory stockout risk, and how much can practical inventory buffers reduce that risk?

## 2. Why this is a suitable MBA-level study

The business decision is understandable: how much inventory protection should a retailer hold when demand changes and replenishment may arrive late? The analysis adds quantitative evidence without requiring advanced optimization.

## 3. Dataset and evidence boundary

The M5 Forecasting Accuracy dataset contains daily unit sales for 3,049 products across 10 Walmart stores (30,490 product-store series), together with product/store hierarchy, calendar events and weekly selling prices. The available historical series span 2011-01-29 to 2016-06-19 in the daily mirror.

It does not contain supplier identities, purchase orders, procurement lead times or supplier-failure records. Those variables must not be described as observed data. The empirical portion will estimate demand behavior; replenishment lead times and disruption events will be scenario inputs for the simulation.

Dataset citations:
- Kaggle competition: https://www.kaggle.com/competitions/m5-forecasting-accuracy/data
- Daily-format mirror and dataset description: https://huggingface.co/datasets/skforecast/m5_daily

## 4. Proposed manageable scope

Use a stratified subset of product-store series, chosen after data audit. Include enough series across product departments and demand patterns to compare stable, variable and intermittent demand. Avoid processing all 30,490 series if a smaller sample answers the research question transparently.

## 5. Empirical analysis

- Validate dates, missing values, duplicate keys and sales values.
- Summarize daily and weekly demand.
- Calculate mean demand, standard deviation, coefficient of variation (CV = standard deviation / mean), zero-sales share and selected percentile demand.
- Examine weekday, seasonal and event patterns only where supported.
- Group items into interpretable demand-variability segments. State the exact classification rule before interpreting results.

## 6. Simulation design

A discrete-period inventory model is recommended. Each replication samples demand from the selected item's historical demand observations (or from a fitted distribution only if fit diagnostics justify it). Lead time is sampled from clearly documented scenario assumptions. The inventory policy places replenishment orders when inventory position reaches a reorder point.

Compare:
1. Baseline: current/simple reorder rule with no additional disruption buffer.
2. Safety-stock policy: extra stock sized to a stated demand/lead-time protection target.
3. Higher-buffer policy: a larger protection level.
4. Optional contingency policy: a limited emergency replenishment share, only if assumptions and costs can be defended.

Run a sufficiently large number of replications and check that key averages stabilize. Fix and report the random seed. Keep horizon, demand sample, and cost assumptions consistent across policies.

## 7. Outcomes

- Stockout probability: share of simulated periods/replications with unmet demand.
- Fill rate: share of demand units supplied immediately.
- Average inventory: typical stock held.
- Total relevant cost: holding + ordering + shortage/expediting costs, with each cost assumption disclosed.
- Tail risk: 95th percentile of total cost; optionally CVaR, explained as the average cost among the worst 5% of outcomes.

Avoid claiming these are Walmart's actual costs. They are modeled costs under disclosed assumptions unless an external source supplies defensible values.

## 8. Statistical reporting

Report descriptive statistics and 95% confidence intervals for simulation outcomes. Compare policies using paired replications with common random numbers where practical, so differences are not driven merely by different random draws. Include sensitivity tests for demand variability, mean lead time, disruption probability/severity and shortage-cost assumptions.

## 9. Viva explanations

**What is Monte Carlo simulation?** It is a way to test many plausible futures by repeatedly drawing random values for uncertain inputs such as daily demand and replenishment time.

**Why use it?** One average-demand calculation hides the possibility of unusually high demand or unusually long replenishment. Simulation shows a range of outcomes and how often shortages occur.

**What is safety stock?** Extra inventory held as protection against uncertainty in demand or replenishment.

**What is fill rate?** The proportion of demanded units that can be supplied immediately from available inventory.

**What is the key limitation?** Historical sales are not the same as unconstrained customer demand: sales may be limited by stock availability. The dataset also does not record supplier lead times. Thus, the simulation is a transparent decision experiment, not a direct measurement of Walmart's actual supplier risk.

## 10. Required checks before writing results

- Confirm the exact source files and dataset version.
- Inspect demand distributions and zero-sales frequency.
- Decide sample selection using a documented rule.
- Test alternative demand sampling choices.
- Document all lead-time and cost assumptions with sources or label them as illustrative.
- Verify the model with simple hand-calculated test cases.
- Check convergence and sensitivity.
- Generate all manuscript tables and figures from saved outputs.
