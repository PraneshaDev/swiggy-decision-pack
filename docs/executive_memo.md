# Executive Memo

**To:** Category analyst, Swiggy

## Problem
The category team must decide which three cuisines deserve more catalog  investment. Tier-1 cities hold 1257 listed restaurants that receive 48025 orders a month, so a poor choice would spread effort over cuisines that do not pay back.

## Challenge
The raw listing extract could not be used as it came: it held 45 duplicate rows, 109 blank ratings and 24 spellings of city names, which I cleaned with fixed rules before any analysis. A second difficulty is that total orders favour cuisines with many restaurants: North Indian leads on total orders (97609), but Biryani leads per restaurant (590.3534). I therefore scored cuisines on orders per restaurant, rating and restaurant count, and tested how stable the top three stay when the weights change. A test also cautions against over-reading a gap: Pizza and Mughlai show no significant difference (p = 0.4979), but that does not prove they are equal.

## Resolution
I recommend Biryani (score 0.8050), South Indian (0.3730) and Mughlai (0.2326). Biryani is firm, as it stays in the top three under all four weight sets. South Indian and Mughlai are conditional, because each drops out under two of the alternative sets. The caveat that could change the list is Mughlai's narrow lead: it beats Desserts by only 0.0263, so a small change in weights could swap them. The data is one monthly snapshot, and the reason these cuisines do well is cause unknown. Next step: the category analyst will review the two conditional picks with the category lead and test them on a second month of data by 26 January 2027.
