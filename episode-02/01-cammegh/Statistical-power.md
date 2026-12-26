# How much would a thousand spins tell us?

**Final update · 974 actual calls.** The threshold was 260 hits and the main rule got 234. Power at 28% was 82.7%. [See the full result](Results.md). The numbers below are the original planning estimates.

For each replay we choose nine neighbours on a 37-pocket wheel. Chance is 9/37, or 24.32%. The test asks whether the hit rate is higher than that. It assumes independent, uniformly distributed outcomes under the null hypothesis and uses an exact one-sided 5% test.

The first 24 spins have already been seen or used. If all 976 fresh spins give us valid forecasts and readable results, **261 hits** would clear the test against chance. That is a 26.74% hit rate. The required count will be recalculated from the actual number of calls.

| True hit rate | Chance the test detects it with 976 calls | First sample size reaching 80% power |
|---|---:|---:|
| 25% | 11.2% | 25,182 |
| 26% | 31.0% | 4,159 |
| 27% | 58.4% | 1,647 |
| 28% | 81.9% | 885 |
| 29% | 94.5% | 550 |
| 30% | 98.9% | 384 |
| 35% | 100.0% | 114 |

Power means the chance of detecting a real improvement of the stated size. It falls as more spins go unmeasured. Required counts jump in whole numbers, so exact power does not increase smoothly with every extra spin.

The 25% line is the break-even hit rate for nine equal stakes at standard single-zero payouts. Detecting a small improvement over chance is hard even with 1,000 calls. A result above chance can still leave uncertainty about break-even. A result below the threshold cannot rule out all possible improvements. Repeated measurements on a single wheel may be correlated.

[Exact calculations by sample size](Power.csv) · [Locked test plan](Plan.md)