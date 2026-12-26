> **[Episode 2 · Pick Your Nine](episode-02/README.md)** · [Watch the video](https://www.youtube.com/watch?v=SQuv6AFFcpQ)
> We tried the rule on 3,700 more spins. Check the predictions, the 905 wins and the 925 we needed to break even.

# No More Bets · Can you reproduce the pause effect?

[Watch the experiment](https://www.youtube.com/watch?v=Soglvhu5Z_Y) · [Try a spin at 1:25](https://www.youtube.com/watch?v=Soglvhu5Z_Y&t=85s) · [See who chose the pause at 5:49](https://www.youtube.com/watch?v=Soglvhu5Z_Y&t=349s)

I got **38 out of 60** when I chose a point 0.30 seconds before the ball settled. To find that point I had to watch the ending. When the laptop chose its own moment and still had to be at least 0.30 seconds early, the score dropped to **12 out of 60**. You can reproduce both results here.

You can retrain both local models (V4 and V5) from the ball and wheel measurements and check every prediction against the recorded outcomes. Astra’s picks are saved so you can score them too. This offline experiment starts after video tracking. It excludes the footage, camera setup, image tracker and hosted Astra model. Once the two Python dependencies are installed, you can run it without an account, GPU, API key or internet connection.

## Start here

For a quick look without Python, open [the results table](results.csv). Filter the group column to `comparison` and method to `V4`. Compare lead_frames 9 and 0. Zero means automatic timing. Count the ones in the exact column, keeping every miss.

To run the experiment, choose **Code → Download ZIP** on GitHub, unzip the folder and open a terminal inside it, next to `replay.py`. Use Python 3.12. On Windows, run these commands in PowerShell.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe replay.py
.\.venv\Scripts\python.exe refit.py
```

On macOS or Linux, use the following commands.

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python replay.py
.venv/bin/python refit.py
```

- **replay.py** runs both local models from saved parameters, rebuilds the V5 example library and scores the saved Astra answers. It checks 22 comparisons. Add `--csv my_run.csv` to write a new per-spin table.
- **refit.py** fits both local models from the measurements, compares them with the episode parameters and runs the same score checks with the rebuilt models. Add `--save my_fit` to write the fitted coefficients to a new directory. The fit does not overwrite the reference parameters.
- **test_study.py** runs a smaller set of checks, including whether truncating a spin changes an earlier prediction.

These scripts may take a minute or two. The original environment used Python 3.12.10, NumPy 2.5.5 and SciPy 1.18.1 on Windows. Different optimisation libraries can change the last few digits or break close ties. Include your package versions if reporting a discrepancy.

## What to compare

| Trials | What the model saw | First picks that matched |
| --- | --- | --- |
| 23 side-view spins at 0.30 s | Astra saw video samples. V4 and V5 used tracked motion. | Astra 7, V4 7, V5 7, nearest pocket 4 |
| Same 23 at 5 s | Astra saw an earlier excerpt | Astra 1 |
| 60 comparison spins at 0.30 s | Astra got a short motion history | V4 38, Astra 28, nearest 23 |
| Same 60, automatic | One call with at least 9 frames of warning | V4 12 |
| 178 matched spins at 0.30 s | Astra got a longer motion history | V5 87, Astra 85 |
| All 180 evaluation spins at 5 s | Measured motion, hindsight pause | V4 6, V5 8 |
| All 180, automatic | One call with at least 9 frames of warning | V4 29, V5 23 |

The 178 matched spins are a subset of 180. The example at 1:25 comes from a different collection from the 23 side-view spins. See [Methods and data](METHODS.md) for the splits, timing, input format and source links.

### Try changing the test

In a copy of `replay.py`, change the automatic warning threshold in `end-f >= 9` to 15. Keep every trial in the denominator. How many first picks survive now? The reference checks should flag the changed experiment. Write a new CSV with `--csv` to compare.

A fixed pause tells you how much information was visible at an instant you selected later. The automatic test still ignores capture and response delays. The recordings lack a verified betting cutoff. Neither test establishes a live betting advantage.

## Credits and licences

Thank you to Asier López and Philippe Rémy for making the recordings available for study. [Methods and data](METHODS.md#sources) credits both sources and explains what we measured.

- The original Python code, documentation and fitted V4 and V5 parameters (`data/v4.json` and `data/v5.json`) are under the [MIT licence](LICENSE). Keep the copyright and licence notice with copies.
- Our original contributions to the research tables and motion measurements (all CSV files and `data/measurements.npz`) are under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See [data terms and attribution](DATA-LICENSE.md) for how to share or adapt them.

Neither licence covers the source recordings, third-party software or the hosted Astra model.
