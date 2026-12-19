# Part C Findings and Recommendation

All numbers come from `outputs/part_c_results.txt`, `outputs/part_c_regression.csv` and `outputs/part_c_residual_by_cluster.csv`.

## (a) Three fixes in priority order

| Priority | Fix | Estimated minutes saved (4 weeks) | Addresses |
|---|---|---|---|
| 1 | `evening_peak_capacity` | 7017.7456 | Andheri \| Evening (8.2627 % on time), Koramangala \| Evening (30.5785 %), Evening band (54.2256 %) |
| 2 | `shorter_radius_0_5km` | 9028.5037 | All clusters; delivery distance |
| 3 | `fruits_veg_picking` | 2960.5123 | Fruits & Vegetables (62.8239 % on time) |

The pure minutes-saved ranking is: `shorter_radius_0_5km` (9028.5037), `evening_peak_capacity` (7017.7456), `fruits_veg_picking` (2960.5123). **My recommended priority differs:** I put evening-peak capacity first. A 0.5 km shorter radius would need dark-store relocation or new stores, which is slow and costly, and its minutes are spread thinly over all 8734 orders, so few orders actually cross the 10-minute line. Evening capacity targets the two cells that are far below the rest (Part B), and the model's average evening coefficient (2.5454 min) understates how bad Andheri and Koramangala evenings are. Fruits & vegetables is last on minutes (2960.5123) but is a cheap process fix.

## (b) Full model versus final model

In the full model the riders coefficient is +0.2662, the wrong sign (more riders per open order should not slow delivery). This happens because `corr_riders_evening_peak = −0.9607`: riders per open order and the evening-peak flag carry almost the same information (multicollinearity), so the coefficients are unreliable. Dropping riders costs almost nothing in fit (R² 0.6792 full versus 0.6790 final) and gives a clean model with sensible, lever-based coefficients: items 0.3472, distance 2.0674, evening peak 2.5454 and fruits & vegetables 1.5656 minutes. `corr_items_distance = −0.0158`, so those two do not double count.

## (c) What the model misses

Only Andheri is flagged (`clusters_flagged_residual_gt_0_5 = Andheri`), with a mean residual of 0.9345 minutes, so the model underpredicts Andheri's delivery time. Something specific to Andheri is missing from the model, a lurking variable such as an evening queue that grows over the four weeks. R² is 0.6790, so about one third of the variation in delivery time is unexplained, and a single evening coefficient applies the same effect to every cluster. Koramangala (0.3145) is below the 0.5 threshold but also positive.

## (d) Testing the first fix with an A/B experiment

Randomise evening-peak shifts (a store-evening is the unit): for each of the Andheri and Koramangala stores, randomly assign evenings to **test** (extra riders added) or **control** (current staffing) for four weeks. The metric is the evening on-time rate (`delivery_min <= 10`). H0: the on-time rate in test evenings is no higher than in control evenings. H1: it is higher. Alpha = 0.05, one-tailed. Caveat: the regression coefficient is a correlation, not proof of cause, so the minutes saved are an estimate, and the experiment may find a smaller effect if the true cause of the evening delay is something other than rider count (cause unknown).
