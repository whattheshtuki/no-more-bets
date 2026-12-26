# When will the ball cross the line?

**The clock is worth investigating.** On the 617 clearest tracks, Astra’s new time forecast was within a tenth of a second 84 times. Its median miss was **0.385 seconds**. Saying 5.80 seconds for every spin missed by 0.436 seconds. The original Astra call located the right part of the wheel at the line 194 times. The original rule then found the winner 148 times on those same spins. A random nine-pocket arc averages 150.

**The new early forecast finished ahead. A repeatable edge is still unproven.** Keeping Astra’s original crossing guess and asking it to consider diamonds in the next step produced **264 wins in 974 calls, up 738 chips on paper**. The timing forecast reduced the typical miss, but simply saying 5.80 seconds every time got within a tenth more often, 92 times against 84. The clearest lesson for the next shoot is to measure the crossing time and actual first contact separately.

[Full call ledger](Calls.csv) · [All scores](Scores.json) · [Crossing measurements](Crossings/Method.md) · [Deflector and speed tests](Deflectors/Results.md)

## The question that changed

The [1,000-spin recording from The Roulette Channel](https://www.youtube.com/watch?v=4i9b-zv3SKw) supplied 974 calls. The first 24 spins had been seen, including the three examples. Two further spins lacked a reliable trigger. At the first confirmed slowdown through 0.55 turns per second the ball was still on the rim. This is our replay cutoff. The casino’s betting window and the time needed to process and place a bet remain untested.

In the original run Astra 6.3 predicted travel in pockets around the wheel, ignoring complete turns. That cannot tell us a time. We preserved those forecasts. In eight fresh, isolated Astra 6.3 calls, the same shuffled 974 input rows and three labelled examples were used to ask for elapsed time, a fixed-camera angle and a new estimate of travel after crossing. For the test spins, no video, real identifiers, endings or later measurements were supplied. We checked all case IDs, model logs and file hashes before scoring. The same recording had already been analysed. Blinding applies to the forecasting model. The researchers knew previous results.

The line is the first credible inward crossing of a circle about 93% of the outer running radius. It is distinct from leaving the rim, striking a diamond and settling. For 617 spins the before and after observations were at most 80 ms apart, with a median span of 40 ms. Linear interpolation gives an estimate. It cannot establish the true instant to a hundredth of a second. Another 139 tracks passed a looser check. Ninety-nine were weak or ambiguous and 119 lacked a reliable crossing. The quality decision used the track, with no reference to whether the prediction won. We could not choose the readable spins ahead of time.

## How close was Astra?

| 617 clear crossings | Median miss, s | Mean miss, s | 90th percentile, s | Within 0.10 s | Within 0.25 s |
|---|---:|---:|---:|---:|---:|
| Astra 6.3 | 0.385 | 0.542 | 1.202 | 84/617 (13.6%) | 219/617 (35.5%) |
| Constant 5.80 s, the median of the three examples | 0.436 | 0.788 | 1.949 | 92/617 (14.9%) | 170/617 (27.6%) |

The median observed wait was 6.015 s. Median signed error was -0.075 s, with plus meaning late. Astra's median error reduction against the fixed guess was +0.051 s. Its approximate 95% interval was +0.018 to +0.089 s using 5,000 paired resamples of consecutive groups of 40 spin numbers. This reflects the variation in one recording only.

* **As precise as the footage allows.** 22 forecasts fell between the two observations bracketing the line. 37 were within 40 ms of the interpolated time. If the true crossing lies anywhere in its bracket, the within-100-ms count ranges from 68 to 111. This bound ignores tracking and calibration mistakes.
* **Direction and quality.** Clockwise median error was 0.282 s and anticlockwise 0.517 s. Including medium tracks gives 0.390 s and 103/756 (13.6%) within 0.10 s.
* **Spin 25.** Astra said 5.58 s. Video observations put the crossing between 5.68 and 5.72 s, about 5.70. Its original pocket prediction was 32. The ball passed near the border of 26 and 0. No exact pocket claim is needed for this example.
* **Spin 77.** A deliberately selected exact original call. The forecast and measured pocket were both 6. The clock in this replay shows elapsed video time, about 7.20 s at the line. The separate new time forecast was 6.13 s. The ball finished on 2, outside the nine centred on 29. Both illustrated replays smooth gaps between observations. They are reconstructions.
* **Converting time to distance.** Near the line the ball and wheel move past one another at a median 205.4 degrees per second. In 0.10 seconds that is 2.1 pockets. A time error cannot be converted directly into a forecast of position without the speed, angle and number of turns.

## Where was it?

The original frozen prediction got the exact nearest pocket **15/617** times. A uniform pick averages 16.7. Allow four neighbours either side and the result was **194/617** or 31.4%, against a 24.3% random reference. A fixed 28-position forecast got 142. The wider score fell from 117/312 on spins 25–512 to 77/305 on 513–1,000. A simple direction-specific rule fitted on the first half got 87/305 later. These are location scores. Endings were much harder. [Checks on direction, camera geometry and selection](Crossings/Method.md) cover why we should be cautious about transfer.

The new run also estimated the fixed-camera angle of approach. Median angular error was 68.9°. The nearest of eight projected diamond centres matched on 110/617 (17.8%). A uniform choice among eight averages 12.5%, although this camera and the trigger favour particular views. The ball was within 5° of a projected centre 117 times. Of 133 predicted close passes, 25 really were within 5° of some centre. This is an angle test. It does not establish an impact or prove which direction the ball bounced.

## What did we win while the ball was still on the rim?

Each forecast covers nine consecutive numbers in physical wheel order, including the centre. On a single-zero wheel a random nine averages 236.9 wins here. With one chip on each pocket, a hit returns 36 chips including the winning stake, so breaking even requires 25%. These are replay scores.

| Method on all 974 | Wins | Descriptive 95% Wilson interval | Net chips |
|---|---:|---:|---:|
| Original crossing plus 17 | 234/974 (24.0%) | 21.4–26.8% | -342 |
| Original Astra crossing and bounce | 247/974 (25.4%) | 22.7–28.2% | +126 |
| Same original crossing, new Astra bounce prompt with diamonds | 264/974 (27.1%) | 24.4–30.0% | +738 |
| Simple fixed travel of 28 plus 17 | 244/974 (25.1%) | 22.4–27.9% | +18 |

The new prompt asked Astra to account for estimated deflector geometry. We combined that new remaining travel with the locked original crossing prediction. That changed 66 losses into wins and 49 wins into losses compared with the original two-step Astra answer. A two-sided paired test gives p = 0.135. The chance of at least 264 successes for independent uniform nine-number picks is 2.5%. These are exploratory, unadjusted comparisons. There were multiple attempts on the same wheel. The prompt changed in several ways, so we cannot assign a result solely to mentioning diamonds. The totals do not reveal whether Astra internally simulated any collision.

### How seriously should we take 264?

At a true success rate of 25%, a break-even player would get 264 or more about **7 times in 100** sequences of 974 independent spins. The 95% interval for the new rule runs from 24.4% to 30.0%, spanning both the losing and winning sides of 25%. The estimated gain over the old two-step answer was 1.75 percentage points. In a 40-spin block bootstrap the 95% interval for that difference ran from −0.78 to +4.21 points. The uncertainty is wider than the apparent gain. These intervals describe each rule separately without a correction for trying several versions. They do not put a probability on the rule being profitable.

**Checks made after seeing the result.** The new forecast got 127 and 137 wins in the two groups of 487. It got 133/488 clockwise and 131/486 anticlockwise. Of the 110 clear spins where the nearest projected diamond was predicted correctly, the old and new forecasts each won 30. On the other 507 clear approaches they got 121 and 128. That split cannot isolate the causal effect of a diamond, especially since the two forecasts change more than one thing.

We also randomly reassigned the new bounce forecasts between spins 20,000 times, leaving the original crossing forecast and the actual winner in place. With swaps limited to the same direction and a 100-spin block, the average fell to 241.5 and 0.58% reached 264. Matching direction and rotor speed in 0.01 turns-per-second bins instead gave 247.3 and 1.73%. A forecast paired with its own spin may contain useful information. Shuffling breaks relationships with the first prediction and the rest of the motion as well as the predicted diamond. The small tail fractions answer a different question from the break-even test. They do not demonstrate profit or identify the mechanism. [Follow-up calculations](Follow-up-checks.json) include details and further checks.

## Giving the model just the time

A separate local model learnt the relationship between observed motion, time to the line and average travel rates from 376 usable spins through spin 500. The input history covers up to five seconds of ball and rotor samples plus the alarm confirmation delay. We used a robust quadratic fit and regularised regression. We tested later spins from 501 onward. Of the 499 later calls, 380 had readable crossings including 312 clear ones. This split at 500 differs slightly from the equal halves of the original calls. We knew the earlier study results when designing this analysis.

| Later 312 clear spins | Median miss, s | Mean miss, s | 90th percentile, s | Within 0.10 s | Within 0.25 s |
|---|---:|---:|---:|---:|---:|
| Always 5.80 s | 0.470 | 0.879 | 2.039 | 39/312 (12.5%) | 81/312 (26.0%) |
| Astra with three examples | 0.424 | 0.586 | 1.301 | 39/312 (12.5%) | 94/312 (30.1%) |
| Median time in the training period | 0.487 | 0.907 | 2.351 | 53/312 (17.0%) | 93/312 (29.8%) |
| Local model with one reading | 0.248 | 0.314 | 0.641 | 65/312 (20.8%) | 157/312 (50.3%) |
| Local model with motion history | 0.268 | 0.298 | 0.613 | 64/312 (20.5%) | 145/312 (46.5%) |
| History plus recent timing correction | 0.234 | 0.292 | 0.627 | 66/312 (21.2%) | 163/312 (52.2%) |

The local model had many more calibration examples than Astra. The comparison cannot rank their underlying ability. The recent correction adds the median timing residual on the last 32 earlier usable tracks. That idea followed inspection of the original timing drift.

| What the motion model gets | Exact crossing pocket | Within four | Final hit with same direction rule |
|---|---:|---:|---:|
| Early readings and its own clock | 12/312 | 109/312 | 65/312 |
| Same fitted model given the measured time afterwards | 142/312 | 309/312 | 96/312 |
| Measured crossing pocket itself | Given | Given | 98/312 |

An independent refit withheld later angles and winners and reproduced all 380 projected pockets in both versions. On the 312 clear tracks either observation bracketing the measured crossing gave 309 wide hits. We replaced the time inside the same fitted projection. It still calculated the relative angle and pocket. The jump **109 to 309** diagnoses sensitivity to timing. It does not show that anyone could know that time in advance. The local model also has its own angular errors, which helps explain why so few of the 309 were exact.

## What would a better clock buy us?

In a sensitivity test we added hypothetical, unbiased Gaussian errors to each measured crossing time. We integrated 101 equally weighted normal quantiles per spin. This deliberately grants information from the future. A real prediction error may correlate with speed or direction.

| Added timing noise, SD | Typical miss | Within four at line | Correct nearest diamond | Final hit with direction rule |
|---:|---:|---:|---:|---:|
| 0.00 s | 0.000 s | 99.0% | 91.3% | 30.8% |
| 0.05 s | 0.034 s | 99.0% | 81.3% | 30.3% |
| 0.10 s | 0.067 s | 91.2% | 68.7% | 29.2% |
| 0.20 s | 0.135 s | 63.3% | 46.8% | 27.6% |
| 0.30 s | 0.202 s | 45.7% | 33.9% | 26.3% |
| 0.40 s | 0.270 s | 35.3% | 26.2% | 25.4% |
| 0.50 s | 0.337 s | 29.1% | 21.3% | 24.9% |

Even a nearly perfect clock leaves uncertainty after crossing. The numbers in this table describe a particular model, recording and assumed error distribution. They do not give a universal threshold for making money.

## Other ways of predicting the ending

A direction-only rule used the earlier examples to find the most common nine distances for each direction. We then gave more weight to similar approaches to a radial or tangential diamond. On the 312 later clear spins, both rules scored 98 when given the actual crossing. Thirty-nine wins moved each way. With the wider 380, it was 116 versus 115. A separate speed-matching rule scored 108/380. The [controlled comparison and its uncertainty](Deflectors/Results.md) also cover speed at the alarm, a rotor-speed adjustment and alternative ways of locating the diamonds.

| Early forecasts only | All 499 later calls | Same 312 clear spins |
|---|---:|---:|
| Original crossing, direction rule | 106/499 (21.2%) | 63/312 |
| Original crossing, predicted diamond approach | 110/499 (22.0%) | 69/312 |
| Local motion, direction rule | 108/499 (21.6%) | 65/312 |
| Local motion, predicted diamond approach | 120/499 (24.0%) | 78/312 |
| Recent timing adjustment, direction rule | 123/499 (24.6%) | 78/312 |
| Recent timing adjustment, predicted diamond approach | 127/499 (25.5%) | 81/312 |

Choosing a promising variant after looking at these totals requires new footage for confirmation. [Local predictions](Local-projection.csv) distinguish rows in development from the later test. [Timing sensitivity](Clock-sensitivity.csv) preserves both confidence cutoffs.

## What to film next

1. **First, try to beat a clock.** Use a fresh session on a fixed wheel. Log the countdown or actual betting cutoff separately. Before seeing future spins, fix the alarm, comparison models and the timing target. Report every eligible call, the fraction that can be verified, errors within 0.10 s, sector accuracy and eventual wins. Compare Astra and the local baseline with the same calibration examples. Separate directions.
2. **Then isolate actual contact.** A fixed overhead view and a synchronised close side view at 120–240 fps would sample every 8–4 ms. Track the ball's centre, the rotor zero, the first loss of rim support, first diamond or miss, face struck and rebound. Use a marked ball on a controlled rig if spin needs measuring. A high frame rate improves the labels. It cannot by itself make a six-second forecast accurate.
3. **Check transfer.** Repeat on a different day and another wheel before claiming a general advantage. To detect a one-percentage-point gain over 9/37, a simple one-sided normal approximation at 5% significance and 80% power needs about 11,486 independent eligible spins for one fixed rule. Clearing the 25% payout hurdle by that small margin would need a different, larger study. One thousand spins can test large differences more readily than small ones.

## How this relates to earlier work

Small and Tse [modelled the deflector zone as a circle](https://arxiv.org/pdf/1204.6412#page=4) while discussing the real wheel’s discrete obstacles. That makes the difference between passing a line and hitting a specific surface worth testing. Arthur Robertson’s [drop-off experiment, section 5.2.1](https://arthur.sh/ArthurRobertson.pdf#page=38) reports a mean absolute error falling from 1.18 seconds to about half a second as observation length increased. His target, recordings and observation window differ from ours. The useful follow-up is a matched comparison of how much early motion history helps.

## Audit

The bundle includes the plan, anonymous requests, locked returns, mapping, crossing and geometry checks, original outcome ledger and scoring scripts. The clip, model transcripts and account details are excluded. The local study was conducted on a recording already used in the series. No outside party preregistered or replicated these results. The video reports the high-confidence slice consistently and keeps the full 974 calls for the earnings question.
