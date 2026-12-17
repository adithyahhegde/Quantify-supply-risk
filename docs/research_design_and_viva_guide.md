# Research design and viva guide

## 1. Research problem

Delivery delays are often reduced to a binary indicator: late or not late. That is insufficient for operational decisions. A one-day overrun and a four-day overrun may be treated identically by a binary label, even though their operational implications differ. A small number of delayed high-value orders may also represent more exposure than many delayed low-value orders.

This study measures delay frequency, delay severity and the concentration of order value associated with delayed fulfilment. It then uses Monte Carlo simulation to test how additional transport disruption and a targeted recovery action could change the range of outcomes.

## 2. Research objectives

1. Describe actual shipping-time performance and quantify overrun beyond scheduled shipping time.
2. Compare delivery risk across shipping modes, markets and regions using order-level observations.
3. Identify segments that combine high late-delivery rates with substantial order volume or value exposure.
4. Simulate baseline, disruption-stress and targeted-recovery scenarios.
5. Estimate the reduction in late-order exposure associated with recovery assumptions and calculate a break-even intervention spend under alternative penalty assumptions.

## 3. Research questions

- RQ1: How frequently and by how many days do orders exceed scheduled shipping time?
- RQ2: Do delivery-overrun distributions differ across shipping modes and markets?
- RQ3: Which market–shipping-mode segments account for the largest concentration of delayed-order exposure?
- RQ4: How does simulated disruption severity change 30-day late-order exposure?
- RQ5: Under what assumptions does targeted recovery provide an economically defensible reduction in late deliveries?

## 4. Dataset and unit of analysis

Primary source: Constante, F., Silva, F., & Pereira, A. (2019). *DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS* (Version 5). Mendeley Data. https://doi.org/10.17632/8gx2fvg2k6.5

The data dictionary contains actual and scheduled shipping days, order-item quantity and value, shipping mode, market and region. The raw file is structured at order-item level. Since one order may contain multiple item lines, shipping-time analysis must use one record per unique Order Id. Order-item quantity and value may be summed to order level; shipping fields must be checked for consistency within each order.

The analysis concerns outbound fulfilment and delivery-time disruption, not upstream supplier failure. The dataset does not include supplier IDs, supplier delivery reliability, procurement lead times, inventory on hand or actual warehouse stockout records.

## 5. Variable definitions

- Actual shipping days: recorded actual shipping duration.
- Scheduled shipping days: planned shipping duration.
- Delay overrun: actual shipping days minus scheduled shipping days.
- Late shipment: delay overrun greater than zero.
- Positive delay severity: maximum of delay overrun and zero.
- Order quantity: sum of line quantities within an order.
- Order value: sum of line-level Order Item Total within an order.
- Profit proxy: sum of Order Item Total multiplied by Order Item Profit Ratio, only if file inspection confirms field meaning and valid interpretation.

Order value or profit proxy associated with late orders is an exposure indicator. It is not proof that the sale or profit was lost.

## 6. Statistical analysis

### Descriptive analysis

Report order counts, mean and median actual shipping days, scheduled shipping days, delay overrun, late-delivery proportion, 90th and 95th percentile delay severity, order quantity and order value exposure. Show the denominator for every rate.

### Group comparison

- Use a chi-square test to examine whether late-delivery proportions differ by shipping mode or market. Report Cramér's V to describe association strength.
- Use the Kruskal-Wallis test to compare delay-overrun distributions across groups. Report an effect size, not only a p-value.
- Where useful, provide Wilson confidence intervals for late-delivery proportions.
- Because there may be many rows, interpret effect sizes and practical differences rather than treating small p-values as automatically important.

All shipment-level calculations must use unique orders. If a field is not consistent within Order Id, quantify the inconsistency and apply a pre-declared exclusion rule.

## 7. Monte Carlo simulation

Use a **daily-cohort bootstrap**: sample historical calendar days with replacement, then include the order cohort recorded on each sampled day. This preserves realistic variation in daily order counts and the observed mix of shipment characteristics better than drawing independent item lines.

For each simulated 30-day horizon, compare:

1. Historical baseline: resampled actual and scheduled shipping-day pairs, with no added shock.
2. Moderate disruption: an illustrative 10% of orders receive an additional one day.
3. Severe disruption: an illustrative 20% of orders receive an additional two days.
4. Targeted recovery: the severe-disruption scenario, where an illustrative 50% of shock-affected orders recover one day.

These shock probabilities, added days and recovery effectiveness are **scenario assumptions**, not frequencies observed in the dataset. They must be varied in sensitivity analysis. Do not describe them as empirically estimated supplier-failure probabilities.

Use a fixed random seed and at least 2,000 replications if runtime permits. Check whether the mean outcome stabilises as replications increase. Use common random draws across policy comparisons where practical.

### Outcomes

- Simulated number and percentage of late orders.
- Average and 95th-percentile delay overrun.
- Order units associated with late shipments.
- Order value associated with late shipments.
- Profit proxy associated with late shipments, if valid.
- Orders affected by the recovery intervention.
- Break-even recovery spend per treated order, calculated under alternative assumed penalties per late order.

## 8. What makes the study useful

The study connects **frequency, severity and business exposure**. A segment can be high-risk because it has many late orders, unusually long overruns, a high order value, or a combination of these. Managers can therefore prioritise by exposure rather than by a generic risk score.

The simulation adds a second decision layer: it shows how the late-order distribution could worsen under a transparent shock and what a limited recovery intervention might achieve. The break-even calculation converts an operational improvement into a management decision without pretending that the dataset contains actual recovery costs.

## 9. Assumptions and limitations

- The secondary dataset's provenance and representativeness must be discussed cautiously.
- Order-item rows are not independent shipments.
- The source's Late_delivery_risk field may be mechanically related to actual and scheduled shipping days. It is used only for a consistency audit, never as a predictive feature.
- Differences between shipping modes are observational, not causal; shipment assignment may depend on route, urgency, geography or customer choice.
- Simulated disruption and recovery values are assumptions.
- Order value exposed to delay is not realised financial loss.
- No supplier-level reliability conclusions can be drawn.

## 10. Viva explanations

**Why did you choose this dataset?**  
It contains actual and scheduled shipping durations along with order quantity, value and shipping segments. This makes it possible to measure both how often deliveries are late and the scale of the orders associated with delay.

**What is Monte Carlo simulation?**  
It is a method of repeatedly generating plausible outcomes by sampling from observed data and changing uncertain conditions. Here, historical daily order groups are resampled and disruption scenarios are applied.

**Why use the actual-minus-scheduled difference?**  
It measures how far delivery performance deviates from the promise. A positive value means the order exceeded its scheduled shipping time.

**Why not use the Late_delivery_risk column directly?**  
The label may be derived from the same actual and scheduled shipping-day fields. Using it would hide the calculation and could create a circular analysis. We derive delay transparently and use the supplied label only to audit consistency.

**What is the study's value?**  
It identifies where delay frequency, severity and order value exposure accumulate, then quantifies how that exposure changes under defined disruption and recovery scenarios.

**Does the study prove that expediting causes better delivery?**  
No. The intervention is simulated. It indicates what could happen under stated assumptions, not a causal effect measured from a controlled operational trial.

## 11. Required evidence before finalising results

- Download and hash the canonical dataset.
- Verify schema, row count, time period and data dictionary.
- Document missing data, cancellations and inconsistent order attributes.
- Validate order-level aggregation and label consistency.
- Execute statistical analysis and Monte Carlo simulation.
- Check convergence and sensitivity to disruption/recovery assumptions.
- Regenerate all tables and figures from code.
- Write results only after the above checks pass.
