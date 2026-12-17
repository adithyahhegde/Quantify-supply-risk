# Research design and viva guide

## 1. Research problem

Industrial spare parts are different from fast-moving retail products. Some parts are requested repeatedly, while others are needed infrequently and at irregular intervals. A replenishment delay can therefore create very different levels of exposure across part–customer combinations. A common inventory rule may protect frequently requested items but may not be appropriate for low-frequency, irregular demand.

This study uses actual historical B2B purchase-event records to measure frequency and irregularity, then simulates how uncertain replenishment delays affect demand events during the replenishment window. The intent is to create an interpretable risk-prioritisation approach, not to claim that the dataset records actual stockouts.

## 2. Research objectives

1. Measure purchase-event frequency and inter-arrival variability for industrial spare-part items at customer–item level.
2. Identify demand profiles that combine high request frequency, irregular timing and broad observed use across machines or production lines.
3. Examine whether purchase-event frequency is associated with item use breadth and recorded price exposure.
4. Simulate demand events during assumed replenishment windows under routine and delayed-replenishment scenarios.
5. Compare event-equivalent reserve levels and identify where additional protection most reduces simulated uncovered demand events.

## 3. Research questions

- RQ1: How frequently are spare-part purchase events observed across customer–item combinations, and how variable are the intervals between them?
- RQ2: Which customer–item profiles combine high frequency, irregular timing and broad use across machines or production lines?
- RQ3: Is observed use breadth associated with purchase frequency or transaction-price exposure?
- RQ4: How do simulated late-replenishment probability and delay duration change the number of demand events occurring within the replenishment window?
- RQ5: How much does an event-equivalent reserve reduce simulated uncovered demand-event exposure, and which demand profiles benefit most?

## 4. Dataset and unit of analysis

Primary source: Stefano, F., Zanichelli, F., & Jannach, D. (2026). B2B-Parts-Rec [Data set]. Zenodo. https://doi.org/10.5281/zenodo.19492687

The source describes anonymised industrial procurement transactions from 238 client companies over six years. The data includes ORDER_ID, CUSTOMER_ID, REQUEST_DATE, ITEM_ID, LINE_ID, MACHINE_ID, PRODUCT_MODEL_ID, LOCATION and PRICE_EXACT.

The basic analysis event is one unique customer–item–order occurrence. The source files are order-line records; duplicate rows or multiple item lines within one order must be inspected before defining the event key. A purchase event is not a physical unit of demand because quantity is not supplied.

The source repository states that REQUEST_DATE has been shifted by a fixed offset. Relative intervals are retained for analysis, but calendar seasonality and original calendar dates are not inferable.

## 5. Variables and measures

- Purchase-event count: number of unique customer–item–order occurrences.
- Active request dates: distinct dates on which that customer requested the item.
- Inter-arrival gap: number of days between consecutive active request dates.
- Mean/median inter-arrival gap: typical interval between observed demand events.
- Gap coefficient of variation: standard deviation of inter-arrival gaps divided by their mean. Higher values indicate less regular timing.
- Machine breadth: number of distinct machines associated with the item/customer series.
- Production-line breadth: number of distinct production lines associated with the item/customer series.
- Price exposure proxy: sum or average of PRICE_EXACT across observed demand events. This is not order value, spend, lost sales or inventory value unless source documentation establishes that interpretation.

Items used across more machines or production lines may warrant closer operational attention, but machine/line breadth is only a proxy for use reach. It is not a technical criticality assessment.

## 6. Statistical analysis

- Produce a data-quality profile and descriptive statistics for orders, order lines, customers, items, machine/line breadth, prices and request dates.
- Summarise purchase-event counts and inter-arrival gaps by customer–item series and item.
- Use quantile-based frequency and irregularity segments so cut-offs are derived from the empirical distribution.
- Use Spearman rank correlation to examine monotonic association between event frequency, machine/line breadth and price exposure.
- Report sample sizes and confidence intervals where useful. Interpret magnitude and practical meaning, not only p-values.

Do not reproduce the dataset creators' recommendation-system benchmark, price-elasticity/Granger analyses, mutual-information analysis or generic repeat-purchase analysis. The contribution here is demand exposure under assumed replenishment disruption.

## 7. Monte Carlo simulation

Use empirical inter-arrival gaps as the demand-generation input. For each selected customer–item series:
1. Draw observed inter-arrival gaps with replacement.
2. Generate purchase events over an assumed replenishment coverage window.
3. Draw whether replenishment is late using a stated scenario probability.
4. If late, extend the window by a scenario-specific number of extra days.
5. Compare the number of generated demand events with reserve cover of 0, 1, 2 or 3 demand-event equivalents.
6. Record uncovered demand events and the price proxy associated with those events.

### Scenario assumptions

The APQC benchmark page reports a median of 81% for the proportion of supplier orders received by the originally requested date, across a stated sample of 2,205 companies. The complement (19%) may be used as a reference scenario for not-on-time replenishment, not as a direct estimate for the B2B-Parts-Rec companies and not as a probability of complete supplier failure.

Use sensitivity ranges such as 10%, 19% and 30% probability of late replenishment; 7, 14 and 30 additional days; and base replenishment windows such as 7, 14 and 30 days. These are modelling assumptions. Explain the 19% reference carefully and do not imply that the APQC benchmark is specific to this dataset.

### Outcome labels

Use:
- probability of at least one uncovered demand event;
- average and 95th-percentile uncovered event count;
- simulated event count within the replenishment window;
- price-weighted exposure proxy for uncovered events;
- change in exposure when reserve event-equivalents increase.

Do not label these as actual stockout probability, lost sales, physical units short or observed supplier failure rates.

## 8. Why the paper adds value

A single average purchase frequency does not show whether demand is regular or arrives in clusters. This project combines frequency, irregularity and observed use breadth to identify which customer–item profiles may be more exposed to a replenishment interruption. The simulation then tests whether a small event-equivalent reserve is enough under alternative replenishment-delay assumptions.

The managerial output is a prioritisation framework: which item profiles deserve closer monitoring, and how much simulated protection different reserve levels provide. The framework is transparent enough to explain without advanced optimisation.

## 9. Limitations

- No physical quantity, supplier, lead-time or inventory balance fields are present.
- Purchase-event count is a proxy for demand activity, not units consumed.
- The disruption probabilities and extra delay durations are scenario assumptions.
- The APQC not-on-time benchmark is a cross-company reference, not a calibration measured on this dataset.
- Date shifting prevents calendar seasonality claims.
- Machine/line breadth is an operational-use proxy, not verified failure criticality.
- Transaction price is not a direct measure of lost revenue or shortage cost.
- Findings describe the anonymised sample and conditional simulations; they are not causal estimates.

## 10. Viva explanations

**Why did you choose this dataset?**  
It is a real industrial B2B procurement dataset focused on spare parts and machinery components. It includes purchase dates, item identifiers, customer context and links to machines and production lines, which lets us study demand patterns in an industrial setting.

**What is a purchase event?**  
It is one distinct occurrence of a customer requesting a particular item in an order. The dataset does not provide physical quantity, so we count purchase events rather than units.

**What is an inter-arrival gap?**  
It is the number of days between two consecutive observed requests for the same item by the same customer.

**What is Monte Carlo simulation?**  
It repeatedly creates possible demand-and-replenishment outcomes by resampling historical request intervals and changing uncertain delay assumptions.

**What does a reserve of two events mean?**  
It means the simulation tests protection equivalent to two historical request events. It does not mean two physical spare parts because the source does not contain quantities.

**Are we measuring actual supplier failure?**  
No. The dataset has no supplier identifiers or supplier failure records. We simulate late replenishment as a scenario and clearly state the assumptions.

**What is the managerial value?**  
It identifies where demand is irregular and operationally widespread, then compares how event-equivalent protection changes the risk of uncovered requests during a delayed replenishment window.
