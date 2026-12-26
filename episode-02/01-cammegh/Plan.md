# The full recording · analysis plan

Source [The Roulette Channel’s 1,000-spin special](https://www.youtube.com/watch?v=4i9b-zv3SKw). The unit is one numbered spin. Attempt all 1,000. Spins 1–3 are calibration examples. Spin 14 had a visible result and is excluded. Spins 4–13 and 15–24 already have frozen predictions. Report those 20 separately. The new test set is every spin from 25 to 1,000 inclusive, without replacement or stopping based on scores.

## Main question

Does the nine-pocket sector centred on Astra 6.3’s estimated inward crossing plus 17 places in the direction of the ball hit more than 9/37 of eligible final pockets while the ball is still on the rim? Use the first confirmed slowdown through 0.55 turns per second. Require a previous higher estimate, then two at or below that threshold within one sixth of a second. Reuse the pilot’s on-rim test, one-second rolling median of pairwise slopes, camera calibration and three examples. Use only measurements available through the trigger. A call requires a coherent track with valid rotor registration, a unique spin assignment and a verifiable cutoff. Exclude conflicting, unreadable or missing cases with counts and identifiers. Retain missed attempts for the coverage report. Check the 0.36 trigger separately as a diagnostic. Do not move the threshold to get more predictions.

One-sided exact binomial test against 9/37 at 5% on new calls with independently readable results. Report a two-sided exact 95% interval. The sample size is the number of resolved fresh calls. Also report coverage and losses to missing data. No replacement of examples or selection based on wins. Assess dependence using contiguous spin blocks as a sensitivity check. Conditional on independent uniformly random winners, a random set of nine pockets hits 24.32%. At standard single-zero payouts, 25% breaks even. No timing of live bets is inferred.

## Blinding

Separate the public result display from the motion readings. Use the spin counter for identification. Keep result digits inaccessible to the prediction process. Only feed the earlier three training examples and shuffled, anonymised motion rows to gpt-6.3-astra, in read-only sessions with the same prediction instructions. Use batches so the model can return all calls reliably. Commit each set of calls before scoring. No retries selected by outcome. Technical failures may be retried with identical data if no usable answer was produced. Store inputs, outputs, keyed forecasts and checksums. Read the outcome history only after predictions are frozen. Document cases without a usable model output.

## Other checks

For comparison, score Astra choosing both steps, the pilot’s fixed 28 plus 17 control and the broader 19-pocket band at the original predicted centres. These are secondary checks. Keep any trend by time, direction, camera angle, shift or other variants exploratory. Show the prior pilot separately even if the results differ. Data from one recorded wheel cannot by themselves certify an advantage on a new table.
