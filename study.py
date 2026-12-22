"""Read the study's numeric tracks. Model inputs use 30 frames per second."""
from pathlib import Path
import csv
import json
import numpy as np
import motion as m
import ensemble as e

DATA = Path(__file__).resolve().parent / "data"


def table(name):
    with (DATA / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def dataset():
    info = {r["spin"]: r for r in table("spins.csv")}
    traces = {}
    with np.load(DATA / "measurements.npz", allow_pickle=False) as arrays:
        if set(info) != set(arrays.files) or len(info) != 293:
            raise ValueError("Unexpected list of spins")
        for key in info:
            data = arrays[key]
            if data.shape[1] != 12 or not np.all(np.diff(data[:, 0]) > 0):
                raise ValueError(key)
            traces[key] = [m.State(int(f), z, w, x, r, int(age), int(start), int(inner),
                                   speed, slow, vr, q)
                           for f,z,w,x,r,age,start,inner,speed,slow,vr,q in data]
    return info, traces


def training(info, traces, version):
    rows = []
    for key, item in info.items():
        if item["group"] == "training" or (version == 5 and item["group"] == "comparison"):
            name = int(key[-2:]) if version == 4 else key
            rows.append((name, traces[key], int(item["settled"]),
                         list(m.ORDER).index(int(item["winner"]))))
    if len(rows) != {4:30, 5:90}[version]:
        raise ValueError("Training split changed")
    return rows


def frozen(info, traces):
    v4, v5 = [json.loads((DATA / f"v{i}.json").read_text()) for i in (4, 5)]
    v5["bank"] = e.bank(training(info, traces, 5), np.asarray(v5["cal"]))
    return v4, v5


def predict(seq, model, version, side_camera=False):
    """No endpoint or outcome is passed in. Return frames, probabilities, first call."""
    cal = np.zeros(9) if side_camera else np.array(model["cal"])
    if version == 4:
        a = m.matrix(seq, cal)
        p = m.distributions(a, model["models"]) @ np.asarray(model["weights"])
    elif version == 5:
        a, panels = e.components(seq, dict(model, cal=cal))
        p = e.combine(a, panels, model["weights"])
    else:
        raise ValueError(version)
    if not np.allclose(p.sum(axis=1), 1.0) or np.any(p < 0):
        raise ValueError("Invalid probability row")
    return a["f"], p, m.call(a, p, model["rule"])
