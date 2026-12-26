# We ran the whole recording

**Our main prediction hit 234 times in 974 fresh calls. Guessing would average 237.** We found no reliable edge on this recording. A small advantage is still possible. The result does make a large, consistent gain from this particular method look unlikely.

![Observed hits in gold and the 5% cutoff in red on the distribution of hits from guessing](Scoreboard.jpg)

## Where the thousand spins went

We followed [The Roulette Channel’s 1,000 physical spins](https://www.youtube.com/watch?v=4i9b-zv3SKw), in order. Three spins taught the system the camera setup, we had already seen the answer to spin 14, and 20 were in our earlier pilot. That left 976 new attempts. We checked every one.

The ball had to be on the rim, visibly slowing through the agreed speed. The old 0.36 turns per second rule produced **zero confirmed calls**. At the earlier speed of 0.55 we got **974 out of 976**, or 99.8%. On spins 481 and 841 the tracker never gave us a reliable reading above 0.55 before it saw slower ones. We left them blank. All 974 forecasts were locked before we decoded the board.

The pilot had five hits from 20. If you simply want every eligible call, that makes **239 hits from 994** on the main rule. The statistics below use only the fresh test, keeping the pilot separate.

## What we asked Astra

Imagine a pointer attached to the wheel. At the instant we stop watching, it points at the pocket under the ball. How many spaces will the ball travel past that pointer before it comes off the rim and crosses an imaginary line inside it? Then how many more before it settles?

We gave Astra 6.3 the positions and speeds of the ball and wheel, the direction, a measure of slowing and three earlier examples. For the main test Astra estimated the first distance. We added the same 17 spaces as in the pilot for the rest of the trip. We marked that pocket and the four on either side. Only the final winning pocket counted.

| Prediction on the same 974 calls | Hits | Hit rate | Random average | One-sided p |
|---|---:|---:|---:|---:|
| **Main · Astra to the line, then 17** | **234** | **24.02%** | **236.9** | **0.598** |
| Astra estimates both distances | 247 | 25.36% | 236.9 | 0.236 |
| Simple rule · 28 spaces, then 17 | 244 | 25.05% | 236.9 | 0.310 |
| Wider version of the main pick · 19 pockets | 481 | 49.38% | 500.2 | 0.896 |

The simple rule starts under the ball too. It takes the middle value from the three example distances and uses it every time. The comparisons were specified in advance. Only the first row decides the main test. Each row uses the same spins, so these scores cannot be added together.

## Hang on, didn’t 247 win money?

Yes, on paper. Imagine one chip on each of nine pockets. With a standard 35-to-1 straight-up payout a hit brings back 36 chips including the winning chip. A miss brings back none. Across the run we would put down 8,766 chips. At 247 hits we get 8,892 back, **126 ahead**. The simple rule ends 18 ahead. The main rule ends 342 down.

Now imagine repeating the experiment with nine random picks on a fair wheel. About **one run in four** would get at least 247 hits just by luck. And comparing Astra’s two-distance version directly with the simple rule, Astra alone got 174 right while the simple rule alone got 171 right. That three-hit difference is too small to tell them apart.

Chance averages **237** hits. **244** is the first whole number that puts us ahead on this particular run. At **260** hits, guessing would do that well less than 5% of the time. Evidence for beating the 25% break-even rate itself would require **267** at the same one-sided threshold. None of the nine-pocket methods reached either statistical threshold.

## What if we’d stopped halfway?

![The first 487 calls end 369 hypothetical chips up. The same method finishes 342 down after 974.](Halfway.jpg)

The main rule got 132 right in the first 487 calls and just 102 right in the next 487. Same target, same instructions, same scoring. We noticed this split after the test. It shows why the length of the run matters. It cannot tell us why the two halves differed. Tracking was patchier later on. Restricting the analysis to 734 cleaner tracks gave us 183 hits, or 24.93%.

## How much could we have missed?

For the main rule the exact 95% interval is **21.37% to 26.84%**. That includes both chance (24.32%) and break-even (25%). A true 28% hit rate lies outside that interval for the main rule. The separate 247-hit result has its own wider-reaching interval of 22.65% to 28.21%.

| If the true nine-pocket hit rate were… | Chance of detecting it above 9/37 with 974 calls |
|---|---:|
| 25% | 11.9% |
| 26% | 32.2% |
| 27% | 59.7% |
| 28% | 82.7% |
| 30% | 98.9% |

These calculations assume independent calls and a fair-wheel comparison. We also shuffled the winners among nearby spins 20,000 times. That keeps the local mix of numbers but breaks the match between a spin and its ending. The main picks averaged 237.2 hits that way. About 61% of the shuffles equalled or beat the real 234.

**This result applies to this camera, this session and this method.** We tested a preselected on-rim speed using recorded frames. The recording gives us no verified dealer deadline. We did no live timing or wagering. A better tracker or many more training examples might change the answer. If the aim is to detect a true 26% hit rate with around 80% power, plan for roughly 4,200 independent usable calls plus separate training. To distinguish 25% from 24.32% takes about 25,200. Neither calculation establishes profitability.

[How we did it](Method.md) · [All 1,000 rows](All-spins.csv)
