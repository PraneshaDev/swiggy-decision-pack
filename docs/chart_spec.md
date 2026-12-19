# Chart Specification

## Chart 1: Mean orders per restaurant by cuisine
- Question it answers: Which cuisines get most orders per restaurant?
- Chart type and rule: horizontal bar chart; comparison (one value per category)
- Axes: y axis lists the 12 cuisines, sorted by value; x axis is mean monthly orders per restaurant (orders)
- Baseline: the x axis starts at zero, because bar length stands for the value, and a cut axis would exaggerate small gaps (lie factor above 1)
- Colour: one hue for all bars, with the three recommended cuisines in a darker, more saturated shade of the same hue; a colour-blind-friendly palette (blue and grey), no rainbow
- Table of values (outputs/part_b_cuisine_table.csv):

| cuisine | mean_orders |
|---|---|
| Biryani | 590.3534 |
| North Indian | 508.3802 |
| Fast Food | 465.7677 |
| South Indian | 442.5410 |
| Chinese | 380.2979 |
| Mughlai | 332.2267 |
| Pizza | 332.1134 |
| Street Food | 282.4583 |
| Bakery | 242.1571 |
| Desserts | 219.3750 |
| Continental | 160.9846 |
| Healthy Bowls | 150.2679 |

## Chart 2: Investment score by cuisine
- Question it answers: Which three cuisines score highest for investment under the base weights?
- Chart type and rule: horizontal bar chart; comparison
- Axes: y axis lists the 12 cuisines, sorted by score; x axis is the investment score (unitless z-score blend)
- Baseline: zero line in the middle, with bars going left for negative scores and right for positive ones; bar length from zero stays honest, so the lie factor is 1
- Colour: the three picks in one saturated blue, the other nine in light grey; colour-blind-friendly, no rainbow
- Table of values (outputs/part_c_scores.csv):

| cuisine | score |
|---|---|
| Biryani | 0.8050 |
| South Indian | 0.3730 |
| Mughlai | 0.2326 |
| Desserts | 0.2063 |
| Bakery | 0.1634 |
| North Indian | 0.0914 |
| Pizza | -0.1612 |
| Healthy Bowls | -0.2448 |
| Fast Food | -0.2628 |
| Street Food | -0.2928 |
| Chinese | -0.3842 |
| Continental | -0.5259 |

## Chart 3: Restaurants versus mean orders per cuisine
- Question it answers: Is there a relationship between how many restaurants a cuisine has and how many orders each of it restaurants get?
- Chart type and rule: scatter plot; relationship (two numbers per cuisine)
- Axes: x axis is number of Tier-1 restaurants (count); y axis is mean monthly orders per restaurant (orders); each point is one cuisine, labelled
- Baseline: both axes start at zero, so the spread of points is not exaggerated
- Colour: the three picks in a saturated blue, the other nine in grey; colour-blind-friendly, no rainbow
- Table of values (outputs/part_b_cuisine_table.csv):

| cuisine | restaurants | mean_orders |
|---|---|---|
| North Indian | 192 | 508.3802 |
| Fast Food | 155 | 465.7677 |
| Biryani | 116 | 590.3534 |
| South Indian | 122 | 442.5410 |
| Chinese | 141 | 380.2979 |
| Pizza | 97 | 332.1134 |
| Mughlai | 75 | 332.2267 |
| Desserts | 96 | 219.3750 |
| Street Food | 72 | 282.4583 |
| Bakery | 70 | 242.1571 |
| Continental | 65 | 160.9846 |
| Healthy Bowls | 56 | 150.2679 |

## Dashboard
The three charts would sit on the tiled dashboard, chart 2 (the investment score) on the left as the main view and charts 1 and 3 stacked on the right. A tiled layout is better than a floating one because no chart can hide another, and the lead can compare all three at a glance. Chart 2 acts as the filter for the others: clicking a cuisine's bar highlights the same cuisine in charts 1 and 3. The reader also gets a price tier filter ( Budget, Mid, Premium or Luxe ), Which would use the cuisine-and-price table (outputs/part_b_cell_table.csv); cells with fewer than 10 restaurants are hidden, so some cuisines would not appear under some tiers.
