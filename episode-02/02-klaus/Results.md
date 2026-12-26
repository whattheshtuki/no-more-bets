# The second wheel

**We finished ahead again. A repeatable edge remains unproven.** Astra’s two-pass forecast got **71 of 275** calls right (25.8%) and finished **+81 chips** on paper. A random nine would average 66.9 hits. The original 264/974 rate would imply 74.5. Random groups of nine would get 71 wins or better about 30 times in 100 attempts of this length. Three fewer wins would turn the gain into a 27-chip loss.

[Spin ledger](Calls.csv) · [Protocol](Plan.md) · [Predictions](predictions.csv) · [Score details](Statistics.json)

## What we repeated

The original [Cammegh Classic recording](https://www.youtube.com/watch?v=4i9b-zv3SKw) and the new [Day 33 Klaus recording](https://www.youtube.com/watch?v=LJm92-fwzBE) are both from The Roulette Channel. The publisher describes different makes of physical wheel, both European single-zero, each with a 21 mm Ivorine ball. Twelve fixed deflectors are visible on the Klaus versus eight on the Cammegh. This checks transfer to different equipment with the same source. It cannot isolate the effect of the wheel itself.

The original result combined two separate prompts. We reproduced 264 and the original comparison of 247 from their raw output before running new inference. We kept the prompt instructions, the 0.55 turns/second rule, wheel order, sector size and scoring function. We replaced the three training examples and the fixed-camera deflector angles with readings from the new wheel. A newly sampled model response cannot be guaranteed to match a prior one, even with identical inputs.

1. Look only at the motion of the ball on the rim and the counter-rotating wheel. Arm above 0.55 and confirm with two consecutive qualifying estimates at or below that speed within 1/6 second. Keep the second reading. Each estimate uses at least eight samples from the preceding second spanning at least 0.6 s. Each cutoff was reproduced with all later observations removed.
2. Take the first prompt’s estimate of how many places to move to the pocket underneath the ball at the inward crossing. The line is roughly 93% of the outer running radius.
3. Add the second prompt’s estimate of the remaining travel, accounting for the projected approach to the diamonds. Count in the ball’s direction relative to the numbered rotor. Keep that centre and four physical neighbours either side. Score every valid call equally. We did not choose a prediction based on the estimated time or on which diamond the ball later approached.
4. Score the original two alternatives on exactly the same calls. These comparisons are descriptive and cannot replace the primary result.

## New wheel only

| Rule | Wins | Exact 95% interval | Chips |
|---|---:|---:|---:|
| Locked two-pass rule | 71/275 (25.8%) | 20.7%–31.4% | +81 |
| First prompt supplies both distances | 65/275 (23.6%) | 18.7%–29.1% | -135 |
| First prompt then add 17 places | 54/275 (19.6%) | 15.1%–24.8% | -531 |

One chip on each of nine numbers costs nine chips and a hit returns 36 including stake. Total stakes were 2,475 chips. Return on stakes was +3.3%. A random nine covers 9/37 or 24.32%. Covering the house margin takes one win in four or 25%. These are replay figures. The footage does not tell us that an actual bet would still be accepted.

| Question fixed in advance | Hits needed at 5% | One-sided exact p |
|---|---:|---:|
| Above random 9/37? | 80 | 0.3029 |
| Above break-even 25%? | 82 | 0.3995 |

These are binomial upper-tail probabilities for independent calls at the stated reference rate. The second question is a formal claim only if the first clears 5%. The exact interval is two-sided Clopper–Pearson. The raw difference from the original is -1.29 percentage points. A descriptive two-sided Fisher comparison gives p = 0.7005. The original was chosen after trying several versions, so comparing percentages or pooling both recordings could mislead.

**How much could this recording tell us?** If the true hit rate were exactly 264/974, the chance of clearing the random threshold here would be 24.9%. For the break-even test it would be 17.2%. A failure to clear a threshold in a study this size cannot rule out a small effect. Success on a single further wheel would still leave uncertainty about other wheels, cameras and betting conditions.

## A difference visible before opening the scores

The median measured ball speed at our cutoff was very similar on the two recordings, 0.530 turns per second on the Cammegh and 0.528 on the Klaus. The numbered rotor was moving about **27% faster** in the new recording, 0.264 versus 0.208 turns per second at the median. On **261 of 275** calls, it was moving faster than in any of the three new practice spins (fastest 0.227). The original sample had 563 of 974 outside the upper end of its three examples. These are estimates from the camera. Differences in the operator and tracking may contribute.

This matters because the numbers move under the ball while it travels. It is a plausible challenge for transfer. It cannot explain the score on its own. We kept the first three examples as planned and did not select a slower subset.

## Checks after scoring

* The two chronological halves scored 33/137 (24.1%) and 38/138 (27.5%). Clockwise spins scored 35/137 (25.5%) and anticlockwise spins 36/138 (26.1%).
* Comparing the two-pass rule with the first prompt alone, it gained 42 wins and lost 36. The paired two-sided probability under equal odds of the discordant outcomes is 0.5716. Against the fixed 17 rule it gained 66 and lost 49. The prompts differ in multiple ways. A difference cannot be attributed to the deflectors alone.
* We shuffled only the second estimates within direction and groups of 100 spin numbers. The resulting 20,000 shuffles averaged 68.8 wins, with an upper-tail estimate of 38.18%. This checks whether those estimates appear better matched to their own spins than to nearby spins. It does not test profitability.
* An approximate 95% interval from resampling neighbouring blocks of 40 spin numbers was 22.5%–28.9%. There are only seven blocks, so treat this check as descriptive.

## Data and blinding

The channel’s description contains some highlights. The researcher could see those. Neither Astra session received actual test identities, winning pockets, timestamps from later in a spin or video. The same anonymous rows were shuffled with seed 106317 and divided into 3 balanced batches per pass. Only the model was blind. Its two sets of calls were locked before reading the test winner fields. Input batches and returned JSON are in the archive. The model was prompted with three examples, without updating weights.

We followed all 300 numbered spins. As in the original, spins 1–24 were reserved. Only spins 1–3 supplied model examples. On the remaining 276, the cutoff rule produced 275 calls (99.6% coverage). Missing spin numbers — 200. All eligible calls counted under the original rule. There were 0 calls with recorded motion-quality flags left after review. See [the motion audit](Motion.csv).

Camera calibration is specific to this view. We measured a bright moving ball against the background and the colour of the rotor zero in separate projected bands. Counter-only readings identify the ongoing spin from the previous completed spin. We re-read low-density or interrupted intervals using playback time. This is a reconstruction, and repeated measurements can change the earliest observed confirmation. The cutoff is independent of the final settling time. Tracking and projection errors remain possible.

We used the newest displayed result and repeated history entries, checking column position and digit shape. The 22,703 accepted readings include 3,846 of the newest result, with at least 4 direct reads per test spin. Each spin counts once. These checks verify internal consistency, not the authenticity of the video. A separate scoring implementation used the reversed wheel order and the raw forecasts to confirm every primary hit.

Two snapshots at 5974.68 and 5977.16 seconds showed counter 179, just after the black 4 result. The first counter grouping assigned them to 178. Checking the visible digits resolved 12 inconsistent reads across the six rows. All 276 majority winners stayed the same. The two cutoffs were at 5962.26 and 5991.20 seconds. No forecast, input or eligibility decision changed. The full 300 outcomes matched the published totals of 140 red, 149 black and 11 green.

The one missing spin was 200. It never provided a valid arming reading above 0.55, even on remeasurement at ordinary playback speed. The first scan gave 270 eligible calls. Rechecking sparse or interrupted sections recovered five before the prompts were frozen. For spin 269, the published chapter timestamp fell 11.34 seconds inside the displayed counter interval rather than at its start. We verified that the chapter marks for all 13 sections fell inside the correct counter intervals. No chapter time set the cutoff or changed any counter assignment.

## Local audit chronology

* Design recorded 2026-12-21T06:47:06.067203+11:00. SHA-256 of design manifest `e6612d0bf39673a5eada2414fd9b9447b61052885922af3af212a6ee64753f82`.
* Input batches locked 2026-12-21T07:24:26.445046+11:00. SHA-256 `078d7770acb4e94245e8e3a2db9eb4eacd5dcfee0b642f1417d7daed06f3075a`.
* Predictions locked 2026-12-21T07:36:09.522318+11:00. SHA-256 `74ba8a55ead3e2fdd276995d107155fc314c4e0f10436b4162d4880543b375a8`.
* Local records and hashes make these steps checkable. This was not an external preregistration.
