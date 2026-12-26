# What 3,700 spins could detect

We tested the rule once on 3,700 fresh spins. We used an earlier result of 264/974 as a **what-if scenario**. Because this was the best of several ideas on the first recording, we shouldn’t assume it was the true win rate there.

| Question | Hit count in 3,700 |
|---|---:|
| What would random nines average? | 900 |
| What did the diamond prompt score? | 905 |
| What did the simpler prompt score? | 916 |
| How many return all stakes? | 925 |
| How many make a paper profit? | 926 or more |
| How many clear the planned test against random picks? | 944 or more |
| How many clear the planned test against break-even? | 969 or more |

The [original plan](03-fresh/Protocol.md) uses two one-sided 5% exact binomial tests in sequence. We had to clear chance first. With 905 hits, the second test was never triggered. The 969 threshold is how we calculated the hypothetical chance of detecting a profitable edge in repeats. Making a small profit on one run takes fewer wins than showing convincing evidence of long-run profitability.

| Assumed stable hit rate | Average hits | Chance of reaching 944 | Chance of reaching 969 |
|---|---:|---:|---:|
| Random nine, 9/37 | 900 | 4.8% | 0.46% |
| Break-even, 25% | 925 | 24.1% | 5.0% |
| Small profit, 25.5% | 943.5 | 49.9% | 17.3% |
| First rate, 264/974 | 1,002.9 | 98.6% | 89.9% |

Each probability uses the binomial upper tail for the corresponding threshold at the specified true rate. At 25.5% the expected return on the total stake is 2%. The observed 905/3,700 is 24.46%, a paper loss of 720 chips. The exact two-sided 95% interval is 23.08% to 25.88%. The [session-based check](03-fresh/Methods.md) gives a wider approximate range of 22.75% to 26.17%. These calculations assume recorded calls are representative. The exact tests also assume independent spins with a common hit probability. Outcomes can differ between sessions or wheels.

### The two light boards ask different questions

* **43 in 100** is how often random guessing would score 905 or more. It does not assign a probability to the hypothesis of no edge.
* **90 or 17 in 100** is how often the planned test would clear 969 wins if an edge of that size actually existed. These are rounded mathematical probabilities. No extra 100 trials were run.

### What changed with the extra prompt

The two sets had an average of **7.17 of nine pockets in common**. On 948 spins the nine were identical. On 1,286 spins just one pocket changed. The win or loss stayed the same on 3,325 spins, with 723 common wins and 2,602 common misses. The 375 different outcomes split 182 to 193. The exploratory two-sided exact paired test gives p ≈ 0.606. These numbers compare the two forecasting methods on the same spins. They cannot isolate the effect of the diamonds, because the instructions about time and angle changed too.

A separate [local check](01-cammegh/Deflectors/Results.md) illuminates the problem. On 380 later spins of the first recording, a simple direction rule got 81 wins starting at Astra’s predicted crossing pocket. Substituting the actual crossing pocket raised that to 116. Matching similar approaches to diamonds gave 115. Both 116 and 115 used later information. Neither score is a blind betting result. On the 312 clearest cases, the last two rules each scored 98.

Possible explanations include errors before the ball reaches the ring, poor information about which surface the ball strikes, and an approach model too coarse to make use of the physical effect. Some first-recording improvement may have come from selecting the best method after seeing several scores. We haven’t established how much each contributed.

[Saved result table](03-fresh/Scored-calls.csv) · [Prompt archive](03-fresh/Evidence.zip) · [Recalculation code](Check-power.py) · [Results of this check](Check-power.txt) · [NIST on effect size and power](https://www.itl.nist.gov/div898/handbook/prc/section2/prc242.htm)

The check runs locally with Python and SciPy from the episode-02 directory. It makes no model call.
