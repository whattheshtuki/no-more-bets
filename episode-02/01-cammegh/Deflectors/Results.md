# Can we learn anything from the nearest deflector?

**The strongest clue in this test was the pocket under the ball when it crossed the line.** On the same 380 spins, one simple way of estimating the rest of the journey hit 81 times using Astra's early forecast of that pocket. Give it the pocket measured later in the footage and it hit 116 times. Then tell it where the deflectors were and it hit 115.

A hit means that the winner fell in a group of nine consecutive pockets. A uniformly random group would hit about 92 times in 380 attempts. The two larger scores require a view into the future. None of the tests here establishes a betting edge.

## Keeping everything else the same

We learnt how many places the ball typically moved from crossing to capture, counting around the wheel in its original direction. The winning number tells us the distance modulo 37. Complete extra laps are invisible. With 376 usable examples from spins 25–500, we chose the group of nine distances that covered the most examples in each direction. Its centre was 13 pockets on anticlockwise spins and 21 on clockwise spins. These settings were then fixed.

| Information used | Hits on the same 380 later spins | Rate |
| --- | ---: | ---: |
| Early crossing forecast from Astra, then the direction rule | 81 | 21.3% |
| Crossing measured in the footage, then the direction rule | 116 | 30.5% |
| Measured crossing, then a rule favouring similar approaches to a deflector | 115 | 30.3% |
| Original Astra forecast of both parts, for context | 96 | 25.3% |

The first two rows isolate the starting pocket. This comparison was calculated after the deflector test. Using the measured pocket gained 90 hits and lost 55. The difference was +9.2 percentage points, with a 95% block bootstrap interval from +2.2 to +16.2. Using a fixed 17-position shift instead gave 80 early and 109 with the measured pocket. The results suggest the starting pocket is worth measuring well. They do not prove how much of the error comes from timing, camera angle or the rotor.

## What did the diamonds add?

Eight fixed deflectors are visible in a median of 69 camera images. The four radial diamonds alternate with four tangential ones. See  and [measured centres](centres.csv). The forecast gives extra weight to earlier spins that approached the same type of diamond from a similar angle. This preserves the difference between arriving just before and just after a diamond. The alternative changed the sector centre on 314 of the 380 spins.

It gained 43 hits and lost 44, a difference of −0.26 percentage points. The one-sided paired sign test gave p = 0.585. The 95% interval from 20,000 resamples in blocks of 40 spin numbers ran from −5.06 to +4.49 points. On 312 high-confidence cases the two methods each hit 98 times, with 39 gains and 39 losses. Changing the assumed geometry gave 114 hits with equally spaced marks or 113 using the uncorrected camera coordinates. The broader absolute-angle comparison gave 109. The smoothed log score changed by −0.015 nats per spin. We saw no reliable gain from the geometry tested.

The camera shows a ball above a sloping surface. A projected centre is an approximation. The nearest diamond when the ball crosses the line could be behind the ball, and its next impact could happen much later. We did not identify which diamond the ball struck, whether it missed them all, or its spin about its own axis. Tracking a real first contact at higher frame rate is a separate experiment.

## Did speed help?

This follow-up reused the later cases after we knew the overall phase results. We weighted the examples by similarity in ball and rotor speeds. As a separate physics check we adjusted the predicted distance for how many extra pockets a faster rotor would move over a fitted interval. The interval was learnt only on the first half.

| Starting pocket | Speeds | Spins | Direction only | Similar speeds | Rotor correction |
| --- | --- | ---: | ---: | ---: | ---: |
| Measured | Around the crossing | 380 | 116 | 108 | 110 |
| Measured | At the earlier alarm | 380 | 116 | 105 | 120 |
| Early Astra forecast | At the alarm | 380 | 81 | 77 | 87 |
| Early Astra forecast | At the alarm, all eligible later spins | 499 | 106 | 93 | 110 |

The first row uses frames around the line, including later frames for speed estimation. The second still uses a later measured pocket. The last two rows use early inputs throughout prediction. On all 499, the rotor adjustment gained 43 and lost 39 against the local direction rule, with a difference of +0.80 points and a block interval from −2.00 to +3.41. About 121 hits would be expected by chance. For context, Astra's original two-stage predictions scored 126 and the original simple control scored 123 on those same 499. There is no clear speed improvement here.

## Audit trail

This is exploratory work on a single previously studied recording. The later half was held out for fitting these rules. We used every later call with a high or medium quality measured crossing in the matched tests. Of 499 eligible later calls, 119 lacked that level of tracking quality. Readable spins can differ systematically. Intervals quantify variation within this recording and do not cover changes of wheel, operator or camera.

[Plan.md](Plan.md) and [Speed-plan.md](Speed-plan.md) describe the comparisons. See [summary.json](summary.json), [speed_summary.json](speed_summary.json) and [matched.json](matched.json) for counts and intervals.
