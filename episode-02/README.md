# No More Bets · Episode 2 · Pick Your Nine

[Watch Episode 2 · Can AI Beat Roulette? We Tested 3,700 More Spins](https://www.youtube.com/watch?v=SQuv6AFFcpQ)

Could Astra pick the right stretch of a roulette wheel while the ball was still on the rim?

We chose a rule that won 264 times on our first recording. When we took it to **3,700 fresh spins**, it won **905** times. Picking nine pockets at random would average **900**. It took **925** wins to get our chips back. We finished **720 paper chips down**.

[Read the results](03-fresh/Results.md) · [Inspect every pick](03-fresh/Scored-calls.csv) · [Check the plan](03-fresh/Protocol.md) · [Find the recordings](03-fresh/Sessions.csv)

![Distribution of wins for random picks with 900 expected, 905 observed and 925 needed to break even](03-fresh/Scoreboard.jpg)

## Check one spin yourself

Open [the scored calls](03-fresh/Scored-calls.csv) and find `order` 14. It’s [Day 11](https://www.youtube.com/watch?v=euYiJZTXW3c&t=742s), spin 29. We used the ball and wheel measurements at 742.04 seconds. The saved picks run in wheel order.

| Estimate | Nine pockets | Winner |
|---|---|---|
| Simpler | 4 · 21 · 2 · 25 · 17 · 34 · 6 · 27 · **13** | Miss |
| With the extra question | **19** · 4 · 21 · 2 · 25 · 17 · 34 · 6 · 27 | 19 |

Now try order 25, [Day 23](https://www.youtube.com/watch?v=4XYqJEFkPdc&t=816s), spin 33. The second guess left out 4. The ball landed on 4.

These were the first gain and the first loss in test order. We **compared the two sets after scoring**. The extra question picked up 182 wins and gave up 193. The simpler version finished on 916. Both fell short of 925. That question changed the instructions about timing and angle as well as deflectors, so the difference cannot tell us what a diamond did to a particular ball.

## Find a claim in the film

| Time | What to check | Records |
|---|---|---|
| [00:19](https://www.youtube.com/watch?v=SQuv6AFFcpQ&t=19s) | The laptop got 38 exact hits with a hand-picked moment and 12 when it had to choose its own moment at least 0.30 s early. | [Episode 1](https://github.com/whattheshtuki/no-more-bets/blob/main/README.md) · [Original results](https://github.com/whattheshtuki/no-more-bets/blob/main/results.csv) |
| [00:41](https://www.youtube.com/watch?v=SQuv6AFFcpQ&t=41s) | We made our own cutoff as the ball slowed through 0.55 turns per second. The real betting deadline is unknown. | [Cutoff readings](01-cammegh/Trigger-audit.csv) · [Method](01-cammegh/Method.md) |
| [01:05](https://www.youtube.com/watch?v=SQuv6AFFcpQ&t=65s) | Spin 970 finished in zero. Our first rule picked nine centred on 11 and missed. We chose this example after scoring to illustrate zero. | [First rule and results](01-cammegh/All-spins.csv) · [Spins 970 and 77](01-cammegh/Calls.csv) |
| [01:11](https://www.youtube.com/watch?v=SQuv6AFFcpQ&t=71s) | Of 1,000 spins, we set aside 24 and could not read two. That left 974 scored calls. | [Eligibility](01-cammegh/All-spins.csv) |
| [01:36](https://www.youtube.com/watch?v=SQuv6AFFcpQ&t=96s) | Spin 77. Astra said 6.13 s. We measured 7.20 s. Both put pocket 6 at the ring. The ball finished on 2, outside the nine centred on 29. | [Crossing and ending ledger](01-cammegh/Calls.csv) · [Replay coordinates](01-cammegh/Crossings/replay.csv) |
| [02:02](https://www.youtube.com/watch?v=SQuv6AFFcpQ&t=122s) | Of 617 clear crossings, 84 times were within 0.10 s. Always saying 5.80 s scored 92. The original location guess was exact 15 times and within four pockets 194 times. | [Timing results](01-cammegh/Read-me.md) · [How we measured the line](01-cammegh/Crossings/Method.md) |
| [02:20](https://www.youtube.com/watch?v=SQuv6AFFcpQ&t=140s) | The first half had 117 hits in 312 clear crossings and the second had 77 in 305. These are crossing locations, before the bounce. | [Crossing scores](01-cammegh/Crossings/crossing-scores.csv) |
| [02:55](https://www.youtube.com/watch?v=SQuv6AFFcpQ&t=175s) | 974 calls on one recording. Counting on 17 won 234 times. Letting Astra estimate both distances won 247. The extra prompt won 264. | [First test](01-cammegh/Results.md) · [All 1,000 spins](01-cammegh/All-spins.csv) · [Extra prompt](01-cammegh/pass2/requests/batch01/forecast.txt) |
| [03:35](https://www.youtube.com/watch?v=SQuv6AFFcpQ&t=215s) | The nearest projected diamond matched on 110 clear spins. Both versions won 30 of those. Actual contact is unknown. | [All measurements](01-cammegh/Calls.csv) · [Other deflector tests](01-cammegh/Deflectors/Results.md) |
| [03:56](https://www.youtube.com/watch?v=SQuv6AFFcpQ&t=236s) | The second wheel had 12 diamonds. Of 300 spins, we set aside 24 and missed one reading. The last spin landed on 20. | [Plan](02-klaus/Plan.md) · [Scored calls](02-klaus/Calls.csv) · [Results](02-klaus/Results.md) |
| [04:37](https://www.youtube.com/watch?v=SQuv6AFFcpQ&t=277s) | On the second recording we had 71 wins on 275 calls, up 81 chips. Three fewer wins would leave us 27 down. | [Plan](02-klaus/Plan.md) · [Scored calls](02-klaus/Calls.csv) · [Results](02-klaus/Results.md) |
| [04:52](https://www.youtube.com/watch?v=SQuv6AFFcpQ&t=292s) | We left both earlier recordings out of the fresh test. We kept the rule that won 264, then locked the picks across 15 more sessions. | [Protocol](03-fresh/Protocol.md) · [4,263 eligibility decisions](03-fresh/Eligibility.csv) · [Saved predictions](03-fresh/predictions.csv) |
| [05:15](https://www.youtube.com/watch?v=SQuv6AFFcpQ&t=315s) | We gained 182 wins and gave up 193. The simpler prompt scored 916 to the locked rule’s 905. | [Scored calls](03-fresh/Scored-calls.csv) · [Paired comparison](Power.md) |
| [05:45](https://www.youtube.com/watch?v=SQuv6AFFcpQ&t=345s) | One chip on each of nine pockets costs nine. A hit returns 36 including the winning chip. The balance was 36 × 905 − 9 × 3,700 = −720. | [Score table](03-fresh/Scored-calls.csv) · [Calculations](03-fresh/reproduce.py) |
| [06:06](https://www.youtube.com/watch?v=SQuv6AFFcpQ&t=366s) | Random nines would do at least as well about 43 times in 100. For a real hit rate of 264/974 the chance of detecting a profitable edge would be about 90%. At 25.5% it would be about 17%. | [Assumptions and thresholds](Power.md) · [Recalculate](Check-power.py) |
| [06:25](https://www.youtube.com/watch?v=SQuv6AFFcpQ&t=385s) | The setup without a crossbar finished ahead. We singled it out after seeing three results. Any follow-up should name the setup in advance. | [Setup comparison](03-fresh/Results.md#one-setup-finished-ahead) · [Sessions](03-fresh/Sessions.csv) |

**Additional check outside the film.** A separate [local model](01-cammegh/refit.py) trained on 376 readable spins through spin 500. On 312 clear crossings from spins 501–1,000, it landed within four pockets 109 times. Giving it the actual crossing time raised that to 309. This [hindsight comparison](01-cammegh/Local-projection.csv) uses a different set of 312 from the first half in the film, which covers spins 25–512. It was never used to score the wagers.

## Run the checks offline

Download and extract the repository. Open a terminal inside `episode-02` with Python 3.10 or later. Keep [Evidence.zip](03-fresh/Evidence.zip) zipped.

```sh
python check_episode.py
```

The [checker](check_episode.py) verifies [file hashes](SHA256SUMS), matches anonymous cases to saved motion rows, rebuilds the nine pockets from each pair of answers and scores the outcomes. It then runs the [fresh test verifier](03-fresh/reproduce.py), including eligibility, all 80 request and reply pairs, the control comparison, chance calculations and the two examples. It requires no internet access, account or model call.

To check just the main result, run `python 03-fresh/reproduce.py`. To read an input, open [the first request](01-cammegh/pass1/requests/batch01/forecast.txt), [its reply](01-cammegh/pass1/answers/batch01.json) and [the case mapping](01-cammegh/pass1/analysis/key.json). The newer requests and replies are grouped by recording and pass inside Evidence.zip.

### Optional motion checks

With NumPy and SciPy installed, the following commands replay the cutoffs on the first two recordings, refit the local model and recalculate the fresh statistics. Tested with Python 3.12, NumPy 2.5.5 and SciPy 1.18.1.

```sh
python -B 01-cammegh/pass1/replay.py
python -B 02-klaus/replay.py
python -B 01-cammegh/refit.py
python 03-fresh/statistics3700.py
python Check-power.py
```

The first two truncate each numerical track at the call and check that the cutoff still fires. The refit verifies the stored location estimates made with predicted time and measured time. The [fresh study](03-fresh/Methods.md) starts with saved motion measurements and outcome readings. It does not include the full camera tracks.

## Which forecasts came from Astra?

The local tracker measured the motion. Two prompts went to Astra 6.3 for every scored spin. Local code converted the estimates to nine neighbouring pockets, checked the results and calculated returns. The 234-win rule took Astra’s crossing pick and added a fixed 17 pockets. The 247-win rule used the first prompt’s travel estimate. The 264-win rule kept the original crossing pick and used the second prompt’s travel estimate. The supplementary 109 versus 309 comparison used a separate local timing model.

| Recording | Scored spins | Batches per prompt | Total batches |
|---|---:|---:|---:|
| First | 974 | 8 | 16 |
| Second | 275 | 3 | 6 |
| Fresh sessions | 3,700 | 40 | 80 |

We matched the [102 batch records](forecast-audit.csv) to the saved prompts and answers. Each local session log identified OpenAI and `gpt-6.3-astra` and contained the corresponding reply. This covers 4,949 spins and 9,898 estimates across the two passes, counted once per case per pass. The CSV records SHA-256 digests of the prompts, answers and private logs. For study 3, the directories refer to the contents of [Evidence.zip](03-fresh/Evidence.zip). These are local records, without a provider signature.

## How to interpret the evidence

* **What was blind?** Astra received three labelled examples, then shuffled motion rows. Test winners were withheld from the forecaster. Researchers had studied the first recording and could see public descriptions. The first 264 was the best of several approaches. The original planned score was 234.
* **What was fixed?** The local plans and saved answers let you compare the records with their hashes. These records are local. They cannot independently establish when a file first existed or who had seen an outcome. There was no external preregistration. Some original lock entries refer to private capture and processing files. The release manifest covers the public copy.
* **What did the model do?** Pass one estimated the pocket at the crossing and also gave a simpler estimate of the remaining travel. The locked rule uses the first estimate plus the second pass’s remaining travel. That prompt also asked for time and angle. We never fed it a measured test crossing. The clock experiment that used future information was a separate local model.
* **What did we learn?** Under independent fair spins, about 43 in 100 experiments with random nines would get at least 905 wins. The 95% interval for the hit rate is 23.08% to 25.88%. This experiment did not establish a repeatable advantage. A small effect remains possible. A common recording source, measurement errors, dependence between spins and setup selection all limit the conclusion.
* **What can you verify?** You can check the saved calculations and compare individual spins against the source recordings. We cannot recreate the hosted model or independently authenticate a provider session from a reply. The videos, camera masks, account logs, production assets and voice recordings stay outside this release. Repeating a prompt can give a different answer.

## Credits

Paul narrated the film. ChatGPT helped write the tracking and scoring software, check the results, develop the script and make the animations. OpenAI’s Astra 6.3 supplied the saved forecasts. The five Episode 2 endings use actual outcomes for spins 970 and 77 on the first wheel, spin 300 on the second wheel, and spins 29 and 33 on days 11 and 23. The drawings follow the available measured positions and approximate the paths through gaps. The exact impacts, sounds and replay pacing are illustrative. None of these reconstructions entered the forecasts. All wagers were on paper.

The Roulette Channel supplied the publicly viewable recordings through its [1,000-spin special](https://www.youtube.com/watch?v=4i9b-zv3SKw), [Day 33](https://www.youtube.com/watch?v=LJm92-fwzBE) and [15 further sessions](03-fresh/Sessions.csv). The earlier [pause-button episode](https://www.youtube.com/watch?v=Soglvhu5Z_Y) used RouletteVision material by Asier López and Philippe Rémy. Rights to the source recordings remain with their respective owners.
