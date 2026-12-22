"""Replay the published comparisons from measurements, one spin at a time."""
import os
for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[var] = "1"

import argparse
import csv
import numpy as np
from study import dataset, frozen, table, predict
from motion import ORDER

# Each tuple gives the spin group, method, lead in frames, comparison size,
# correct first picks and winners in the first five (where checked).
# Zero denotes the one-call timing rule with a minimum nine-frame warning.
CHECKS = [
    ("clips", "Astra", 150, 23, 1, 4),
    ("clips", "Astra", 9, 23, 7, 20),
    ("clips", "nearest", 9, 23, 4, 18),
    ("clips", "V4", 9, 23, 7, 18),
    ("clips", "V5", 9, 23, 7, 19),
    ("comparison", "V4", 60, 60, 1, 6),
    ("comparison", "V4", 30, 60, 10, 32),
    ("comparison", "V4", 15, 60, 19, 56),
    ("comparison", "nearest", 15, 60, 20, 53),
    ("comparison", "Astra", 15, 60, 22, 57),
    ("comparison", "V4", 9, 60, 38, 56),
    ("comparison", "nearest", 9, 60, 23, 58),
    ("comparison", "Astra", 9, 60, 28, 59),
    ("comparison", "V4", 0, 60, 12, 40),
    ("evaluation", "V4", 150, 180, 6, 32),
    ("evaluation", "V5", 150, 180, 8, 34),
    ("evaluation", "V5", 9, 180, 88, 167),
    ("matched", "V5", 9, 178, 87, 165),
    ("matched", "Astra", 9, 178, 85, 172),
    ("matched", "Astra", 150, 178, 4, 24),
    ("evaluation", "V4", 0, 180, 29, 111),
    ("evaluation", "V5", 0, 180, 23, 89),
]


def recorded():
    ranks = {}
    for row in table("astra.csv"):
        key = row["spin"], int(row["lead_frames"])
        numbers = [int(n) for n in row["ranking"].split()]
        if (key in ranks or len(numbers) != 5 or len(set(numbers)) != 5
                or not set(numbers) <= set(range(37))):
            raise ValueError(f"Invalid recorded ranking for {key}")
        ranks[key] = numbers
    if len(ranks) != 642:
        raise ValueError("Unexpected number of recorded answers")
    return ranks


def rank(p):
    return ORDER[np.argsort(-p, kind="stable")[:5]].tolist()


def nearest(state, legacy_number=None):
    pocket = round(state.pos) if legacy_number is None else list(ORDER).index(legacy_number)
    return [int(ORDER[(pocket + i) % 37]) for i in (0, 1, -1, 2, -2)]


def play(info, traces, models):
    saved = recorded()
    # The 60-spin finger comparison used an older tracker until inward motion.
    early = {(r["spin"], int(r["frame"])):int(r["nearest"]) for r in table("early_nearest.csv")}
    results = []
    for name, row in info.items():
        group = row["group"]
        if group == "training":
            continue
        seq = traces[name]
        # Local models see only the measured sequence. An oblique view uses
        # zero overhead-camera correction. V5 trained on the 60 comparison rows.
        methods = {}
        for ver, model in enumerate(models, start=4):
            if group == "comparison" and ver == 5:
                continue
            frames, prob, call = predict(seq, model, ver, group == "clips")
            methods[f"V{ver}"] = (dict(zip(frames, prob)), call)
        frames_to_state = {s.f:s for s in seq}
        end, actual = int(row["settled"]), int(row["winner"])
        paired = group == "evaluation" and (name, 150) in saved and (name, 9) in saved

        def add(method, lead, frame, picks, ok):
            results.append(dict(spin=name, group=group, paired=int(paired), method=method,
                lead_frames=lead, frame=frame, actual=actual, picks=" ".join(map(str, picks)),
                counted=int(ok), exact=int(ok and picks[0] == actual),
                in_five=int(ok and actual in picks)))

        leads = (60, 30, 15, 9) if group == "comparison" else (150, 9)
        for lead in leads:
            f = end - lead
            if (name, lead) in saved:
                add("Astra", lead, f, saved[name, lead], True)
            state = frames_to_state.get(f)
            legacy = early[name, f] if state and group=="comparison" and state.start<0 else None
            add("nearest", lead, f, nearest(state, legacy) if state else [], state is not None)
            for method, (by_frame, _) in methods.items():
                add(method, lead, f, rank(by_frame[f]) if f in by_frame else [], f in by_frame)
        for method, (by_frame, f) in methods.items():
            # A late or missing call is a miss. It stays in the denominator.
            picks = rank(by_frame[f]) if f in by_frame else []
            add(method, 0, f, picks, bool(picks) and end-f >= 9)
    return results


def verify(info, traces, models, export=None):
    results = play(info, traces, models)
    print("Experiment       Method        Pause       Exact    In five")
    failures = []
    for group, method, lead, size, first, five in CHECKS:
        rows = [r for r in results if r["method"] == method and r["lead_frames"] == lead
                and (r["paired"] if group == "matched" else r["group"] == group)]
        exact = sum(r["exact"] for r in rows)
        top5 = sum(r["in_five"] for r in rows)
        passed = len(rows)==size and first==exact and (five is None or top5==five)
        pause = f"{lead/30:g} s" if lead else "auto"
        print(f"{group:16} {method:10} {pause:>7}  {exact:>4}/{len(rows):<3}  "
              f"{top5:>4}/{len(rows):<3}", "" if passed else "CHECK")
        if not passed:
            failures.append((group, method, lead, size, first, five))
    if export:
        with open(export, "x", newline="", encoding="utf8") as f:
            writer = csv.DictWriter(f, fieldnames=list(results[0]))
            writer.writeheader()
            writer.writerows(results)
    if failures:
        raise ValueError(f"Reference comparisons failed {failures}")
    print(f"Passed {len(CHECKS)} comparisons. Astra rows are saved answers.")
    print("Pauses use the ending. Auto requires at least 0.30 s of warning.")
    print("These recorded trials do not establish live betting performance.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", help="Write per-spin results to a new CSV path")
    args = parser.parse_args()
    info, traces = dataset()
    verify(info, traces, frozen(info, traces), args.csv)
