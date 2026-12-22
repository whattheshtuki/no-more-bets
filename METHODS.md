# Methods and data

## What is being reproduced?

Start with the observations extracted from the films. The local models predict a distribution over the 37 pockets. Their order is the physical clockwise order printed in `motion.ORDER`. Predicting the next spin from previous winning numbers was never tested.

The package covers the local predictors and the recorded AI comparisons in [No More Bets](https://www.youtube.com/watch?v=Soglvhu5Z_Y). It leaves out initial image processing, the separate rim and bounce illustrations, and the recording and editing project. Anyone repeating the video-input arm would need to obtain their own authorised source material and model access. Repeating a hosted AI session can give different answers.

## Splits

There are 293 distinct study IDs. Similar motion in separate recordings may indicate overlap. The ID count alone cannot establish statistical independence.

| Group | IDs | Use |
| --- | --- | --- |
| training | S4-01 to S4-30 | V4 training. Also part of V5 training. |
| comparison | S4-31 to S4-60 and S3-01 to S3-30 | The 60-spin V4 comparison in the film. Previously used for development. Included in the later V5 fit, so no V5 evaluation on this group. |
| evaluation | F001 to F180 | Later batch from the same archive. All 180 enter the local results. Two lacked the required 13 earlier measurements for the AI comparison, leaving 178 at both pauses. |
| clips | C03 to C27 with C04 and C19 omitted | Separate side-view collection. Each of these 23 spins has two video-based rankings. Clips 1, 2, 4 and 19 of the original 27 were excluded for a freeze or short endings. |

The original similarity screen flagged 58 of the 180 against development examples. It can flag independent spins and miss duplicates. These are descriptive replay results. A more persuasive follow-up would lock the model and timing rule before filming an independent wheel.

## Look inside the models

**V4.** The tracker follows the green zero and the ball. The model corrects for the overhead camera angle, computes relative movement and estimates how far the ball still has to travel. Five regularised regressions estimate location and spread using different feature sets. The errors wrap around the wheel. Six validation folds determine the averaging weights and one-call rule. A fresh observation inside radius 1.03 with at least 80% probability on five pockets can trigger the call 15 frames or more after first well contact. See `motion.py` and `train_v4` in `refit.py`.

**V5.** The five regressions are refitted on 90 spins. The model combines their mean distribution with a uniform guess, two comparisons with similar earlier trajectories, and a short inertial projection. Weights differ between outer travel, descent and well contact. Five fixed folds keep similar examples together. The training script rebuilds the final weights using out-of-fold predictions. It omits the nested diagnostics that assessed the development choices. The final rule uses five frames and 90% mass. See `ensemble.py` and `train_v5`. The library is rebuilt from training measurements on each run. Both local models disable the overhead camera correction for the side view.

**Finger test.** Round the ball’s position relative to zero to the nearest pocket. Include two neighbours on either side for the five-pick comparison. The 60-spin comparison used the previous tracker before it detected inward movement. Eleven early frames use the archived nearest-pocket observations in `early_nearest.csv`. The fallback changes one first pick, S4-35 at two seconds. Neither pick wins. It does not affect either fitted model.

## The Astra comparisons

[astra.csv](data/astra.csv) lists five printed pocket numbers in descending preference for each of 642 saved cases. The same spin can contribute at multiple pauses. These rankings are outputs, never training targets.

- **video** · 23 spins twice, in eight independent sessions. The same spin's two pauses went to different sessions. Each case used a silent second ending 150 or nine ticks before the marked stay. The original 60 Hz source frame indices in [clip_windows.csv](data/clip_windows.csv) are zero-based and inclusive. Take every second frame for 30 frames. The service sampled ten overview frames and the last three detail frames, with an overlap at 0.90 s. The local models could use longer histories.
- **motion** · 60 spins at four offsets. The model got 13 pairs of wheel-relative ball position and radius, wheel speed and detection age. The original requests used anonymous pocket offsets. The rankings here have been mapped back to the printed numbers.
- **extended_motion** · 178 spins twice. This is the longer-context condition shown in the episode. It also supplied camera correction, more precision, timestamps, detection ages and up to 30 measurements. The two blocks contained 60 and 118 spins.

A concise reconstruction of the video task is below. Keep case IDs, time remaining, answers and model comparisons hidden from the forecaster. Give it the clockwise European wheel order and only the authorised silent excerpts.

> For each one-second clip, predict the pocket in which the ball will stay. Rank five different printed numbers, best guess first. Follow the ball relative to the rotating wheel, allowing for changes of speed, bounces and repeated frames. Give an answer even when uncertain. No feedback or second guesses.

## Files and scoring

`data/measurements.npz` contains a two-dimensional numeric array per spin, readable with NumPy using `allow_pickle=False`. Each row corresponds to a tracked frame. Missing frames retain their gaps. The columns follow the `State` constructor in `motion.py`.

| Column | Definition |
| --- | --- |
| f | Frame index on the 30 Hz grid |
| z, w | Wheel zero angle and angular speed, in units of 1/16 pocket and units per frame |
| x, r | Ball angle in the same units and normalised radius |
| age | Frames since a direct ball observation. Positive means extrapolated. |
| start, inner | First recorded inward and inner events. A negative value means unseen so far. |
| speed, slow, vr | Short and long ball angular speeds and radial change per frame |
| q | Ball detection quality score from the tracker |

[spins.csv](data/spins.csv) contains source identifiers, outcome labels, the first marked frame of final settlement and V5 fold assignments. Training uses labels from the training split for that model. At evaluation, prediction takes only measurements and fitted parameters. A fixed pause uses the labelled ending to choose a frame. The automated rule commits once and is graded afterwards. The prefix tests compare complete sequences with truncated sequences on two examples.

[results.csv](results.csv) contains a row per spin, method and timing condition. The `paired` column flags membership in the 178-spin matched evaluation subset. The `lead_frames` column is a fixed offset at 30 Hz, with 0 reserved for automatic timing. A missing or late call has `counted=0`, earns zero and stays in the denominator. A timely correct first pick earns `exact=1`. Any timely hit among the five earns `in_five=1`. For automatic calls the measured warning in seconds is (settled − frame) / 30 when a call exists. A missing call has frame −1. No capture, processing or response time has been deducted.

## Sources

- Asier López, [RouletteVision](https://huggingface.co/datasets/mp-coder/RouletteVision-Dataset), sets 3 and 4. This collection describes the recordings as research material. The later batch used revision `672d8cc618c82168bda811009783c53abd6a6523`.
- Philippe Rémy, [Visual Ballistic Roulette Vision](https://github.com/philipperemy/Visual-Ballistic-Roulette-Vision/tree/d4209b92f529256b956fbae78ebaac856cd61e04/videos/video_dec_24_deutsche_bordeaux), numbered video examples. The measurements and predictions here were made for this study.

The sources retain their own terms. This kit contains no source video, frames, audio or third-party tracking code.
