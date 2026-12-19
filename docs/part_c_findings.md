# Part C Findings

## (a) Recommended cuisines for more catalog investment

I recommend three cuisines for more catalog investment, in this order:

| rank | cuisine | mean_orders | mean_rating | restaurants | score |
|---|---|---|---|---|---|
| 1 | Biriyani | 590.3534 | 4.1004 | 116 | 0.8050 |
| 2 | South Indian | 442.5410 | 4.1838 | 122 | 0.3730 |
| 3 | Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 |

## (b) Stability under the alternative weight sets

Biriyani is stable: it is in the top three positions under the base weights and  demand, quality and headroom sets. South Indian and Mughlai are not stable. South Indian is in the top three positions under the base and demand sets but drops out under quality and headroom; Mughlai is in the top three under the base and headroom sets but drops out under demand and quality. I would personally treat Biryani as a firm recommendation and South Indian and Mughlai as conditional: invest in them only if the category lead agrees with the weights that put them in the top three, and investigate them again with more evidence before committing a large budget.

## (c) The gap between the third and fourth cuisine

Mughlai scores 0.2326 and Desserts, in fourth place, scores 0.2063, a gap of only 0.0263 (0.2326 − 0.2063). That is much smaller than the gap between first and second (0.8050 − 0.3730 = 0.4320), so the third place is a near-tie, and a small change in the weights can swap Mughlai and Desserts.

## (d) Caveat and limitation

Caveat: the data proves correlation, not causation, so a high order count for a cuisine does not prove that adding more restaurants of that cuisine will bring more orders. Limitation: the data is a single monthly snapshot of listings, so it cannot show seasonal changes or trends over time.
