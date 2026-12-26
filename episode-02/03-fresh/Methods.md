# How the 3,700-spin test was run

[Findings](Results.md) · [Original plan](Protocol.md) · [Source videos](Sessions.csv) · [Spin ledger](Eligibility.csv) · [Scored calls](Scored-calls.csv)

## What was fixed

The question was whether the method selected on the first recording would beat random nine-pocket picks across new footage. The [original experiment](https://www.youtube.com/watch?v=4i9b-zv3SKw) and [Day 33](https://www.youtube.com/watch?v=LJm92-fwzBE) were excluded. The original replies were checked against their saved mappings. They reproduce 264/974 for the selected rule, 247/974 for the simpler rule and the same selections as the earlier 71/275 run.

The plan specified a fair single-zero benchmark, sample size, eligibility and ordering rules, a fixed cutoff, two model prompts, a single nine-pocket prediction per spin, no post-cutoff changes, fixed stakes, and one pooled analysis. Hardware calibration and three labelled examples were specific to each recording. The second prompt also used the measured positions of the fixed deflectors.

## How we got 3,700

The [candidate list](candidates.json) contains 59 numbered recordings from [The Roulette Channel](https://www.youtube.com/channel/UCuJtXnBMlcx9FRvewDY90dQ), Days 11–70 except Day 33. The opening survey included 23 camera calibrations. Fifteen recordings supplied all the data needed. Their source URLs and counts are in [Sessions.csv](Sessions.csv).

| Accounting step | Spins |
|---|---:|
| Listed across 15 sessions | 4,263 |
| Set aside at the start of each session | −360 |
| No qualifying slowdown observed | −33 |
| Counter interval missing in playback | −15 |
| Ambiguous spin identity | −1 |
| Eligible | 3,854 |
| Unused reserve in the fixed order | −154 |
| **Selected, predicted and scored** | **3,700** |

Spins 1–3 in each recording were the 45 labelled examples. Spins 4–24 were reserved too. The opening footage let us calibrate the view, rotor zero, deflector positions, counter and digit shapes. On Day 24, spin 184, two possible tracks made the identity ambiguous. Playback gaps on Days 27 and 37 left some counter intervals unobserved. We kept a ledger of gaps and counter corrections. We used no invented timestamps and exchanged no committed calls.

The selection rotated through the three setups in alphabetical order. Within each setup it took the next eligible spin in day and spin order. That gives 1,234, 1,233 and 1,233 calls. Video IDs are unique. We screened the old and new measurements for repeated sequences using timing, speed, direction and phase. The [overlap check](duplicates.json) found no matching candidates after comparison. An isolated or edited repeat could still escape detection.

## When the nine were locked in

The replay cutoff was the first confirmed slowdown through 0.55 turns per second on the outer rim. After a reading above the threshold, two successive qualifying estimates had to be at or below it within one sixth of a second. The second reading set the cutoff. Removing later observations and recalculating produced the same cutoff for every selected spin. Future counter readings helped identify spin boundaries for the audit. They were absent from the forecasts.

The median measured speed at the cutoff was 0.537 turns per second. The middle 90% ran from 0.496 to 0.549. This threshold is an estimate from video, with occasional late readings. We kept all qualifying decisions, including 642 speed flags, 12 counter flags, 9 timing flags and 7 interruption flags. Flags overlap. Most speed flags were rotor estimates above 0.37 turns per second, within the estimator’s allowed range. Two ball estimates were below 0.35. We cannot certify the rim position on every individual frame, a live betting deadline or the time a real system would need.

For each session, a shuffle with seed 106317 assigned cases to balanced batches of at most 124. The model saw seven test fields per case, plus a temporary case index. These were direction, ball angle, rotor zero angle, fractional pocket offset, ball speed, rotor speed and estimated slowdown. The model received no test winning numbers, later motion, actual timestamps, recording identifiers, spin numbers or video. Training and test rows were separated in every prompt.

The two independent prompts ran in isolated, read-only OpenAI sessions using **gpt-6.3-astra** at high reasoning effort. All 80 batches returned valid responses. We checked provider, model, absence of tool calls, schemas and case coverage. The archive retains the anonymised prompts and replies. The provider logs stay local, with hashes in [provenance.json](provenance.json). This measures the tracker and prompts working together. It does not measure the contribution of AI alone.

1. The first prompt supplied **M**, the estimated travel in pocket positions from the cutoff to the first inward crossing of a circle roughly 93% of the rim radius.
2. The second supplied **B**, the remaining travel to capture, allowing for the predicted approach to fixed deflectors. It also supplied an estimated time and angle. Those never replaced the original estimate of M. The model did not receive the actual crossing.
3. Start at the pocket under the ball at the cutoff. Advance M + B places in the ball’s direction relative to the wheel, wrapping around the 37 positions. Select that centre and four neighbours on either side in physical wheel order.
4. A hit returns 36 including the stake for one winning number. With nine chips down the net is +27 on a hit and −9 on a miss. All figures are hypothetical.

## How the answers stayed separate

These are local timestamps in Sydney time (UTC+11). The files give a hash trail, without external registration or an independent timestamping service. Blinding applies to the model. Source descriptions were publicly visible to the researcher.

| Milestone | Date | Local time | Record |
|---|---|---|---|
| Protocol and original method fixed | 21 Dec 2026 | 08:05:28 | [Plan](plan-lock.json) |
| Sample, prompts and case maps fixed | 21 Dec 2026 | 22:22:22 | [Inputs](input-lock.json) |
| All model replies and nine-pocket forecasts fixed | 22 Dec 2026 | 00:26:16 | [Predictions](predictions-lock.json) |
| All 3,700 outcomes checked and fixed | 22 Dec 2026 | 00:28:58 | [Outcomes](labels-lock.json) |
| Final tables and analysis fixed | 22 Dec 2026 | 00:29:23 | [Scores](scores-lock.json) |

The counter crop was processed separately from the outcome history. We opened test history for transcription after the forecast lock. There were 3,679 direct readings and 19 further visual confirmations. Two results came from a later appearance in the history after playback gaps on Day 37. Spin 287 was 1, a hit. Spin 290 was 31, a miss. Even if both were wrong the total could only move to 904–906. In total 60 uncertain or difficult readings received a visual check. Repeated readable appearances agreed, as did the closest digit match from another recording for each spin. These consistency checks do not guarantee error-free transcription.

## Planned test and uncertainty

Under the fair independent benchmark the hit count has a binomial distribution with 3,700 trials and success probability 9/37. The one-sided 5% critical count is 944. Only if that passed would we test the 25% break-even benchmark at 969 hits. The first test failed. The break-even tail stored automatically in [Summary.json](Summary.json) is a diagnostic only. We calculated two-sided 95% Clopper–Pearson intervals.

The standard deviation under chance is about 26 hits. The observed five-hit surplus is small compared with that variation. Treating the 15 sessions as clusters gives a wider, approximate 95% interval of 22.75–26.17% using a session-level standard error and 14 degrees of freedom. The adjacent hit correlation was −0.013 over 3,666 neighbouring pairs. Repeated hardware and the small number of sessions limit both checks. Omitting one session at a time gave 24.147–24.986%. By ball direction the counts were 444/1,852 anticlockwise and 461/1,848 clockwise. The first and second parts of the recordings gave 468/1,942 and 437/1,758 respectively. These splits are descriptive.

The best setup’s single-group upper tail against chance was 0.039802. Comparing three setups gives a conservative adjusted value of 0.119406. Pearson’s comparison of the three rates gives χ² = 4.259, 2 degrees of freedom, p = 0.1189. Both comparisons are exploratory. The paired comparison in [the report](Results.md) also came after scoring. It reuses the first prompt’s saved B in place of the second prompt’s B, keeping M, the cutoff and all 3,700 spins unchanged. Neither comparison alters the planned score.

## Session results

| Recording | Hits / calls | Net chips |
|---|---:|---:|
| [11](https://www.youtube.com/watch?v=euYiJZTXW3c) | 77 / 271 | +333 |
| [12](https://www.youtube.com/watch?v=vykbQMpTmgw) | 75 / 269 | +279 |
| [13](https://www.youtube.com/watch?v=7LvwLX35gkQ) | 62 / 252 | −36 |
| [14](https://www.youtube.com/watch?v=p4EzOGl9tHI) | 75 / 275 | +225 |
| [15](https://www.youtube.com/watch?v=2w-gIVMZTds) | 38 / 166 | −126 |
| [23](https://www.youtube.com/watch?v=4XYqJEFkPdc) | 72 / 276 | +108 |
| [24](https://www.youtube.com/watch?v=iKY8vQCprGU) | 67 / 254 | +126 |
| [25](https://www.youtube.com/watch?v=m3JOeJLSwG0) | 41 / 242 | −702 |
| [26](https://www.youtube.com/watch?v=rJ1bYVB-fIQ) | 65 / 272 | −108 |
| [27](https://www.youtube.com/watch?v=VRvUAEUox0g) | 45 / 190 | −90 |
| [34](https://www.youtube.com/watch?v=viX3IZMWQaM) | 59 / 256 | −180 |
| [35](https://www.youtube.com/watch?v=0B_oV2kPezA) | 57 / 247 | −171 |
| [36](https://www.youtube.com/watch?v=EJ4wDYZG2cc) | 69 / 253 | +207 |
| [37](https://www.youtube.com/watch?v=T0nV1ugYEYc) | 55 / 255 | −315 |
| [38](https://www.youtube.com/watch?v=gpmMtRax6_g) | 48 / 222 | −270 |

## Reproduce the score

Run `python reproduce.py` from its folder. Python 3.9 or later is sufficient. Leave [Evidence.zip](Evidence.zip) zipped. The script checks the included hashes, selection order, shuffled case keys, prompt measurements and replies. It rebuilds each nine-pocket arc and compares it with the separately saved result. It also recomputes the binomial tails using integer arithmetic, the illustrative power calculation, setup comparison, paired results and session omissions. No network or model call is required.

The original statistical analysis runs with `python statistics3700.py` and requires NumPy and SciPy. The first local scoring run wrote and locked the output files before a missing import interrupted the terminal summary. Replaying the sealed code with the import available reproduced identical files. The independent verifier also agreed on all 3,700 calls.

The package covers the audit from measured inputs and transcribed labels to the final scores. The source videos, local image masks, full frame measurements and provider logs are outside the package. Their local references may appear in the lock records. A new model run can produce different forecasts.
