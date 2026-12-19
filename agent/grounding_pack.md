# Grounding Pack

## Grounding data (treat as true; synthetic data, 5 Oct – 1 Nov 2026)

| # | Fact | Value | Source file |
|---|---|---|---|
| 1 | Clean orders analysed | 8734 (from 9060 raw; 60 duplicates and 266 blank delivery times removed) | `outputs/part_a_results.txt` |
| 2 | On-time rate (delivery_min <= 10) | 77.9025 % | `outputs/part_a_results.txt` |
| 3 | Strict on-time rate (delivery_min < 10) | 65.0905 % | `outputs/part_a_results.txt` |
| 4 | Bottleneck 1: Andheri \| Evening | 8.2627 % on time | `outputs/part_b_results.txt` |
| 5 | Bottleneck 2: Koramangala \| Evening | 30.5785 % on time | `outputs/part_b_results.txt` |
| 6 | Bottleneck 3: Whitefield \| Lunch | 51.4986 % on time | `outputs/part_b_results.txt` |
| 7 | Fourth-lowest cell: Powai \| Evening | 70.1717 % on time | `outputs/part_b_results.txt` |
| 8 | | 8 | Test 1 (bottleneck vs rest): mean delivery time of the rest is 8.1374 min and of the bottleneck orders is 12.0907 min, p = 0.0000, reject H0 (selection bias caveat) | | `outputs/part_b_results.txt` |
| 9 | Test 2 (Thane vs Powai): p = 0.2697, fail to reject H0 | | `outputs/part_b_results.txt` |
| 10 | Model R² (final model) | 0.6790 | `outputs/part_c_results.txt` |
| 11 | Minutes saved: shorter radius 9028.5037; evening capacity 7017.7456; fruits & veg picking 2960.5123 | | `outputs/part_c_results.txt` |
| 12 | Cluster flagged for unexplained slowness: Andheri, mean residual 0.9345 min | | `outputs/part_c_results.txt` |

## Decision guidelines
1. A ranking by minutes saved is not the final priority: also weigh cost, speed to implement and how many orders cross the 10-minute line.
2. A difference counts as real only when it passes a test at alpha 0.05 and has a plausible mechanism; patterns picked because they looked worst overstate significance.
3. Never recommend a fix on one number alone.
4. Failing to reject H0 is not proof that two groups are equal.
5. Where only correlation is shown, write "cause unknown" and propose an A/B test.
