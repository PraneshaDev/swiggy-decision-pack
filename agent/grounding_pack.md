# Grounding Pack

## Grounding data
| # | fact | value | source file |
|---|---|---|---|
| 1 | Listings left after removing duplicate rows | 1620 | outputs/part_a_results.txt |
| 2 | Tier-1 restaurants kept for analysis | 1257  | outputs/part_a_results.txt |
| 3 | Total monthly orders across Tier-1 listings | 480255 | outputs/part_a_results.txt |
| 4 | Blank ratings before they were filled | 109 | outputs/part_a_results.txt |
| 5 | Mean monthly orders per restaurants, Mid tier vs Premium Tier  | 433.1409 vs 325.3695 | outputs/part_b_results.txt |
| 6 | Test 1 ( Premium vs Mid) : p-value and decision at alpha 0.05 | 0.0000, reject H0 (yes) | outputs/part_b_results.txt |
| 7 | Test 2 (Pizza vs Mughlai): p-value and decision at alpha 0.05 | 0.4979, reject H0 (no) | outputs/part_b_results.txt |
| 8 | Pick 1 and its scores | Biryani, 0.8050 | outputs/part_c_results.txt |
| 9 | Pick 2 and its scores | South Indian, 0.3730 | outputs/part_c_results.txt |
| 10 | Pick 3 and its scores | Mughlai, 0.2326 | outputs/part_c_results.txt |
| 11 | Picks that stay in the top three under all four weight sets | Biryani only (count 1) | outputs/part_c_results.txt |


## Decision guidelines
1. A score only orders the cuisines under one set of weights; it is not a forecast of orders.
2. A difference between two groups counts as real only when its p-value is below 0.05; a larger p-value means the data does not show a difference, which is not the same as the group being equal.
3. No cuisine is recommended firmly on one score alone: a pick must also stay in the top three under the other weight sets, and a pick that does not is called conditional.
4. When the data shows a link but not a cause, say "cause unknown" and do not claim that one thing drives the other.
