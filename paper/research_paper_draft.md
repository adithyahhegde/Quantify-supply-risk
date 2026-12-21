# Abstract

Industrial spare-parts demand differs across customer–item combinations in purchase-event frequency, timing regularity and observed use across machines and production lines. This study examines how these demand patterns interact with uncertain replenishment windows using the B2B-Parts-Rec industrial procurement dataset. Six annual CSV files contain 285,941 source rows from 238 customers and 21,143 items. After removing 45,245 exact duplicates under the nine-field analytical rule, 221,886 unique ORDER_ID–CUSTOMER_ID–ITEM_ID purchase-event keys remain. Demand is measured as purchase events, not physical units. Inter-arrival gaps between active request dates describe timing regularity. Spearman analysis identifies a positive association between annualised event intensity and machine breadth (ρ = .292), a weaker association with production-line breadth (ρ = .142), and no statistically supported association with median recorded unit price (ρ = .006, p = .251). A Monte Carlo experiment resamples observed inter-arrival gaps jointly with arrival-date event counts for a balanced panel of 60 eligible customer–item series. Under the reference scenario (19% assumed late-replenishment probability and seven additional days if late), the estimated probability of at least one uncovered demand event declines from 14.88% with no reserve to 4.54% with one demand-event-equivalent reserve. Under severe stress (40% and 30 additional days), the corresponding values are 18.68% and 6.52%. These are conditional simulation outputs, not observed stockout probabilities or physical service levels. The study provides an interpretable monitoring framework while making the limits of transaction-only evidence explicit.

**Keywords:** spare parts; supply-chain disruption; purchase-event demand; inter-arrival gaps; Monte Carlo simulation; replenishment risk; demand irregularity

# 1. Introduction

Industrial spare parts support production equipment and maintenance operations, but the demand for individual parts is often intermittent and uneven. A part may be requested repeatedly by one customer, infrequently by another, or across several machines and production lines. A delay in replenishment can therefore coincide with different levels and patterns of purchase activity. Portfolio averages can conceal this heterogeneity.

Supply-chain risk research discusses mitigation and contingency strategies under uncertainty (Tang, 2006; Tomlin, 2006; Snyder et al., 2016). Spare-parts research separately highlights intermittent demand, demand-distribution choices and the value of elapsed-time information (Lengu et al., 2014; Pennings et al., 2017; Turrini & Meissner, 2019). Conventional inventory service and shortage-cost measures, however, generally require quantities, inventory positions, supplier lead times or observed shortage outcomes. These fields are not available in the dataset used here.

This study therefore makes a bounded contribution. It describes purchase-event frequency and inter-arrival variability at customer–item level, then uses Monte Carlo resampling to test how many purchase events may occur within hypothetical replenishment windows extended under late-replenishment assumptions. Reserve cover is expressed in demand-event equivalents, not physical units.

**Research question:** How does historical purchase-event demand at customer–item level, combined with uncertain replenishment delays, affect simulated uncovered demand-event exposure?

The study does not estimate supplier reliability, physical stockout probability, inventory cost savings or causal effects.

# 2. Critical literature review

## 2.1 Supply-chain disruption management

The literature relevant to this study falls into two connected but distinct streams: supply-chain disruption management and intermittent spare-parts demand. The distinction matters because the first stream often models supplier-side disruption and mitigation, while the second studies the stochastic behaviour of demand and its consequences for forecasting and inventory control. The present transaction file observes neither supplier receipt performance nor physical inventory outcomes, so it draws on both streams without claiming to reproduce their performance measures.

Tang (2006) provides a broad synthesis of quantitative supply-chain risk-management strategies, including mitigation and contingency approaches. Its value here is conceptual: it frames risk management as a decision problem under uncertainty rather than a single forecast. Tomlin (2006) develops a model-based comparison of mitigation and contingency strategies for supply disruption. This is more directly relevant to the protection question, but its conclusions depend on modelled supplier reliability, capacity and disruption assumptions. Those variables are absent from B2B-Parts-Rec; consequently, the present study treats delay probability and duration as scenarios rather than empirical supplier parameters. Ho et al. (2015) map risk definitions, sources and mitigation approaches across a broad literature. Their review supports the multi-source framing of supply-chain risk but does not provide a dataset-specific parameter for this study. Snyder et al. (2016) review operations-research and management-science models for supply-chain disruptions, showing the role of inventory, sourcing and facility decisions. Their review also highlights a boundary: many disruption models require structural information and outcomes not recorded in the current transactions.

The spare-parts demand stream explains why a simple average rate can be an incomplete description.## 2.2 Intermittent spare-parts demand

The spare-parts demand stream explains why a simple average rate can be an incomplete description. Wang and Syntetos (2011) connect forecasting to maintenance-driven demand generation and show that maintenance information can improve forecasting under some conditions. The current dataset contains machine and line associations but no failure, maintenance or work-order records; machine/line breadth therefore provides context only and cannot stand in for maintenance drivers. Lengu et al. (2014) empirically compare compound demand distributions and develop a distribution-based classification scheme for intermittent spare-parts demand. Their work supports demand segmentation and cautions against assuming a normal distribution. The present analysis does not fit compound distributions: its purpose is a transparent event-timing screen, and the event-count unit cannot be interpreted as physical demand quantity.

do Rego and de Mesquita (2015) conduct a large simulation study across 10,032 automotive spare-part SKUs, comparing demand recording frequencies, forecasting methods and lead-time demand distributions under inventory policies. Their design demonstrates how simulation can compare policy outcomes across heterogeneous spare-parts classes. However, their data and model include demand quantities, lead-time demand distributions and inventory-performance measures, whereas the current study has purchase-event counts and hypothetical replenishment windows only. Pennings et al. (2017) condition intermittent-demand forecasting on elapsed time since the last occurrence and benchmark forecast and inventory performance. This provides a strong rationale for retaining inter-arrival timing rather than reducing every series to an average rate. Their method nevertheless estimates incoming demand using an explicit forecasting framework and evaluates inventory outcomes; the current resampling exercise is not a competing forecasting model and does not estimate lost revenue or stock investment. Turrini and Meissner (2019) evaluate candidate demand distributions using weekly renewable-energy parts data and monthly Royal Air Force parts data. They use Kolmogorov–Smirnov goodness-of-fit tests, including a right-tail-sensitive variant, and relate distribution fit to inventory performance. Their results underscore the importance of distribution tails for inventory decisions. The current study instead uses empirical gap resampling and does not claim that its event-count process is a fitted lead-time demand distribution.

Ye et al. (2022) propose a nonparametric empirical-Bayes forecasting approach for complex demand intermittency and irregularity, evaluated on 46,272 automotive spare-part SKUs. Their results show the potential value of modelling the interaction between intermittency and irregularity, with inventory-efficiency and backorder outcomes. This supports the conceptual decision to profile frequency and timing variability jointly. The current study does not implement empirical Bayes or claim comparable forecasting performance; the data and MBA-level objective favour transparent descriptive segmentation and scenario analysis.

The B2B-Parts-Rec release (Stefano et al., 2026) supplies the empirical domain context:## 2.3 Dataset context and research gap

The B2B-Parts-Rec release (Stefano et al., 2026) supplies the empirical domain context: anonymised industrial procurement transactions with customer, item and machine/line attributes. Its record is a dataset publication, not a peer-reviewed inventory-control study. APQC's supplier on-time benchmark supplies only an external reference point for one scenario. The complement of its 81% median on-time measure (19%) is not a failure rate observed in B2B-Parts-Rec, and it is not interpreted as a supplier's probability of complete failure.

**Research gap and positioning.** Existing spare-parts studies often combine demand quantities with forecasting, lead-time distributions and inventory outcomes; disruption studies often model supplier-side risk and mitigation. B2B-Parts-Rec is rich in transaction timing and operational-use context but lacks quantities, supplier IDs, actual lead times, inventory positions and stockout outcomes. This study therefore occupies a narrower applied space: it combines customer–item purchase-event frequency, inter-arrival variability and machine/line use breadth, then uses paired empirical gap/event-count resampling to compare conditional exposure under explicitly assumed replenishment windows. Its contribution is an explainable monitoring and scenario-comparison framework, not a new forecasting algorithm, causal estimate, supplier reliability model or physical inventory policy.

# 3. Dataset and data preparation

## 3.1 Dataset source and scope

The primary source is B2B-Parts-Rec (Stefano et al., 2026), an anonymised industrial B2B procurement dataset distributed as six semicolon-separated yearly CSV files. The uploaded archive passed its ZIP integrity test. Each CSV was parsed successfully and its SHA-256 hash matched the corresponding value in the repository's committed data-quality audit.

**Table 1. Dataset audit and analytical sample**## 3.2 Data cleaning and analytical sample

**Table 1. Dataset audit and analytical sample**

| Audit measure | Result |
|---|---:|
| Source files | 6 |
| Raw order-line rows | 285,941 |
| Exact duplicates removed across nine analytical fields | 45,245 |
| Rows excluded for missing IDs or invalid request dates | 0 |
| Consolidated purchase-event keys | 221,886 |
| Distinct orders | 24,532 |
| Customers | 238 |
| Items | 21,143 |
| Shifted request-date range | 2 Jan 2024–20 Dec 2029 |

The exact-duplicate count depends on the fields compared. A diagnostic comparing all 14 source columns identifies 44,781 repeated rows. The analysis pipeline compares its nine analytical fields and identifies 45,245 exact duplicates. These are different definitions, not evidence that the archive differs from the source. The documented nine-field rule is retained.

A purchase event is defined as a unique ORDER_ID–CUSTOMER_ID–ITEM_ID combination## 3.3 Purchase-event definition

A purchase event is defined as a unique ORDER_ID–CUSTOMER_ID–ITEM_ID combination after exact-duplicate removal. Multiple source rows sharing that key are consolidated into one event. This is an event-counting convention, not a physical unit quantity. The request dates are shifted by a fixed offset for anonymisation; only elapsed intervals are interpreted, not original calendar seasonality.

The dataset has no physical order quantities, supplier identifiers, actual procurement lead times, inventory-on-hand, reorder points, stockout flags or observed supplier-failure events.## 3.4 Data availability and evidence boundaries

The dataset has no physical order quantities, supplier identifiers, actual procurement lead times, inventory-on-hand, reorder points, stockout flags or observed supplier-failure events. PRICE_EXACT is a recorded unit-price field and is used only descriptively.

![Figure 1. Distribution of observed inter-arrival gaps on a logarithmic horizontal scale.](../results/figures/01_interarrival_distribution.png)

*Note.* Intervals are calculated between distinct active request dates; the dates are shifted and are not used for calendar-seasonality claims.

# 4. Measures and methodology

## 4.1 Demand measures

**Purchase-event intensity** is the number of customer–item purchase events divided by the observed span in days and multiplied by 365. It is a descriptive event rate, not unit consumption.

**Inter-arrival gap** is the elapsed number of days between consecutive active request dates for a customer–item series. **Gap coefficient of variation (CV)** is the standard deviation of inter-arrival gaps divided by their mean. Higher CV indicates greater variation in observed timing. Series with insufficient active-date history are kept in a separate category rather than assigned a zero CV.

Frequency and irregularity are segmented using empirical tercile cut-offs: 2.172619 annualised purchase events and 0.925196 for gap CV. Machine breadth and production-line breadth are counts of distinct machines and lines associated with a customer–item series. They are use-breadth proxies, not engineering criticality scores. Median recorded unit price is descriptive only.

Spearman rank correlations assess monotonic associations## 4.2 Association analysis

Spearman rank correlations assess monotonic associations among event intensity, machine breadth, line breadth, median unit price and gap CV. Correlations are descriptive and do not establish causation.

The Monte Carlo procedure resamples an observed inter-arrival gap jointly## 4.3 Monte Carlo simulation design

The Monte Carlo procedure resamples an observed inter-arrival gap jointly with the observed number of events on the corresponding arrival date. This pairing retains same-day event counts with the sampled timing interval. Simulated demand events are counted inside a 14-day base replenishment window and, when the simulated late event occurs, an extended window. Reserve cover is tested at 0, 1, 2 and 3 demand-event equivalents.

Four scenarios are used:## 4.4 Replenishment-delay scenarios

Four scenarios are used:

| Scenario | Assumed late probability | Extra days if late |
|---|---:|---:|
| Routine window | 0% | 0 |
| Reference late receipt | 19% | 7 |
| Moderate stress | 30% | 14 |
| Severe stress | 40% | 30 |

The 19% reference is the complement of APQC's reported 81% median on-time supplier-order measure across 2,205 companies (APQC, n.d.). It is an external scenario anchor, not an estimate of this dataset's supplier reliability. Sensitivity analysis varies late probability across 10%, 19% and 30%, and additional delay across 7, 14 and 30 days.

The simulation uses 60 eligible customer–item series## 4.5 Simulation panel and uncertainty

The simulation uses 60 eligible customer–item series with at least five active request dates, sampled approximately equally across four estimable frequency/irregularity profiles, and 1,000 replications per selected series. Each overall scenario/reserve cell therefore contains 60,000 simulation rows. The panel is balanced across profiles and is not population weighted. Wilson intervals quantify Monte Carlo uncertainty conditional on the simulation design.

![Figure 2. Customer–item purchase-event frequency and inter-arrival irregularity.](../results/figures/02_frequency_irregularity_matrix.png)

*Note.* Marker size represents machine breadth; colour represents observed production-line breadth. These are descriptive use-context proxies.

# 5. Empirical results

## 5.1 Demand profile results

The profile table contains 34,664 customer–item series. The higher-frequency / more-irregular group contains 3,650 series, averages 5.39 events per 365 days, has median gap CV 1.19, and mean machine and line breadth of 7.30 and 6.41. The higher-frequency / more-regular group contains 3,039 series, averages 7.01 events per 365 days, has median gap CV 0.71, and mean machine and line breadth of 3.56 and 3.34.

The higher-frequency / insufficient-gap-history group contains 4,757 series and has a mean annualised event intensity of 39.73. This high average should not be interpreted as a stable high-frequency pattern: many series have too few active dates to estimate interval variability, and short observed spans can produce large annualised rates. It is excluded from the Monte Carlo eligibility panel.

The lower-frequency / more-irregular group contains 3,532 series, averages 1.39 events per 365 days and has median gap CV 1.14. The lower-frequency / more-regular group contains 11,543 series, averages 1.26 events per 365 days and has median gap CV 0.50. The lower-frequency / insufficient-history group contains 8,143 series.

**Table 2. Spearman rank associations across customer–item series**## 5.2 Association results

**Table 2. Spearman rank associations across customer–item series**

| Association | Spearman ρ | p-value | Interpretation |
|---|---:|---:|---|
| Event intensity – machine breadth | .292 | < .001 | Modest positive association |
| Event intensity – line breadth | .142 | < .001 | Weak positive association |
| Event intensity – median unit price | .006 | .251 | No statistically supported monotonic association |
| Gap CV – machine breadth | .451 | < .001 | Moderate positive association |

These associations do not show that broader machine use causes more frequent or irregular demand. They also do not validate machine breadth as engineering criticality.

![Figure 3. Fifteen highest-frequency item groups, displayed using anonymised rank labels.](../results/figures/03_top_item_events.png)

*Note.* The chart suppresses item identifiers; it ranks item groups by distinct purchase-event count.

# 6. Monte Carlo results

## 6.1 Overall reserve-coverage results

The estimated probability of at least one uncovered demand event decreases as event-equivalent reserve increases. Under the reference scenario, the probability is 14.88% with no reserve, 4.54% with one event-equivalent, 1.22% with two and 0.55% with three. Under severe stress, the corresponding estimates are 18.68%, 6.52%, 2.47% and 1.27%.

**Table 3. Simulated probability of at least one uncovered demand event by scenario and reserve**

| Scenario | 0 reserve | 1 event | 2 events | 3 events |
|---|---:|---:|---:|---:|
| Routine | 14.07% | 4.19% | 1.10% | 0.48% |
| Reference | 14.88% | 4.54% | 1.22% | 0.55% |
| Moderate stress | 16.06% | 5.23% | 1.55% | 0.74% |
| Severe stress | 18.68% | 6.52% | 2.47% | 1.27% |

**Table 4. Wilson 95% intervals for selected scenario/reserve comparisons**## 6.2 Monte Carlo uncertainty

**Table 4. Wilson 95% intervals for selected scenario/reserve comparisons**

| Scenario | Reserve event-equivalents | Estimated probability | Wilson 95% interval |
|---|---:|---:|---:|
| Reference | 0 | 14.88% | 14.60%–15.17% |
| Reference | 1 | 4.54% | 4.38%–4.71% |
| Reference | 2 | 1.22% | 1.13%–1.31% |
| Reference | 3 | 0.55% | 0.49%–0.61% |
| Severe stress | 0 | 18.68% | 18.37%–19.00% |
| Severe stress | 1 | 6.52% | 6.32%–6.72% |
| Severe stress | 2 | 2.47% | 2.35%–2.59% |
| Severe stress | 3 | 1.27% | 1.19%–1.37% |

The Wilson intervals quantify Monte Carlo variation conditional on the selected 60-series panel and the model assumptions. They do not account for uncertainty from selecting a different panel or for misspecification of the assumed delay scenarios.

![Figure 4. Simulated probability of uncovered demand events by scenario and reserve cover.]## 6.3 Sensitivity and reserve trade-offs

![Figure 4. Simulated probability of uncovered demand events by scenario and reserve cover.](../results/figures/04_reserve_coverage_tradeoff.png)

![Figure 5. Sensitivity of one-event-equivalent reserve exposure to late probability and additional delay assumptions.](../results/figures/05_disruption_sensitivity.png)

![Figure 6. Reserve protection by demand profile under the reference scenario.](../results/figures/06_profile_reserve_comparison.png)

Profile-level outputs show higher simulated exposure## 6.4 Results by demand profile

Profile-level outputs show higher simulated exposure for higher-frequency / more-irregular series. In the reference scenario, this profile has a 29.57% probability of at least one uncovered event with no reserve and 13.17% with one event-equivalent reserve. Higher-frequency / more-regular series show 12.71% and 2.25%, respectively. Lower-frequency / more-irregular series show 14.15% and 2.22%; lower-frequency / more-regular series show 3.11% and 0.53%.

Sensitivity analysis with one event-equivalent reserve ranges from 4.49% under a 10% late probability and seven additional days to 6.07% under a 30% late probability and 30 additional days. These values are conditional scenario results, not estimates of actual supplier performance.

# 7. Discussion and managerial implications

## 7.1 Interpretation of the findings

First, purchase-event frequency and timing irregularity should be reviewed separately. A high-frequency series can still have irregular timing, and the combination of higher frequency and irregular timing has the highest simulated exposure in the selected panel. A policy based only on average event frequency could overlook this distinction.

Second, machine and production-line breadth add operational context.## 7.2 Operational reach and prioritisation

Second, machine and production-line breadth add operational context. The positive associations with event intensity and gap CV suggest that some items are observed across more machines or lines, but breadth is not proof of criticality. Maintenance and engineering teams must assess failure consequences and equipment dependencies before assigning priority.

Third, event-equivalent reserve scenarios can help compare relative exposure,## 7.3 Use of reserve scenarios in decisions

Third, event-equivalent reserve scenarios can help compare relative exposure, but they cannot be converted into physical stock quantities. That conversion requires quantities, bills of material, consumption, lead-time observations, service targets and carrying/shortage costs. The practical use is screening and scenario discussion, not automatic reorder-point setting.

# 8. Limitations

# 8.1 Study limitations

The data contains no physical quantities, supplier IDs, actual lead times, inventory positions, maintenance failures or stockout outcomes. Purchase-event frequency is not physical consumption; reserve event-equivalents are not stock units; simulated uncovered events are not actual stockouts. Late probabilities and delay durations are assumptions. APQC's benchmark is cross-company context, not dataset-specific calibration. Request dates are shifted, so calendar seasonality is not inferred. Machine and line breadth are use-reach proxies, not engineering criticality. Median unit price cannot support spend or shortage-cost estimates without quantities. The balanced 60-series panel is not population weighted. Monte Carlo confidence intervals quantify simulation uncertainty conditional on the model, not all data and scenario uncertainty.

# 9. Conclusion

# 9.1 Conclusion

This study combines purchase-event timing analysis with Monte Carlo resampling to examine replenishment-delay exposure for industrial spare-parts demand. The 285,941 source rows yield 221,886 consolidated purchase-event keys after the documented duplicate rule. Frequency and timing regularity differ across customer–item combinations, and event intensity is positively associated with machine and line breadth. The simulation identifies higher-frequency / more-irregular series as the most exposed profile in the balanced panel. Under the reference scenario, one event-equivalent reserve reduces the estimated probability of any uncovered event from 14.88% to 4.54%; under severe stress, it reduces the estimate from 18.68% to 6.52%.

The results support a transparent monitoring framework, not a physical inventory recommendation. Future work should combine transaction records with quantities, supplier receipt dates, inventory balances and maintenance outcomes to test whether simulated event exposure corresponds to actual shortages and service performance.

# References

APQC. (n.d.). *Percentage of supplier orders received by original request date (on time).* https://www.apqc.org/resources/benchmarking/open-standards-benchmarking/measures/percentage-supplier-orders-received

do Rego, J. R., & de Mesquita, M. A. (2015). Demand forecasting and inventory control: A simulation study on automotive spare parts. *International Journal of Production Economics, 161*, 1–16. https://doi.org/10.1016/j.ijpe.2014.11.009

Ho, W., Zheng, T., Yildiz, H., & Talluri, S. (2015). Supply chain risk management: A literature review. *International Journal of Production Research, 53*(16), 5031–5069. https://doi.org/10.1080/00207543.2015.1030467

Lengu, D., Syntetos, A. A., & Babai, M. Z. (2014). Spare parts management: Linking distributional assumptions to demand classification. *European Journal of Operational Research, 235*(3), 624–635. https://doi.org/10.1016/j.ejor.2013.12.043

Pennings, C. L. P., van Dalen, J., & van der Laan, E. A. (2017). Exploiting elapsed time for managing intermittent demand for spare parts. *European Journal of Operational Research, 258*(3), 958–969. https://doi.org/10.1016/j.ejor.2016.09.017

Snyder, L. V., Atan, Z., Peng, P., Rong, Y., Schmitt, A. J., & Sinsoysal, B. (2016). OR/MS models for supply chain disruptions: A review. *IIE Transactions, 48*(2), 89–109. https://doi.org/10.1080/0740817X.2015.1067735

Stefano, F., Zanichelli, F., & Jannach, D. (2026). *B2B-Parts-Rec* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.19492687

Tang, C. S. (2006). Perspectives in supply chain risk management. *International Journal of Production Economics, 103*(2), 451–488. https://doi.org/10.1016/j.ijpe.2005.12.006

Tomlin, B. (2006). On the value of mitigation and contingency strategies for managing supply chain disruption risks. *Management Science, 52*(5), 639–657. https://doi.org/10.1287/mnsc.1060.0515

Turrini, L., & Meissner, J. (2019). Spare parts inventory management: New evidence from distribution fitting. *European Journal of Operational Research, 273*(1), 118–130. https://doi.org/10.1016/j.ejor.2017.09.039

Wang, W., & Syntetos, A. A. (2011). Spare parts demand: Linking forecasting to equipment maintenance. *Transportation Research Part E: Logistics and Transportation Review, 47*(6), 1194–1209. https://doi.org/10.1016/j.tre.2011.04.008

Ye, Y., Lu, Y., Robinson, P., & Narayanan, A. (2022). An empirical Bayes approach to incorporating demand intermittency and irregularity into inventory control. *European Journal of Operational Research, 303*(1), 255–272. https://doi.org/10.1016/j.ejor.2022.02.033

# Appendix A. Core definitions

- Annualised event intensity = purchase-event count / observed span in days × 365.
- Inter-arrival gap = elapsed days between consecutive active request dates.
- Gap CV = standard deviation of inter-arrival gaps / mean inter-arrival gap.
- Uncovered demand events = max(simulated demand events in the replenishment window − reserve event-equivalents, 0).
- Probability of any uncovered event = replications with at least one uncovered event / total replications.

# Appendix B. Viva preparation

1. **Why this dataset?** It is industrial procurement data with customer, item and machine/line context; unlike retail data, it has a closer domain fit. It still lacks quantities, lead times and stockout outcomes.
2. **What is a purchase event?** One unique order–customer–item key after exact-duplicate removal; it is not a physical unit.
3. **Why customer–item level?** The same item can have different demand timing across customers.
4. **Why gap CV?** It describes relative variability in elapsed time between active request dates; insufficient histories are not assigned a zero CV.
5. **Why Spearman?** It tests monotonic rank association without requiring a linear relationship; it does not establish causation.
6. **Why the 19% scenario?** It is the complement of APQC's 81% median on-time benchmark across 2,205 companies, used only as a scenario anchor.
7. **Why Monte Carlo?** It resamples observed demand timing and paired arrival-date event counts inside hypothetical replenishment windows.
8. **What does one reserve event-equivalent mean?** A model buffer equal to one purchase event, not one physical part.
9. **What is the main result?** Reference scenario: 14.88% with no reserve versus 4.54% with one event-equivalent; severe stress: 18.68% versus 6.52%.
10. **What is the managerial implication?** Review frequency and timing irregularity together; use machine/line breadth as context and validate criticality with engineering.
11. **What are the key limitations?** No quantities, supplier IDs, actual lead times, inventory positions, maintenance failures or stockout labels; scenarios are assumptions and the panel is balanced, not population weighted.
12. **What would improve the study?** Join transactions to quantities, supplier receipt dates, inventory balances and maintenance/stockout outcomes, then validate physical service and cost effects.


# Appendix C. Figure and table register

- **Table 1:** Dataset audit and analytical sample.
- **Table 2:** Spearman rank associations across customer–item series.
- **Table 3:** Simulated probability of at least one uncovered demand event by scenario and reserve.
- **Table 4:** Wilson 95% intervals for selected scenario/reserve comparisons.
- **Figures 1–6:** Inter-arrival distribution; frequency–irregularity matrix; ranked anonymised item groups; scenario/reserve trade-off; disruption sensitivity; profile-level reserve comparison.
