# KPI Tree — Blinkit Delivery SLA

All values come from `outputs/part_a_results.txt` (clean rows = 8734, four weeks, 5 Oct – 1 Nov 2026).
SLA rule: an order is on time when `delivery_min <= 10`.

## North Star

| Metric | Formula / column | Value | Owner |
|---|---|---|---|
| **On-time delivery rate** | `on_time_pct` = mean(`on_time`) × 100 | **77.9025 %** | Regional Operations Director |

## Influencing metrics (levers operations can move)

| Metric | Formula / column | Value | How it moves the North Star | Owner |
|---|---|---|---|---|
| Evening-peak order share | `evening_peak_orders / rows_clean` = 2757 / 8734 | 0.3157 (31.57 %) | Evening orders (19:00–22:59) have fewer riders per order and more queueing, so a larger share of orders in this window pulls on-time down. | Rider Fleet / Supply Planning Lead |
| Fruits & vegetables order share | `fruits_veg_orders / rows_clean` = 1891 / 8734 | 0.2165 (21.65 %) | These orders take longer to pick, so a higher share pushes more orders past 10 minutes. | Dark-Store Operations Manager |
| Mean delivery time | `mean_delivery_min` | 8.7362 min | The lower the mean, the more orders fall at or under the 10-minute line. | Dark-Store Operations Manager |
| Daily order volume | `rows_clean / distinct_order_dates` = 8734 / 28 | 311.9286 orders/day | Higher volume without added capacity lengthens queues and lowers on-time. | Demand & Capacity Planning Lead |

## Guardrails (must not be harmed while pushing the North Star)

| Guardrail | Formula / column | Current value | How pushing the North Star could damage it | Owner |
|---|---|---|---|---|
| Strict on-time rate | `on_time_pct_strict` (`delivery_min < 10`) | 65.0905 % | Pushing orders to land at exactly 10 minutes lifts the headline rate but leaves no buffer, so the strict rate would not improve. | Regional Operations Director |
| Median delivery time | `median_delivery_min` | 9.0000 min | Rushing picking or riding to hit the 10-minute line can create errors and rework that lengthen typical orders. | Dark-Store Operations Manager |
| Blank delivery-time share | `blank_delivery_min / rows_after_dedupe` = 266 / 9000 | 0.0296 (2.96 %) | If slow orders are left unrecorded to protect the North Star, the blank share rises and the rate is overstated. | Data Engineering Lead |

## Descriptive, predictive or prescriptive?

This tree is **descriptive**: it states what happened over the four weeks and who owns each number; Part C adds an explanatory regression of delivery time and a minutes-saved ranking of three fixes, which moves the pack towards **prescriptive** advice on what to fix first.
