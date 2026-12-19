# Data Dictionary

| table | column | meaning | unit or allowed values | owning team | data-quality risk |
|---|---|---|---|---|---|
| restaurants_raw | restaurant_id | Listing number of the restaurant | Whole number | Catalog operations | 45 rows were exact copies of other rows, so the same restaurant_ id appeared twice until duplicates were dropped |
| restaurants_raw | restaurant_name | Name of the restaurant | Text | Restaurant onboarding team | Many restaurants share same two-word names, so matching or counting the restaurants by their name can combine different restaurants into one; restaurant_id is a safer key.  |
| restaurants_raw | city | City of the listing | Text, 12 cities after cleaning (8 Tier-1, 4 Tier-2) | Restaurant onboarding team | 24 different spellings before cleaning (for example Bangalore and Bengaluru), 12 after; 363 rows are Tier-2 cities and were excluded  |
| restaurants_raw | cuisine | Main cuisine of that restaurant | Text, 12 cuisines after cleaning  |Catalog operations | 21 different spellings before cleaning ( for example North-Indian and Fast food), 12 after |
| restaurants_raw | price_for_two | Typical price for two people | INR, whole number | Restaurant onboarding team | 13 values above INR 3000 (an extra zero typed), replaced by the median of INR 370 |
| restaurants_raw | rating | Average customer rating | 0 to 5, one decimal | Customer experience team | 109 blank ratings, filled with the mean 4.0911; 14 impossible values above 5 (45 typed without decimal points), replaced by median 4.1 |
| restaurants_raw | rating_count | Number of ratings behind rating | Whole number | Customer experience team | A high rating backed by very few ratings (as low as 5) is unreliable, so ranking restaurants by rating alone could push up restaurants whose score is just luck. |
| restaurants_raw | monthly_orders | Orders received in one month | Whole numbers, 0 or more | Data engineering team | 13 negative values, replaced by the median 278 |
| restaurants_raw | is_chain | Whether the restaurant belongs to a specific chain | Yes or No (cleaned to 1 or 0) | Restaurant onboarding team | 89 de-duplicated rows hold a value other than exactly Yes or No (for example yes, Y, n), counted in my own code before cleaning |
