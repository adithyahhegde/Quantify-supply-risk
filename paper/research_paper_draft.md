# Quantifying Replenishment Disruption Risk for Industrial Spare Parts
## An Empirical Monte Carlo Study Using B2B Procurement Transactions

**Working manuscript draft — 20 December 2026**  
**Author:** Adithya H Hegde  
**Programme:** MBA, Supply Chain Analytics | PES University, Bengaluru

> Draft status: This is a working manuscript based on the repository's validated empirical outputs. It is not represented as a final submission until the university's formatting, length and supervisor requirements have been checked.

## Abstract

Industrial spare-parts demand is heterogeneous: customer–item combinations differ in purchase-event frequency, request-timing regularity and observed use across machines and production lines. This study examines how these demand patterns interact with uncertain replenishment windows using B2B-Parts-Rec, an anonymised industrial procurement dataset. Six annual files contain 285,941 source order-line records from 238 customers and 21,143 items. After exact-duplicate removal under the study's nine-field analytical rule, 221,886 customer–item–order purchase-event keys remain. Demand is measured as purchase events rather than physical units. Inter-arrival gaps between active request dates describe timing regularity, and customer–item series are segmented using empirical frequency and gap-variability cut-offs. Spearman analysis finds a modest positive association between annualised event intensity and machine breadth (ρ = .292), a weaker association with production-line breadth (ρ = .142), and no statistically supported association with median recorded unit price (ρ = .006, p = .251). A Monte Carlo experiment resamples observed inter-arrival gaps jointly with arrival-date event counts for a balanced panel of 60 eligible customer–item series. Under the reference scenario (19% assumed late-replenishment probability and seven additional days if late), the simulated probability of at least one uncovered demand event declines from 14.88% with no reserve to 4.54% with one demand-event-equivalent reserve. Under severe stress (40% and 30 additional days), the corresponding values are 18.68% and 6.52%. These are conditional simulation outputs, not observed stockout probabilities or physical service levels. The study offers an interpretable framework for prioritising monitoring by purchase-event frequency, timing irregularity and operational-use breadth while making the limits of transaction-only evidence explicit.

**Keywords:** spare parts; supply-chain disruption; purchase-event demand; inter-arrival gaps; Monte Carlo simulation; replenishment risk; demand irregularity.

## 1. Introduction

Industrial spare parts create a distinctive inventory-planning problem. A part may be requested frequently by one customer, intermittently by another, or across several machines and production lines. The same replenishment delay can therefore coincide with very different levels of demand activity. Aggregate averages can conceal this heterogeneity, particularly when demand is intermittent and unevenly spaced.

Supply-chain disruption research emphasises mitigation and contingency decisions under uncertainty (Tang, 2006; Tomlin, 2006; Snyder et al., 2016). Spare-parts research separately demonstrates that demand is often intermittent and that timing information can matter for forecasting and inventory decisions (Wang & Syntetos, 2011; Pennings et al., 2017; Ye et al., 2022). However, transaction datasets do not always contain inventory balances, physical quantities, supplier lead times or stockout outcomes needed to estimate conventional service-level or shortage-cost measures.

This study connects these research streams through a bounded empirical exercise. It describes purchase-event frequency and inter-arrival variability for customer–item combinations in B2B-Parts-Rec, then uses Monte Carlo resampling to test how many purchase events may occur within assumed replenishment windows when late-replenishment scenarios extend the window. Reserve cover is compared in demand-event equivalents rather than physical units.

The contribution is not a new forecasting algorithm or a causal estimate of supplier reliability. It is an explainable decision framework combining observed event frequency, interval irregularity and machine/line use breadth, then testing reserve-event protection under transparent assumptions. The central research question is: **How does historical purchase-event demand at customer–item level, combined with uncertain replenishment delays, affect simulated uncovered demand-event exposure?**

## 2. Literature Review

Supply-chain risk management considers both the probability and consequences of disruptive events and the mitigation or contingency strategies available to firms. Tang (2006) reviews quantitative risk-management models and mitigation strategies, while Tomlin (2006) analyses the value of mitigation and contingency strategies under disruption. Snyder et al. (2016) review operations-research and management-science work on supply-chain disruptions, including inventory and sourcing decisions. These studies motivate evaluating protection policies under uncertainty, but their disruption assumptions cannot be interpreted as measured supplier reliability in the present dataset.

A second stream focuses on spare-parts demand. Wang and Syntetos (2011) connect spare-parts demand forecasting to equipment-maintenance drivers, highlighting why demand can be intermittent and context-dependent. Lengu et al. (2014) examine distributional assumptions and demand classification for spare parts. do Rego and de Mesquita (2015) use simulation to compare forecasting and inventory policies across a large automotive spare-parts portfolio. Pennings et al. (2017) show the relevance of elapsed time since the last demand event for intermittent spare-parts forecasting. Turrini and Meissner (2019) study demand-distribution fitting in spare-parts settings, and Ye et al. (2022) examine inventory control where intermittency and irregularity interact.

The two streams suggest that demand timing and disruption protection should be considered together. Yet inventory studies generally use quantities, maintenance data or inventory-performance outcomes not available in B2B-Parts-Rec. The present study therefore avoids reproducing those performance measures. It treats each observed transaction as a purchase event, uses inter-arrival gaps as a timing descriptor, and estimates conditional event exposure in hypothetical replenishment windows.

Stefano et al. (2026) publish B2B-Parts-Rec as an anonymised industrial procurement dataset. It is a data publication rather than a peer-reviewed journal article. Its value here is domain fit: industrial B2B spare-parts procurement rather than retail sales or general e-commerce. The novelty claim is deliberately modest: a transparent application of empirical purchase-event timing to industrial procurement, with observed data separated from scenario assumptions.

## 3. Dataset and Data Preparation

The analysis uses six annual CSV files (2024–2029) from B2B-Parts-Rec (Stefano et al., 2026; https://doi.org/10.5281/zenodo.19492687). Each file is semicolon-delimited and contains 14 fields, including order, customer, request date, item, project, production line, machine, product model, location, recorded price and descriptive fields. The uploaded archive passed its ZIP integrity test. The SHA-256 hashes of all six extracted CSVs match the hashes in the repository's committed data-quality audit.

The six files contain 285,941 source rows. The reproducible pipeline removes 45,245 exact duplicate rows across its nine analytical fields and excludes no rows for missing customer, item, order identifiers or invalid request dates. The resulting analysis contains 221,886 unique ORDER_ID–CUSTOMER_ID–ITEM_ID purchase-event keys, 24,532 distinct orders, 238 customers and 21,143 items. The date field parses across all six files from 2 January 2024 to 20 December 2029; source documentation indicates that dates are shifted by a fixed offset for anonymisation. Accordingly, only relative intervals are interpreted.

A preliminary duplicate diagnostic that compares all 14 source columns returns 44,781 repeated rows, not 45,245. This is not a mismatch in the source files: the counts use different column sets. The reported empirical analysis follows the nine-field duplicate rule implemented in the reproducible pipeline. The event key consolidates records sharing order, customer and item after exact duplicate removal. It is a transaction-event definition, not a physical unit quantity.

The unit of analysis for demand profiling is the customer–item series. Active request dates are distinct dates on which a customer requests an item. Inter-arrival gaps are elapsed days between consecutive active request dates. The dataset contains no physical order quantities, supplier identifiers, actual procurement lead times, inventory-on-hand, reorder points or observed stockout/failure flags. PRICE_EXACT is retained only as a descriptive recorded unit-price field.

## 4. Measures and Methodology

Annualised purchase-event intensity is calculated as the number of customer–item purchase events divided by the observed span in days and multiplied by 365. Inter-arrival irregularity is measured using the coefficient of variation (CV), defined as the standard deviation of inter-arrival gaps divided by their mean. A higher CV indicates greater variation in observed intervals. Series with insufficient active request dates to estimate variability are retained as a separate category rather than assigned a zero CV.

Frequency and irregularity are segmented using empirical tercile cut-offs. The higher-frequency cut-off is 2.172619 purchase events per 365 observed days; the more-irregular cut-off is a gap CV of 0.925196. The segmentation creates six descriptive groups: higher/lower frequency crossed with more regular/more irregular timing, plus insufficient-gap-history categories.

Machine breadth and production-line breadth are counts of distinct machines and lines associated with a customer–item series. These measures describe observed use reach; they are not engineering criticality scores. Median recorded unit price is used as a descriptive variable only. No spend, order value, price-weighted exposure or financial loss is calculated because physical quantities are unavailable.

Spearman rank correlations examine monotonic associations between event intensity, machine breadth, line breadth, median recorded unit price and gap CV. Statistical significance is not interpreted as causality, and effect magnitude is considered alongside p-values.

The Monte Carlo simulation uses empirical inter-arrival gaps. For each simulated arrival, the selected observed gap is paired with the observed event count on the corresponding arrival date. This pairing retains the relationship between arrival timing and same-day event volume. Simulated event counts are compared with reserve cover of zero, one, two or three demand-event equivalents. The base replenishment window is 14 days.

Four scenarios are applied: routine (0% late probability, no additional delay); reference late receipt (19%, seven additional days if late); moderate stress (30%, 14 additional days); and severe stress (40%, 30 additional days). The 19% reference is the complement of APQC's reported 81% median on-time benchmark across 2,205 companies. It is used only as a cross-company scenario anchor, not as a measured probability for this dataset. Sensitivity tests vary late probability across 10%, 19% and 30%, and additional delay across 7, 14 and 30 days.

The simulation selects 60 eligible customer–item series with at least five active request dates, sampled approximately equally across the four estimable frequency/irregularity profiles. It runs 1,000 replications per selected series. Thus, each scenario/reserve comparison contains 60,000 simulation rows. The aggregate is a balanced sample-panel comparison, not a population-weighted estimate across all customer–item series. Wilson intervals quantify Monte Carlo uncertainty in the estimated probability of at least one uncovered event.

## 5. Empirical Results

The descriptive profile contains 34,664 customer–item series. Higher-frequency / more-irregular series comprise 3,650 combinations and have an average annualised event intensity of 5.39, median gap CV of 1.19, mean machine breadth of 7.30 and mean line breadth of 6.41. Higher-frequency / more-regular series comprise 3,039 combinations, average 7.01 events per 365 days, have median gap CV 0.71, and mean machine and line breadth of 3.56 and 3.34 respectively. The higher-frequency / insufficient-gap-history group contains 4,757 series; its mean annualised event intensity is 39.73, but its gap irregularity cannot be estimated from adequate active-date history.

Lower-frequency / more-irregular series comprise 3,532 combinations and average 1.39 events per 365 days, with median gap CV 1.14, mean machine breadth 2.69 and mean line breadth 2.66. Lower-frequency / more-regular series comprise 11,543 combinations, average 1.26 events per 365 days, median gap CV 0.50, mean machine breadth 1.90 and mean line breadth 2.46. The lower-frequency / insufficient-gap-history group contains 8,143 combinations. These profile summaries show that high frequency does not automatically imply regular timing, and that use breadth varies across profiles.

Spearman results show a positive association between annualised event intensity and machine breadth (ρ = .292, n = 34,664, p < .001) and a weaker positive association with line breadth (ρ = .142, n = 34,664, p < .001). Event intensity has effectively no monotonic association with median recorded unit price (ρ = .006, n = 34,664, p = .251). Gap CV is positively associated with machine breadth (ρ = .451, n = 21,764, p < .001). The p-values for the first, second and fourth tests are reported as zero by software due to numerical underflow; they should be read as p < .001, not literally zero. These are descriptive correlations and do not imply that broader use causes higher demand or irregularity.

## 6. Monte Carlo Results

In the balanced 60-series panel, the reference late-replenishment scenario produces a 14.88% estimated probability of at least one uncovered demand event with no reserve. With one event-equivalent reserve, the estimate falls to 4.54%; with two and three event-equivalents, it falls to 1.22% and 0.55%. The corresponding 95% Wilson interval is 14.60%–15.17% for zero reserve and 4.38%–4.71% for one event-equivalent reserve.

Under moderate stress, the probability declines from 16.06% with no reserve to 5.23% with one, 1.55% with two and 0.74% with three event-equivalents. Under severe stress, the corresponding values are 18.68%, 6.52%, 2.47% and 1.27%. Under the routine window, the values are 14.07%, 4.19%, 1.10% and 0.48%. These estimates are conditional on the simulation assumptions and the balanced sample panel.

Profile-level results show that higher-frequency / more-irregular series have the highest simulated exposure. In the reference scenario, the probability of at least one uncovered event for this profile is 29.57% with no reserve and 13.17% with one event-equivalent reserve. Under severe stress, it is 36.64% with no reserve and 18.53% with one event-equivalent reserve. Higher-frequency / more-regular series show 12.71% and 2.25% respectively under the reference scenario. Lower-frequency / more-irregular series show 14.15% and 2.22%, while lower-frequency / more-regular series show 3.11% and 0.53%. The pattern suggests that the combination of high event frequency and irregular timing is the most exposed profile in this simulation panel.

Sensitivity analysis with one event-equivalent reserve produces probabilities from 4.49% (10% late probability, seven additional days) to 6.07% (30% late probability, 30 additional days). Within the 19% late probability row, the estimate rises from 4.64% with seven additional days to 5.45% with 30 additional days. The sensitivity results move in the expected direction as the assumed delay probability and duration increase. They remain scenario outputs rather than estimates of actual supplier performance.

## 7. Discussion and Managerial Implications

Three implications follow from the results. First, event frequency and timing regularity should be considered separately. Higher-frequency / more-irregular series have materially higher simulated exposure than higher-frequency / more-regular series. A replenishment policy based only on average event frequency may therefore overlook demand clustering.

Second, machine and production-line breadth can add operational context to purchase-event profiles. The positive correlations between event intensity and breadth are not large enough to justify treating breadth as a substitute for engineering criticality, but they suggest that items observed across more machines or lines may merit closer cross-functional review. Maintenance and engineering teams would need to validate the operational consequences before assigning criticality.

Third, the simulation indicates that event-equivalent reserve protection can reduce conditional uncovered-event exposure, particularly for the higher-frequency / more-irregular profile. The model does not tell a planner how many physical units to hold. Converting event-equivalent protection into stock quantities requires order quantities, bills of material, maintenance consumption, replenishment lead times, service targets and carrying/shortage costs. The appropriate practical use is prioritisation and scenario discussion, not automatic inventory parameter setting.

A sensible workflow is to screen customer–item series by event frequency and gap CV, review machine/line breadth with operations, and then apply the scenario tool to compare the effect of additional event-equivalent protection. High-frequency / irregular profiles are candidates for deeper review; lower-frequency / regular profiles may require less immediate attention in this model. This is a screening rule, not a definitive ranking of engineering importance.

## 8. Limitations

The study is limited by the information recorded in the transaction data. It has no physical quantities, supplier IDs, actual lead times, inventory positions, reorder points, maintenance failures or stockout outcomes. Therefore, purchase-event frequency is not physical consumption, reserve event-equivalents are not stock units, and simulated uncovered events are not actual stockouts. The late-replenishment probabilities and additional-delay durations are assumptions. The APQC reference is a cross-company benchmark, not dataset-specific calibration.

The dates are shifted for anonymisation; the study does not infer original calendar seasonality. Machine and line breadth are proxies for observed use reach, not verified criticality. Median unit price is descriptive and cannot be used to estimate financial exposure without quantities and cost definitions. The simulation uses a balanced panel of 60 eligible series and is not population weighted. The Monte Carlo confidence intervals quantify simulation uncertainty conditional on the design; they do not address all data, model or scenario uncertainty. Finally, the analysis is descriptive and does not establish causal relationships.

## 9. Conclusion

This study applies purchase-event timing analysis and Monte Carlo resampling to industrial B2B spare-parts transactions. The dataset contains 285,941 source rows and yields 221,886 consolidated purchase-event keys after the documented duplicate rule. Frequency and timing irregularity differ across customer–item combinations, and broader machine use is positively associated with event intensity and gap CV. The simulation identifies higher-frequency / more-irregular series as the most exposed profile in the balanced panel. Under the reference scenario, one event-equivalent reserve reduces the estimated probability of at least one uncovered event from 14.88% to 4.54%; under severe stress it reduces the estimate from 18.68% to 6.52%.

The results support a transparent approach to monitoring demand profiles and comparing reserve scenarios. They do not establish actual stockout probabilities, physical inventory requirements, supplier failure rates or financial savings. Future research should combine transaction events with quantities, supplier lead times, inventory balances and maintenance outcomes to test whether the simulated exposure aligns with operational shortages and service performance.

## 10. References

- APQC. (n.d.). Percentage of supplier orders received by original request date (on time). https://www.apqc.org/resources/benchmarking/open-standards-benchmarking/measures/percentage-supplier-orders-received
- do Rego, J. R., & de Mesquita, M. A. (2015). Demand forecasting and inventory control: A simulation study on automotive spare parts. *International Journal of Production Economics, 161*, 1–16. https://doi.org/10.1016/j.ijpe.2014.11.009
- Ho, W., Zheng, T., Yildiz, H., & Talluri, S. (2015). Supply chain risk management: A literature review. *International Journal of Production Research, 53*(16), 5031–5069. https://doi.org/10.1080/00207543.2015.1030467
- Lengu, D., Syntetos, A. A., & Babai, M. Z. (2014). Spare parts management: Linking distributional assumptions to demand classification. *European Journal of Operational Research, 235*(3), 624–635. https://doi.org/10.1016/j.ejor.2013.12.043
- Pennings, C. L. P., van Dalen, J., & van der Laan, E. A. (2017). Exploiting elapsed time for managing intermittent demand for spare parts. *European Journal of Operational Research, 258*(3), 958–969. https://doi.org/10.1016/j.ejor.2016.09.017
- Snyder, L. V., Atan, Z., Peng, P., Rong, Y., Schmitt, A. J., & Sinsoysal, B. (2016). OR/MS models for supply chain disruptions: A review. *IIE Transactions, 48*(2), 89–109. https://doi.org/10.1080/0740817X.2015.1067735
- Stefano, F., Zanichelli, F., & Jannach, D. (2026). *B2B-Parts-Rec* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.19492687
- Tang, C. S. (2006). Perspectives in supply chain risk management. *International Journal of Production Economics, 103*(2), 451–488. https://doi.org/10.1016/j.ijpe.2005.12.006
- Tomlin, B. (2006). On the value of mitigation and contingency strategies for managing supply chain disruption risks. *Management Science, 52*(5), 639–657. https://doi.org/10.1287/mnsc.1060.0515
- Turrini, L., & Meissner, J. (2019). Spare parts inventory management: New evidence from distribution fitting. *European Journal of Operational Research, 273*(1), 118–130. https://doi.org/10.1016/j.ejor.2017.09.039
- Wang, W., & Syntetos, A. A. (2011). Spare parts demand: Linking forecasting to equipment maintenance. *Transportation Research Part E: Logistics and Transportation Review, 47*(6), 1194–1209. https://doi.org/10.1016/j.tre.2011.04.008
- Ye, Y., Lu, Y., Robinson, P., & Narayanan, A. (2022). An empirical Bayes approach to incorporating demand intermittency and irregularity into inventory control. *European Journal of Operational Research, 303*(1), 255–272. https://doi.org/10.1016/j.ejor.2022.02.033

## Appendix A. Core model definitions

- Annualised event intensity = purchase-event count / observed span in days × 365.
- Inter-arrival gap = elapsed days between consecutive active request dates for a customer–item series.
- Gap CV = standard deviation of inter-arrival gaps / mean inter-arrival gap.
- Uncovered demand events = max(simulated demand events in the replenishment window − reserve event-equivalents, 0).
- Probability of any uncovered event = simulation replications with at least one uncovered event / total replications.

## Appendix B. Interpretation checklist

1. Say “purchase event”, not “unit consumed”.
2. Say “demand-event-equivalent reserve”, not “physical stock”.
3. Say “simulated uncovered demand-event exposure”, not “observed stockout probability”.
4. Treat the APQC 19% as an external scenario anchor, not a dataset-specific supplier failure probability.
5. Treat machine/line breadth as a use-reach proxy, not engineering criticality.
6. Treat PRICE_EXACT as descriptive median unit-price context only; do not infer spend or shortage cost.

## Appendix C. Reproducibility

The analysis code is in `src/run_analysis.py`. The committed outputs are in `results/tables/`, `results/figures/`, `results/data_quality_audit.json`, and `results/simulation_assumptions.json`. The GitHub Actions workflow is `.github/workflows/empirical-analysis.yml`. Raw transaction rows and customer/item identifiers should remain outside the public repository.
