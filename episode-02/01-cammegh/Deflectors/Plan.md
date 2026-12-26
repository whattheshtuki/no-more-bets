# Do the fixed diamonds help after the crossing?

This is an exploratory, retrospective analysis of an already studied recording. We have seen the overall scores and some outcomes from earlier work. This plan is written before fitting this model or scoring these conditional comparisons. It cannot establish a betting advantage.

## Question and split

Imagine someone tells us the true pocket beneath the ball as it first passes the line, and the angular position of the ball in the camera image at that instant. Does its approach relative to the deflectors improve the estimate of the remaining movement? Both methods receive the same crossing pocket. This uses information from after the original early alarm. We do not observe actual collisions.

Only earlier eligible calls with independently measured high or medium quality crossings are used. Train on 25–500. Evaluate on 501–1,000. Retain the held-out spins and results separately. Freeze the prediction table before matching its rows to the final pockets. Do not tune on the later half. For each training case count the number of positions around the real single-zero wheel in the ball's direction, from measured crossing pocket to winner, modulo 37.

## Primary comparison

- For the control, pool distances from earlier spins in the same direction. Choose the nine consecutive distances that cover the most training observations.
- For the alternative, use the same training set and aim. Give more weight to observations that crossed at the same phase relative to the alternating deflectors. Linearly map neighbouring projected centres to 45° intervals, multiply by direction, and take the remainder modulo 90°. Zero marks a radial diamond and 45° a tangential one. This retains which side of each diamond the ball approached from. At each observation, use weights exp(2 × (cos(2π × difference / 90°) − 1)). Add weight equal to 12 observations drawn from the direction-only distribution. Lock the projected centres to the rounded values included in the blind model prompt, clockwise from the camera top, namely 356°, 44°, 92°, 137°, 180°, 222°, 264° and 308°.
- Resolve ties in both methods by nearest sector centre to +17 on the circle, then smaller offset. Score a hit if the winner falls within four pockets of the chosen centre.
- Report scores, conditional-only gains and losses on identical spins, one-sided exact paired sign test for improvement, and a percentile interval by resampling successive blocks of 40 numbered attempts including misses. The sign test assumes independent symmetric discordances. We also report unconditioned +17 as a reference.

## Sensitivity checks

Keep these secondary, regardless of performance. Apply both frozen predictors on the high confidence subset, compare projected coordinates to nominal multiples of 45° and to angles before the camera correction, and compare against a broader absolute camera angle kernel. The latter uses the same form with 360° periodicity and no fixed marks. The smoothed log score compares full remaining-distance distributions by smoothing 25%, 50%, 25% over adjacent pockets plus a 2% uniform mixture. Descriptively compare within 7.5° of a projected mark to farther away. A location effect alone would not identify a deflector as its cause. No rule changes for test winners or singular repeats.

The fixed deflectors were located from the median of 69 wheel-only camera views. Their position depends on the assumed projection. The moving ball can be above the sloping surface and travel many degrees after passing the measurement line. The measurement can therefore miss both the relevant approach and the moment of collision.
