# Verification Log

## Claims checked
| # | claim from the guided reply | file and value checked against | verdict |
|---|---|---|---|
| 1 | The picks are Biryani 0.8050, South Indian 0.3730 and Mughlai 0.2326 | outputs/part_c_results.txt: pick_1, pick_2, pick_3 and their scores | supported |
| 2 | Biryani is the only pick that stays in the top three under every weight set | outputs/part_c_results.txt: stable_in_all_four = Biryani, count_stable_in_all_four = 1 | supported |
| 3 | South Indian and Mughlai each drop out of the top three under at least one weight set | outputs/part_c_results.txt: South Indian is missing from top3_quality and top3_headroom; Mughlai is missing from top3_demand and top3_quality | supported |
| 4 | Biryani's score is well ahead of the other two | outputs/part_c_results.txt: 0.8050 - 0.3730 = 0.4320, against 0.3730 - 0.2326 = 0.1404 between second and third | supported |
| 5 | Test 1 should read "reject H0 (yes)", not "(no)" | outputs/part_b_results.txt: test1_p_one_tail = 0.0000, test1_reject_h0 = yes | supported (my grounding pack had a typo) |
| 6 | The data is a single monthly snapshot of synthetic data | agent/grounding_pack.md does not say "monthly snapshot" (the brief does) | unsupported by my pack |

## Defects found
1. The baseline recommended Pahari, Korean and Mexican, which are not among the 12 cuisines in my dataset, and it used figures such as 9X growth, 4.7 million orders and 16 million orders that appear in none of my output files, so it was not answering from my data.
2. The guided reply said the data is a single monthly snapshot, but my grounding pack never says "monthly snapshot", so this fact came from outside the pack and went against my own guardrail 1 (use only the facts in the grounding pack).
3. My grounding pack had two typos when run 1 was done: row 3 said "part_a_result.txy" instead of "part_a_result.txt", and row 6 said "reject H0(no)" for Test 1 even though outputs/part_b_results.txt shows test1_reject_h0=yes; the pack also lacked the three top-three lists, so the assistant could not explain why South Indian and Mughlai are not stable.

## Baseline versus guided
The grounding pack changed what the assistant answered about: the baseline recommended Pahari, Korean and Mexican using figures from outside my data, while the guided reply recommended Biriyani (0.8050), South Indian(0.3730) and Mughlai (0.2326), which match outputs/part_c_results.txt, and it flagged that only Biriyani is stable. The pack did not make the assistant fully reliable: the guided reply still added a fact that is not in the pack (a single monthly snapshot), and it could not explain why South Indian and Mughlai are not stable, because my pack did not include the top-three lists. Both replies were honest about their limits, since the baseline said it lacked margins and costs that guided reply said "cause unknown", but only the guided reply could be checked line by line against my own files.
