# Research design and viva guide

## 1. Research problem

Industrial spare-parts demand is heterogeneous. Some customer–item combinations generate repeated purchase events, while others are intermittent or irregular. A replenishment delay can therefore expose different demand profiles to different levels of uncovered purchase-event activity.

This study uses historical B2B procurement transactions to describe purchase-event frequency and the timing between active request dates. It then uses Monte Carlo resampling to examine how demand events may accumulate within replenishment windows under explicitly assumed late-replenishment scenarios. The study does not observe actual supplier delays or stockouts.

## 2. Research objectives

1. Measure purchase-event frequency and inter-arrival variability for industrial spare-part items at customer–item level.
2. Identify demand profiles combining higher event frequency, irregular timing and broader observed use across machines or production lines.
3. Examine associations between purchase-event frequency, machine/line use breadth and median recorded unit price.
4. Simulate demand events during assumed replenishment windows under routine and delayed-replenishment scenarios.
5. Compare reserve levels expressed as demand-event equivalents and identify where additional protection most reduces simulated uncovered demand-event exposure.

## 3. Research questions

- RQ1: How frequently are spare-part purchase events observed across customer–item combinations, and how variable are the intervals between active request dates?
- RQ2: Which customer–item profiles combine higher frequency, irregular timing and broad observed use across machines or production lines?
- RQ3: Are purchase-event frequency and gap irregularity associated with observed machine/line breadth or median recorded unit price?
- RQ4: How do assumed late-replenishment probability and delay duration change simulated demand events within the replenishment window?
- RQ5: How much does an event-equivalent reserve reduce simulated uncovered demand-event exposure, and how do outcomes differ by demand profile?

## 4. Dataset and unit of analysis

Primary source: B2B-Parts-Rec, Zenodo, DOI https://doi.org/10.5281/zenodo.19492687.

The six yearly source files contain 285,941 order-line records, 24,532 distinct orders and 238 customers. The analytical fields include ORDER_ID, CUSTOMER_ID, REQUEST_DATE, ITEM_ID, LINE_ID, MACHINE_ID, PRODUCT_MODEL_ID, LOCATION and PRICE_EXACT, together with descriptive text fields.

The analysis defines a purchase-event key as a unique ORDER_ID–CUSTOMER_ID–ITEM_ID combination after removing exact duplicates across the nine analytical fields. This yields 221,886 consolidated purchase-event keys. This is an event-counting convention, not a physical unit quantity. Multiple records for the same customer, item and order are consolidated into one event.

The source documentation states that REQUEST_DATE is shifted by a fixed offset for anonymisation. Relative elapsed intervals are used; calendar seasonality and original calendar dates are not inferred.

## 5. Variables and measures

- Purchase-event count: number of unique customer–item–order occurrences.
- Active request dates: distinct dates on which a customer requested the item.
- Inter-arrival gap: elapsed days between consecutive active request dates for a customer–item series.
- Mean/median inter-arrival gap: average or median elapsed time between active request dates.
- Gap coefficient of variation (CV): standard deviation of inter-arrival gaps divided by their mean. A larger CV indicates greater variation in observed timing.
- Annualised event intensity: purchase-event count divided by the observed span in days, multiplied by 365. This is a descriptive rate, not physical consumption.
- Machine breadth: number of distinct machines associated with the customer–item series.
- Production-line breadth: number of distinct production lines associated with the customer–item series.
- Median recorded unit price: median PRICE_EXACT for the customer–item series. It is descriptive context only; it is not spend, order value, shortage cost, lost sales or inventory value.

Machine and line breadth indicate observed operational-use reach. They do not establish engineering criticality or the consequences of a part failure.

## 6. Data-quality and duplicate handling

The uploaded archive was checked for ZIP integrity and contained all six expected CSV files. Each file parsed as a UTF-8 semicolon-delimited file with 14 source columns. The six CSV SHA-256 hashes match the values recorded in the committed data-quality audit.

The analysis removes exact duplicate rows across its nine analytical fields. A separate comparison across all 14 source columns produces a different duplicate count because it includes descriptive text fields. Do not treat these two diagnostics as interchangeable. The reproducible pipeline's nine-field definition is retained for the reported empirical results.

Rows with missing customer, item, order identifiers or invalid request dates are excluded by the pipeline; the recorded audit reports zero such exclusions.

## 7. Statistical analysis

- Produce a data-quality profile and descriptive statistics for orders, order lines, customers, items, machine/line breadth, unit prices and request dates.
- Summarise purchase-event counts and inter-arrival gaps by customer–item series and item.
- Use empirical quantile cut-offs to segment annualised event intensity and gap CV into higher/lower frequency and more/less irregular profiles. Series without enough active dates to estimate gap variability remain labelled as insufficient gap history.
- Use Spearman rank correlation to examine monotonic associations between event intensity, machine breadth, line breadth, median recorded unit price and gap CV.
- Report sample sizes and p-values, and interpret association magnitudes rather than treating statistical significance as practical importance.

The reported associations are descriptive and do not establish causality.

## 8. Monte Carlo simulation

The simulation resamples observed inter-arrival gaps together with the corresponding event count on the arrival date. This preserves the pairing between arrival timing and the number of purchase events recorded on that date.

For each eligible customer–item series:
1. Draw observed inter-arrival gaps with replacement.
2. Generate a sequence of future purchase-event dates over the assumed replenishment window.
3. Apply a scenario-specific probability that the replenishment is late.
4. If late, extend the base replenishment window by the scenario's assumed additional days.
5. Compare the generated event count with reserve cover of 0, 1, 2 or 3 demand-event equivalents.
6. Record uncovered demand-event counts and the probability of at least one uncovered event.

The model uses a 14-day base window and samples 60 eligible customer–item series across available demand profiles, requiring at least five active request dates. The overall summary is an equally balanced sample-panel comparison; it is not a population-weighted estimate across all customer–item series.

### Scenario assumptions

| Scenario | Late-replenishment probability | Additional delay if late |
|---|---:|---:|
| Routine window | 0% | 0 days |
| Reference late receipt | 19% | 7 days |
| Moderate stress | 30% | 14 days |
| Severe stress | 40% | 30 days |

The 19% reference is the complement of APQC's reported 81% median on-time benchmark across 2,205 companies. It is an external scenario anchor only, not a measured probability for B2B-Parts-Rec or an estimate of complete supplier failure.

Sensitivity analysis varies late-replenishment assumptions across 10%, 19% and 30%, and additional delays of 7, 14 and 30 days. These are assumptions, not observed supplier performance.

### Outcome labels

Use:
- probability of at least one uncovered demand event;
- mean and 95th-percentile uncovered demand-event count;
- simulated demand-event count within the replenishment window;
- changes in simulated uncovered-event exposure as reserve event-equivalents increase.

Do not report physical shortage quantities, actual stockout probability, lost sales, supplier failure rates, service levels or financial losses. The dataset does not contain the fields needed to estimate them.

## 9. Selected validated results

The committed data audit reports 285,941 source rows, 45,245 exact duplicate rows removed under the nine-field analytical rule, 221,886 consolidated purchase-event keys, 24,532 orders, 238 customers and 21,143 items.

In the balanced 60-series reference simulation panel, the estimated probability of at least one uncovered demand event is 14.88% with no event-equivalent reserve and 4.54% with a one-event-equivalent reserve. Under severe stress, the corresponding estimates are 18.68% and 6.52%. These are conditional simulation outputs, not observed stockout probabilities.

At one event-equivalent reserve, sensitivity estimates range from 4.49% under the 10% late / 7-day additional-delay assumption to 6.07% under the 30% late / 30-day additional-delay assumption.

The Spearman association between annualised event intensity and machine breadth is approximately 0.292; between event intensity and line breadth, approximately 0.142; between event intensity and median recorded unit price, approximately 0.006 (p = 0.251); and between gap CV and machine breadth, approximately 0.451. These are associations, not causal effects.

## 10. Why the paper adds value

A single average purchase frequency does not show whether requests arrive regularly or unevenly. This project combines event frequency, inter-arrival irregularity and observed machine/line use breadth to describe different customer–item profiles. It then tests how a small event-equivalent reserve changes simulated exposure under explicit replenishment-delay assumptions.

The managerial output is a transparent monitoring and prioritisation framework. It indicates which demand profiles may warrant closer attention and how alternative reserve-event levels perform in the specified simulation. It does not prescribe physical stock quantities.

## 11. Limitations

- Physical order quantities are absent; purchase-event counts are not units consumed.
- Supplier identifiers, actual procurement lead times, inventory balances, reorder points and stockout records are absent.
- Late-replenishment probabilities and extra-delay durations are scenario assumptions.
- The APQC benchmark is a cross-company reference, not a dataset-specific calibration.
- Shifted dates prevent inference about original calendar seasonality.
- Machine/line breadth is an operational-use proxy, not verified engineering criticality.
- PRICE_EXACT is used only as a descriptive recorded unit-price field; no price-weighted loss or spend is estimated.
- The simulation uses a balanced panel of 60 eligible customer–item series, so aggregate results are not population-weighted estimates.
- Findings are descriptive and conditional; they are not causal estimates or actual inventory service-level measures.

## 12. Viva explanations

**Why did you choose this dataset?**  
It is a real industrial B2B procurement dataset focused on spare parts and machinery components. It includes request dates, item and customer identifiers, and machine/production-line context, allowing demand-event patterns to be studied in an industrial setting.

**What is a purchase event?**  
It is one distinct customer–item–order occurrence after exact duplicate removal. The dataset does not provide physical quantity, so the study counts purchase events rather than units.

**What is an inter-arrival gap?**  
It is the number of elapsed days between two consecutive active request dates for the same customer and item.

**Why use coefficient of variation?**  
It scales the standard deviation of the gaps by their mean, making timing variability easier to compare across customer–item series with different average gap lengths.

**What does a reserve of two events mean?**  
It means the simulation tests protection equivalent to two observed purchase events. It does not mean two physical spare parts because quantities are unavailable.

**What is Monte Carlo simulation?**  
It repeatedly generates possible demand-window outcomes by resampling historical inter-arrival gaps and applying explicit late-replenishment assumptions.

**Are we measuring actual supplier failure?**  
No. The dataset has no supplier identifiers, actual lead times or supplier-failure records. Late replenishment is represented only through scenario assumptions.

**Why is the APQC 19% used?**  
APQC reports an 81% median on-time benchmark across 2,205 companies. Its 19% complement is used as an external reference scenario, not as an estimate for this dataset.

**What is the managerial value?**  
It shows how demand frequency and timing irregularity differ across customer–item combinations, and compares how event-equivalent protection changes simulated uncovered-event exposure during assumed replenishment delays.
