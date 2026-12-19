# Verification Log

## Claims checked (from the guided reply)

| # | Claim in the guided reply | File and value checked | Verdict |
|---|---|---|---|
| 1 | 77.9025% of 8,734 clean orders are on time | part_a_results.txt: on_time_pct = 77.9025, rows_clean = 8734 | supported |
| 2 | Only 65.0905% are under 10 minutes; about 12.8 points land exactly on 10 | part_a_results.txt: on_time_pct_strict = 65.0905; 77.9025 - 65.0905 = 12.8120 | supported |
| 3 | Andheri evening 8.2627%, Koramangala evening 30.5785%, Whitefield lunch 51.4986%, Powai evening 70.1717% | part_b_results.txt: bottleneck_1/2/3 and fourth_lowest_on_time_pct | supported |
| 4 | Model R-squared 0.6790; Andheri runs 0.9345 minutes slower than predicted | part_c_results.txt: model_r2 = 0.6790, top_residual_cluster_mean = 0.9345 | supported |
| 5 | Minutes saved: shorter radius 9,028.5, evening capacity 7,017.7, fruits and vegetables 2,960.5 | part_c_results.txt: fix_rank_1/2/3_minutes_saved | supported |
| 6 | Fruits and vegetables is the weakest case because the pack shows no category-level pattern | part_b_category_table.csv: Fruits & Vegetables is the lowest category at 62.8239% on time | unsupported (it is the lowest category; the pack left this fact out) |
| 7 | Fact 8 shows a bottleneck mean (8.1374) lower than the rest (12.0907) | part_b_results.txt: test1_mean_a = 8.1374 (rest), test1_mean_b = 12.0907 (bottleneck) | contradicted (the pack's wording was backwards; the assistant was right to flag it) |

## Defects found
1. Grounding-pack error: fact 8 stated the two test means in the wrong order. The numbers were right, but the label made it look as if bottleneck orders were faster. I corrected the pack after this run.
2. Missing fact in the pack: no category result was included, so the assistant called fruits and vegetables picking the weakest case without evidence. Part B shows it is the lowest category (62.8239% on time).
3. The reply suggested a matched control store and asking Finance for costs. Neither is in the pack, and my Part C design randomises store-evenings instead.

## Baseline versus guided
The grounding pack made the guided reply use the real figures (77.9025%, the three bottleneck cells, the minutes saved) instead of generic claims. It did not make the reply fully reliable: it repeated my pack's mislabeled fact and reached a weak conclusion about fruits and vegetables because the pack lacked a category fact. Every number still had to be checked against my outputs files.
