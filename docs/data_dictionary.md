# Data Dictionary — `data/orders_raw.csv`

Counts are from `outputs/part_a_results.txt` (after dropping duplicates, before replacement).

| Table | Column | Meaning | Unit / allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| orders_raw | `order_id` | Order number | Integer, 1–9000 | Order Platform Team | **Duplicates:** 60 exact duplicate rows (`duplicate_rows = 60`; raw 9060 rows vs 9000 after dedupe). Left in, they would double-count orders. |
| orders_raw | `store_id` | Dark store that served the order | Integer 1–12 | Dark-Store Operations | Mapped to cluster only via the raw `cluster` text, which is itself inconsistent; stores in the same cluster must not be treated as one store. |
| orders_raw | `cluster` | Dark-store cluster | Text; 6 true values: Andheri, Powai, Thane, Koramangala, Whitefield, HSR Layout | Dark-Store Operations | **Inconsistent spellings:** 17 distinct raw spellings (`distinct_cluster_spellings_before = 17`) for 6 clusters (case, trailing spaces, typos such as "Kormangala"). Un-fixed, one cluster is split into several groups. |
| orders_raw | `city` | City of the store | `Mumbai` or `Bengaluru` | Dark-Store Operations | No planted defect; city is derived from the cluster, so a wrong cluster mapping would silently misassign orders (clean split: 4349 Mumbai, 4385 Bengaluru). |
| orders_raw | `category` | Product category of the order | Text; 5 true values | Category / Merchandising Team | **Inconsistent spellings:** 10 distinct raw spellings (`distinct_category_spellings_before = 10`) for 5 categories ("and" vs "&", case differences). |
| orders_raw | `order_ts` | Order timestamp | Text `YYYY-MM-DD HH:MM:SS`, 5 Oct – 1 Nov 2026 | Order Platform Team | Stored as text, not a date; hour and band must be parsed from the string, and a time-zone or format change would corrupt `order_hour` and `band`. |
| orders_raw | `items` | Number of items in the order | Integer ≥ 1 | Order Platform Team | Not checked for outliers here; a very large basket would inflate picking time and distort the regression slope in Part C. |
| orders_raw | `distance_km` | Dark-store-to-customer distance | km, valid range up to 6 | Rider Fleet / Routing | **Impossible values:** 42 rows with distance above 10 km (`impossible_distance = 42`), typed in the wrong unit; replaced with the valid median of 1.8000 km. |
| orders_raw | `riders_per_open_order` | Riders online per open order at order time | Ratio, about 0.2–1.6 | Rider Fleet / Supply Planning | Moves almost in step with the evening peak, so it duplicates `evening_peak` and can give a wrong-signed coefficient in a regression. |
| orders_raw | `delivery_min` | Minutes from order to delivery | Whole minutes, valid range ≤ 90 | Last-Mile Operations | **Blank values:** 266 blanks (`blank_delivery_min = 266`, 2.96 % of 9000) are dropped. **Impossible values:** 23 above 90 min (`impossible_delivery = 23`), caused by an extra typed zero; replaced with the valid median of 9.0000 min. |
