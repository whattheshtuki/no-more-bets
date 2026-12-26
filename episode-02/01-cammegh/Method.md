# How the blind test worked

[Results](Results.md) · [Original plan](Plan.md) · [Forecasts](Forecasts.csv) · [Motion audit](Trigger-audit.csv) · [All spins](All-spins.csv)

## 1 · Set the question before scoring

We used [The Roulette Channel’s 1,000-spin special](https://www.youtube.com/watch?v=4i9b-zv3SKw). The publisher identifies a Cammegh Classic single-zero wheel and 21 mm Ivorine ball. We kept the earlier pilot’s procedure. Spins 1–3 are examples. Spins 4–13 and 15–24 had already been scored in two ten-spin batches. Spin 14 had a visible outcome. The fresh sample is the chronological remainder, 25 through 1,000. Each spin can contribute at most once. The plan is a local, timestamped record with checksums. There was no independent public preregistration.

Astra had no access to the recording, its identity, real spin numbers, actual endings or time to the outcome. The person doing the extraction could see that the public description includes some highlights. Blinding applies to the forecaster. The chapter list supplied broad timing and numbering landmarks for the counter reader. No highlighted results were included as test inputs. As an extra check, omitting explicitly mentioned spins and runs plus the first three spins in each later chapter left 201 hits in 856 calls (23.48%). This subset is exploratory.

## 2 · Read the wheel and keep the answers separate

The wheel tracker samples the public player at video timestamps. It tracks the rotor’s green zero and bright moving ball candidate in calibrated circular bands. It excludes stationary highlights using the opening calibration. It estimates position in physical pocket order, with zero as the reference. Camera geometry, a radius range and the requirement for opposite directions help reject false detections. The estimates remain noisy. The tracker fired between 36° and 67° from the top of the image on 442 of 974 calls, so it favours some viewing angles.

The displayed counter records the last completed spin. A visible 24 identifies the ongoing spin as 25. We read the counter independently of the outcome digits, using repeated counter impressions and a nondecreasing sequence check. We verified uncertain counters using counter-only images, including the unusually long display of 808. Later counter appearances help check identity. No time until the next counter, inward crossing or stop enters the forecast.

| Stage | Triggers found among 976 fresh spins |
|---|---:|
| Initial full pass | 820 |
| Replayed 153 missing intervals | 940 |
| Rechecked 381 short or interrupted tracks, including misses | 969 |
| Rechecked 23 at normal playback speed | 974 |
| Final half-speed check of the two misses | 974 |

The counts describe successive passes on the same spins. Playback gaps were common. The criteria for the replays used only coverage, counter and motion data. We combined readings by video timestamp and reran the same detector. Repeated sampling can change which frame first confirms the threshold. No spin was replayed on account of whether its prediction won. This is an offline reconstruction. A live system cannot rewind a missed reading.

## 3 · Make a call without knowing the future

We required an earlier valid estimate above the threshold and then two estimates at or below it within one sixth of a second. The second reading is the call. Both must be on the rim and the rotor must turn opposite to the ball. Speed uses the median of pairwise slopes in the preceding second with at least eight accepted observations spanning at least 0.6 seconds. We discard a partial track after gaps longer than one third of a second within the tracking calculation. The earlier high estimate can be farther back. The slowing input compares trailing windows of 1.5 and 0.5 seconds with the one-second estimate substituted where needed.

The original 0.36 turns/s gave zero confirmed on-rim alarms. A stray low reading cannot qualify. The alternative 0.55 was fixed using the three pilot examples before the fresh test. The maximum usable estimates on the two missed spins were 0.51463 and 0.54921 turns/s. We kept both as misses in coverage and excluded them from scoring. At 0.55 all 974 calls reproduced exactly when the motion input was truncated at that call. Each had an earlier high and an on-rim confirming pair. Every direction agreed with the observed alternation of spins. A pause in tracking means this is the first *observed* confirmation.

Of the accepted calls, 397 had a frame gap exceeding one second somewhere earlier in the spin. Eight had one in the five seconds leading to the call. As a stricter exploratory check, we kept only calls with no gap over half a second in those five seconds and a high reading in the previous three seconds. That left 183 hits from 734 calls (24.93%). Clockwise spins scored 116/488 and anticlockwise spins 118/486 on the full test.

## 4 · Forecast before reading the results

We used eight ephemeral, read-only OpenAI sessions. The returned logs identify gpt-6.3-astra at high reasoning effort. Six batches contained 122 rows apiece and two had 121. All returned the requested integer records on their first attempt. Each prompt carried the same three labelled examples, angles and velocity instructions as the pilot, followed by shuffled anonymous rows. All prompts and responses are in [pass1](pass1). The model was prompted with examples. No model weights were trained. The model saw neither raw frames nor test identities nor a list of winning numbers.

For the first distance, M, we asked for the pocket displacement from the call to the point where the ball’s radius falls to about 93% of its rim radius. B estimates the remaining displacement from there to capture. Distances run in the ball’s direction relative to the wheel. We mapped the nearest pocket at the call forward by M + 17 for the main test, M + B for the secondary test, and 28 + 17 for the control. The 17 was carried forward unchanged from the pilot. The 28 is the ordinary median of the three training displacements (0, 28 and 30). It is a deliberately simple baseline for circular values.

Nine pockets cover the centre and four neighbours on either side, wrapping around zero. The 19-pocket secondary score uses nine neighbours on each side at the main centre. This exercise scores the final pocket, without grading the intermediate crossing. A call can get either step wrong and still hit the final sector.

## 5 · Reveal the winners and verify

After freezing the forecast files and their hashes, we decoded the separate rolling history. A result is repeated in up to ten rows as newer spins arrive. The digit templates came from earlier pilot results. We checked column position against pocket colour and matched readings to the printed counter. All 976 fresh winners had at least three readings as the newest result. All 134,990 accepted digit readings for these outcomes agreed within spin. Repeated views of a number count as one outcome.

The combined history matches the publisher’s 496 black, 491 red and 13 zero results, the two most frequent pockets and counts, selected labelled spins and the last spin. The overlap with the ten previously checked results also matches. These checks help catch digit and indexing errors. They cannot independently authenticate the video or the wheel. A second scoring script uses reverse physical wheel order and direct combinatorial probabilities. It reproduced all four totals and one-sided probabilities.

## 6 · Quantify the uncertainty

For a fair, independent outcome the main count follows a binomial distribution with 974 trials and probability 9/37 under the null. We used the probability of at least the observed count. The 5% cutoff is 260. At the originally possible 976 calls it would have been 261. Exact two-sided 95% intervals use Clopper–Pearson limits. Power is the probability of reaching the critical count at an assumed true hit rate. The [original calculations](Statistical-power.md) show how much the effect size matters.

Contiguous circular block resampling of all 976 attempts, carrying the two missing calls with their blocks, gave 95% percentile intervals of 21.38–26.67% for blocks of 25 and 21.25–26.77% for blocks of 40 (20,000 draws each). A separate exploratory shuffle within consecutive groups of 40 numbered spins kept the local outcome mix. It yielded 212–264 hits in the central 95% of 20,000 permutations. Both checks agree with the main conclusion. Neither proves independence or removes all biases. Secondary and exploratory comparisons have no multiplicity adjustment and do not replace the main outcome.

Tracking quality differed by half. There were 102 calls with an earlier gap longer than one second in the first half and 295 in the second. Looking only at cleaner tracks left 115/417 in the first and 68/317 in the second. We checked this after seeing the total. The difference could reflect chance, measurement changes or differences between spins. The split cannot identify a physical change in the wheel.

The [first pass](pass1) includes compressed motion measurements and the input and forecast manifests. It reproduces the trigger and scoring stages without the video or a new model request. It does not include footage, private logs or credentials. Details of the model calls, thresholds and results are local audit records.
