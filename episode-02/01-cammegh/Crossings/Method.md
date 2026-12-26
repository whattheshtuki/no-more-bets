# Where was the ball when it crossed the line?

For 617 of the 974 fresh calls we could measure a crossing with high confidence. Astra's predicted nine pockets covered the estimated crossing on **194 of those 617 spins (31.4%)**. If we score where the ball actually settled on those same spins, the main forecast covered **148 of 617 (24.0%)**. A uniform random set of nine adjacent pockets would average about 150 hits. Keep all 974 calls in the headline result for the ending. Tracking quality after the forecast could never be used to pick those 617 spins in advance.

Astra was asked where the ball would cross, expressed as a number of wheel positions modulo 37. It supplied no predicted timestamp. Even a perfect location forecast does not say how many full revolutions occurred. The times in this folder are **measured after the call**. Comparing them to another timing forecast requires a separate model.

### One example for the cut

Spin 77 is an unusually good crossing prediction. Both the forecast and the nearest measured pocket were 6. The crossing fell between 7.18 and 7.22 seconds after the call. The main forecast placed the final sector around 29. Astra's own second step put it around zero. The ball landed in 2, outside both sectors. Only 15 of 617 crossings matched the exact nearest pocket, so identify this spin as an example picked for illustration.

The two tracks in replay.csv are reconstructions based on the original measurements. They use a smooth cubic spline pinned to the call and crossing, with downweighted outliers and a penalty on changes in velocity. Largest interpolation gaps are 0.70 seconds for spin 25 and 0.72 seconds for spin 77. Angular residuals against accepted samples have medians under 0.21° and 95th percentiles under 0.63°. The smoothness does not mean a high-speed camera was used. Spin 25 ends near the boundary of 26 and zero. Its exact pocket is uncertain.

### How the crossings were measured

1. Start at the original calls in work/thousand/analysis/locked.csv. Use the saved motion samples and the first three calibration spins. Do not use any forecast, final number or time of settlement to locate a crossing.
2. Apply the pilot's stationary highlight mask and camera geometry to the bright candidates. With the origin at the wheel centre, increasing y downwards and the raw radius 0.74 + 0.04j for band j, use Y = y + 0.08 and X = x − 0.036 + 0.037Y. Suppress persistent bright spots across the recording. This last step helps measure the crossing retrospectively. It was never fed into the original calls.
3. Pool adjacent radial samples near the brightest plausible ball position. Track the green zero in its original camera coordinates. Azimuth increases clockwise from 12 o'clock. The line is at calibrated radius 1.17, roughly 93% of the usual 1.26 rim radius. It is an imaginary reference line. A diamond may already have changed the ball's motion by then.
4. Look for an inward transition through that radius. Require motion consistent with the ball direction and the rotor moving in the opposite direction, with supporting observations before and after. Interpolate the time and both angles between the bracketing samples. Round the angular difference to the nearest physical wheel pocket. A reading can differ by a pocket as a result of camera geometry or frame spacing.
5. Take the first medium or high candidate. Downgrade cases with a nearby earlier candidate, competing qualifying crossings at least 60 ms apart or a much later return to tracking on the rim. High confidence requires at least six consistent detections, at least two on each side, an interval no wider than 80 ms, sufficient radial drop, brightness and low local angular residuals. The median high-confidence bracket is 40 ms. See [the measured crossings](crossings.csv) for each bracket.
6. Freeze measurements and confidence before comparing with the locked forecasts. The crossing file SHA-256 is 69770ab91132e00a016597a58feb3b10ee134a213a2dfb8164ed0786987f0e8b. Select high confidence for the main exploratory analysis, add medium in a sensitivity check. This is a follow-up to an existing test. The crossing tracker and reporting choices were not publicly preregistered.

Among spins 25–1000 there were 617 high, 139 medium, 99 low or ambiguous, 119 with no supported crossing and two without an original call. Weak detections, reflections, camera angle, gaps in playback and opposing spin directions can all affect which spins are readable. Confidence reflects agreement among measurements, not an independently verified guarantee of accuracy. A missing or occluded earlier crossing is possible.

### Checks and interpretation

| Comparison | Measurement |
|---|---|
| High confidence, nine-pocket crossing | 194/617, Wilson 95% interval 27.9–35.2% |
| Same spins, exact nearest pocket | 15/617, 2.4% against 1/37 or 2.7% |
| Median absolute miss | 7 pockets |
| Median measured time after the call | 6.015 s |
| Fixed travel of 28 from the original pilot | 142/617 |
| Main final sector, forecast crossing plus 17 | 148/617 |
| Final sector with both steps estimated by Astra | 151/617 |
| Measured crossing plus 17, using hindsight | 169/617 |
| Measured crossing plus Astra's second estimate, using hindsight | 145/617 |
| High and medium, nine-pocket crossing | 228/756, 30.2% |
| High and medium, main final sector | 183/756, 24.2% |

Three earlier reference crossings from the pilot were 135.48, 167.24 and 211.60 video seconds. The new tracker estimated 135.467, 167.244 and 211.570, all within 0.03 s and one pocket. Those three are calibration checks on the same source, not independent ground truth.

The 5th to 95th percentile range for an early estimate of the rim radius was 1.247–1.263, median 1.259. Using 93% of each spin's measured radius gave 194/615 hits among comparable records versus 193/615 under the original rule. Median time difference was 0.002 s and the 95th percentile was 0.014 s. These differences quantify sensitivity to that choice only. Separate full remeasurements on nearby radii 1.16 and 1.18 and on the brightest sample alone gave 203/641, 191/606 and 196/614 on their own high-confidence subsets. Shifting the measured pocket one position either way gave 194 or 192 hits. Requiring clean motion throughout the path and no gaps over 0.91 s yielded 154 crossing hits and 120 main final hits in 488 spins.

The confidence interval assumes independent trials. This is one wheel in one recording with nonuniform coverage. In 19,999 permutations shuffling estimated travel within direction and blocks of 100 numbered spins, mean crossing hits fell to 164.85. The one-sided permutation probability including the observed assignment was 0.00315. Using blocks of 40 instead gave 173.73 and 0.02505. Swapping predictions preserves their distribution and some local conditions. It cannot eliminate camera selection or establish a transferable advantage.

The result varies over time and by direction. Clockwise calls scored 107/284 and anticlockwise calls 87/333. Spins 25–512 yielded 117/312 and spins 513–1000 yielded 77/305. As an exploratory comparison, choosing one constant per direction from the first half and testing it on the second yielded 87/305. The strongest evidence is for some ability to locate a broad sector in this recording. An advantage over a simple method on new data remains uncertain.

The 169/617 using measured crossings and 17 more places is interesting as a diagnostic. Its unadjusted one-sided binomial probability against a random sector is about 0.043. Several comparisons were tried and this one uses future information. It neither establishes an advance forecast nor gives a general upper bound on what a different model could do.

### Files

[Measurements](crossings.csv) show times in video seconds. Elapsed time and bracket width are durations. The direction is +1 clockwise and −1 anticlockwise. [Scores](crossing-scores.csv) count wheel positions. [Replay coordinates](replay.csv) are drawing data for the two examples.
