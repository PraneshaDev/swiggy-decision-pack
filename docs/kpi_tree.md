# KPI Tree

## North Star
- monthly orders across Tier-1 listings (total_monthly_orders) = 480255
- owning team: Category team

## Influencing metrics
| metric | formula or column | value | how it moves the North Star | owning team |
|---|---|---|---|---|
| Listed restaurants | tier1_rows | 1257 | More listed restaurants means more places receiving orders | Restaurant onboarding team |
| Average order per restaurant | mean_monthly_orders | 382.0644 | If each restaurant gets more orders on average, total orders rise even when the number of listings stays the same | Marketing and the promotions team |
| Premium Restaurants | tier_Premium | 203 | Premium restaurants are a different mix of listings, so changing how many are there  could move total orders up or down; Part B will test this instead of assuming it | Restaurant onboarding team |

North Star = tier1_rows x mean_monthly_orders = 1257 x 382.0644 = 480254.9508. This differs from 480255 by only 0.0492, which is rounding, because mean_monthly_orders is printed to 4 decimals.

## Guardrails
| metric | formula or column | current value | how pushing the North Star could damage it | owning team |
|---|---|---|---|---|
| Average rating | mean_rating_clean | 4.0872 | Adding many low-rated restaurants just to raise the order volume would pull the average rating down | Customer experience team |
| Chain share | chain_restaurants / tier1_rows | 245 / 1257 = 0.1949 | Chasing orders mainly through big chains could crowd out the independent restaurants and make the catalog less varied | Partnerships team |
| Blank-rating share | blank_rating / rows_after_dedupe | 109 / 1620 = 0.0673 | Onboarding restaurants quickly without checking their relevant details could leave more ratings blank, which weakens the later analysis | Data quality team |
## Type of tree
This tree is descriptive, as it explains how the 480255 orders that already happened are made up; Part C adds  score and the ranking of cuisines, which moves it toward prescriptive by recommending three to invest in.
