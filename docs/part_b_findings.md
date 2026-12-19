# Part B Findings

## (a) Top cuisine by total orders and by mean orders

North Indian cuisine is first by total orders with 97609 orders, but Biryani is first by mean orders per restaurant with 590.3534. There is a difference because North Indian has 192 restaurants while Biryani has only 116, so North Indian cuisine wins on total through the number of restaurants, while each Biryani restaurant gets more orders on average.

## (b) Price tier and cuisine-and-price cell

The Mid price tier leads with a mean of 433.1409 orders per restaurant, ahead of Budget (361.4941), Premium (325.3695) and Luxe (172.4222). The best cuisine-and-price cell is the Biryani | Mid, with a mean of 627.2469 orders per restaurant.

## (c) Test 1: Premium vs Mid

H0: Premium restaurants receive at least as many orders on an average as Mid-tier restaurants. H1: Premium restaurants receive fewer orders on average than the Mid-tier ones. The alpha is 0.05. The Premium mean is 325.3695 and the Mid mean is 433.1409, with a p-value of 0.0000 (t = -6.6342), which is far below 0.05, so I reject H0. A Type I error here would mean wrongly concluding that Premium restaurants get fewer orders when they do not, which could make the team shift onboarding and promotion effort away from Premium restaurants for no good reason.

## (d) Test 2: Pizza vs Mughlai

The p-value is 0.4979, above 0.05, so I fail to reject H0 (that Pizza gets at least as many orders as Mughlai). The means are 332.1134 for Pizza and 332.2267 for Mughlai, a gap of only 0.1133 orders 
(332.2267-332.1134). Failing to reject H0 is not proof that Pizza does at least as well as Mughlai, nor that the two cuisines are equal: it only means that this data does not show that Pizza gets fewer orders, and the test is one-tailed, so it never tested equality. A Type II error here would mean missing a real difference, for example treating the two cuisines as equal when Mughlai really gets more orders, and so splitting investment between them wrongly.

## (e) Lurking variable

The cuisine mix could explain the price-tier pattern without price causing it: the Luxe and Premium tiers contain many of the low-demand cuisines such as Continental and Healthy Bowls, so low orders may come from  cuisines and not from  prices. This data shows correlation, not causation.
