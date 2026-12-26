# Five wins above chance, twenty short of breaking even

**Astra 6.3 won 905 times in 3,700 fresh spins.** Random picks would average 900. We needed 925 just to get our chips back. The approach that won 264 times on the first recording **didn’t show a repeatable edge across these recordings**.

We used 15 more sessions from [The Roulette Channel](https://www.youtube.com/channel/UCuJtXnBMlcx9FRvewDY90dQ), with three visible wheel setups across two makes. We kept the earlier results separate. All bets were on paper. The plan and the nine pockets for every spin were locked locally before scoring.

![Mechanical scoreboard showing 900 random hits on average, 905 for Astra and 925 to break even](Scoreboard.jpg)

## Why five extra wins can still lose money

Imagine putting a chip on each of nine neighbouring pockets every spin. Four spins cost 36 chips. One hit returns 36 including the winning chip. So **one hit in four** gets your money back. Nine pockets out of 37 give you slightly less than that by chance.

| Over 3,700 spins | Hits | Hit rate | Net chips |
|---|---:|---:|---:|
| Random average | 900 | 24.32% | −900 |
| Astra with the locked rule | **905** | **24.46%** | **−720** |
| Break-even | 925 | 25.00% | 0 |

In total we put down 33,300 paper chips and got 32,580 back, a loss of **2.16%**. A profit would have taken 926 hits. A convincing result against chance needed at least **944** under our [advance plan](Protocol.md).

If we ran 100 equally long experiments picking nine pockets at random, about **43 would do this well or better**. That’s the gold part of the chart. The exact one-sided probability is 0.4303 assuming independent fair spins. Our 95% interval for the hit rate is **23.08% to 25.88%**. Both chance and break-even fit comfortably inside it.

## Did more spins help?

Yes. We’d tried several ideas on the [first recording](https://www.youtube.com/watch?v=4i9b-zv3SKw) and kept the one that got 264 out of 974, or 27.10%. If that rate held across these setups, we’d expect about **1,003 wins**. We got 905. The [other earlier recording](https://www.youtube.com/watch?v=LJm92-fwzBE) contributed another 71 out of 275, also left out of this test.

With independent spins, this test had a **98.6%** chance of clearing 944 if 27.10% were the true rate everywhere. At exactly 25%, that chance falls to **24.1%**. So the experiment was good at checking whether the original result travelled. It was much less able to detect a small improvement over random guessing.

## One setup finished ahead

| Setup | Days | Hits | Rate | 95% interval | Net chips | Return |
|---|---|---:|---:|---:|---:|---:|
| [Cammegh without centre crossbar](https://www.youtube.com/watch?v=euYiJZTXW3c) · 8 deflectors | 11–15 | 327 / 1,233 | 26.52% | 24.07–29.08% | +675 | +6.08% |
| [Cammegh with crossbar](https://www.youtube.com/watch?v=m3JOeJLSwG0) · 8 deflectors | 23–27 | 290 / 1,234 | 23.50% | 21.16–25.97% | −666 | −6.00% |
| [Klaus with crossbar](https://www.youtube.com/watch?v=0B_oV2kPezA) · 12 deflectors | 34–38 | 288 / 1,233 | 23.36% | 21.02–25.82% | −729 | −6.57% |

![Three hit rates with confidence intervals overlapping the 25% break-even line](Setups.jpg)

The only profitable setup **looks like the one we started on**. Three of its five sessions made money. That’s the most interesting lead in the data.

There’s a catch. We’d agreed to judge the full 3,700. Looking at three groups gives us three opportunities to find an impressive result. The best group’s one-sided probability against random guessing is 0.0398 viewed alone, or **0.1194 after a three-way Bonferroni correction**. Its interval includes both chance and break-even. A separate comparison of all three rates also falls short of strong evidence that the setups differ.

The crossbar is a handy way to recognise the setup on camera. We have no evidence it caused the difference. The operator, camera, ball, wheel and time period could all matter. The recordings don’t establish three distinct physical units.

## Did asking about the deflectors help?

Astra made two estimates at the **same cutoff**. First, which pocket would be under the ball when it crossed our line? Second, how much further would it travel before settling, allowing for the way it might approach the deflectors? Our rule combined the two. We never gave it the actual crossing on a test spin.

The first prompt also supplied a simpler estimate of that second distance. After scoring, we compared those saved answers on the very same spins. This was an extra check, outside the planned test.

| What happened | Spins |
|---|---:|
| Both got it right | 723 |
| Only the version considering the deflectors got it right | 182 |
| Only the simpler version got it right | 193 |
| Both missed | 2,602 |

The extra prompt went from **adding 17 hits** on the original recording (247 to 264) to **losing 11** on fresh footage (916 to 905). We have no clear evidence that the extra step helped. This comparison also changed how we asked about time and angle, so it can’t isolate the effect of the deflectors themselves.

## Could one bad day explain it?

The worst session was Day 25. Take that entire recording out and we’re at 864 out of 3,458. That’s still just below 25%. We repeated the check for all 15 days in turn. Every time, the remaining spins finished below break-even.

## What I’d do next

I’d make the setup without the crossbar the **only** question for another test. Keep the method unchanged and commit to the recording list and sample size before seeing any more results. Ideally confirm which physical wheels were used. Keep this discovery separate from that test.

A real-world claim would also need a recording with a verifiable betting deadline and a timed end-to-end prediction. Here we used the first confirmed slowdown through 0.55 turns per second on the rim as our replay cutoff. We don’t know whether bets would still have been open.

[Methods and checks](Methods.md) · [All 3,700 selections](Scored-calls.csv) · [All 15 sources](Sessions.csv) · [Every inclusion and exclusion](Eligibility.csv)
