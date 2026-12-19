# Chart Specification

Values below are copied from `outputs/part_b_cell_table.csv`, `outputs/part_b_band_table.csv` and `outputs/part_c_results.txt`.

## Chart 1 — Where does the promise break?
- **Question:** Which cluster–time cells have the lowest on-time rate?
- **Type and rule:** Horizontal bar chart, a **comparison** across categories.
- **Axes:** x = on-time rate (% of orders delivered in 10 minutes or less), 0–100; y = cell (cluster | band), sorted worst first, showing the 7 lowest.
- **Baseline:** Zero. Bars encode length, so a truncated axis would exaggerate gaps (lie factor above 1).
- **Colour:** Saturation for ordered magnitude: one blue hue, darker for lower on-time rate; colour-blind-friendly, no rainbow.

| cell | orders | on_time_pct |
|---|---|---|
| Andheri \| Evening | 472 | 8.2627 |
| Koramangala \| Evening | 484 | 30.5785 |
| Whitefield \| Lunch | 367 | 51.4986 |
| Powai \| Evening | 466 | 70.1717 |
| HSR Layout \| Evening | 458 | 72.0524 |
| Thane \| Evening | 452 | 73.0088 |
| Whitefield \| Evening | 425 | 75.5294 |

## Chart 2 — Is the problem the time of day?
- **Question:** How does the on-time rate change across the day?
- **Type and rule:** Column chart over four ordered bands, a **comparison** across ordered categories.
- **Axes:** x = band (Morning, Lunch, Afternoon, Evening in time order); y = on-time rate (%), 0–100.
- **Baseline:** Zero, for the same lie-factor reason.
- **Colour:** One neutral grey for all columns, with the Evening column in one accent hue (orange) as the highlight.

| band | orders | on_time_pct |
|---|---|---|
| Morning | 1914 | 91.2226 |
| Lunch | 2272 | 84.6391 |
| Afternoon | 1791 | 91.5690 |
| Evening | 2757 | 54.2256 |

## Chart 3 — Which fix saves the most minutes?
- **Question:** How many minutes would each candidate fix save over four weeks?
- **Type and rule:** Bar chart, a **comparison** of three estimates (the coefficient-based estimate rests on a **relationship** modelled in Part C).
- **Axes:** x = fix; y = estimated minutes saved over four weeks (minutes), 0 to 10000.
- **Baseline:** Zero.
- **Colour:** One hue; hue encodes the category (fix), a single colour is enough because the bar length carries the magnitude.

| fix | minutes saved |
|---|---|
| shorter_radius_0_5km | 9028.5037 |
| evening_peak_capacity | 7017.7456 |
| fruits_veg_picking | 2960.5123 |

## Dashboard layout
A **tiled** layout (no overlapping, so no chart hides another): Chart 2 sits at the top-left as the **filter** for the others; clicking a band (for example Evening) filters Chart 1 to that band's cells. Chart 3 sits on the right and is not filtered. The reader gets one filter, **band**, plus a city selector (Mumbai or Bengaluru) so the director can read each city separately.
