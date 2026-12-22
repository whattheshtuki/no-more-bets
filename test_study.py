"""Small checks that do not require refitting."""
import unittest
import numpy as np
from replay import recorded
from study import dataset, frozen, training, predict, table


class TestStudy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.info, cls.traces = dataset()
        cls.models = frozen(cls.info, cls.traces)

    def test_splits(self):
        self.assertEqual(len(training(self.info, self.traces, 4)), 30)
        v5 = training(self.info, self.traces, 5)
        self.assertEqual(len(v5), 90)
        self.assertTrue(all(name.startswith("S") for name,*_ in v5))
        self.assertEqual(len({r["source"] for r in self.info.values() if r["group"]!="clips"}), 270)

    def test_video_windows(self):
        windows = table("clip_windows.csv")
        self.assertEqual(len(windows),46)
        self.assertEqual(len({w["session"] for w in windows}),8)
        for name, meta in self.info.items():
            if meta["group"]!="clips":
                continue
            pair = [w for w in windows if w["spin"]==name]
            self.assertEqual({int(w["lead_frames"]) for w in pair},{9,150})
            self.assertEqual(len({w["session"] for w in pair}),2)
            for w in pair:
                end = int(w["last_frame_60hz"])
                self.assertEqual(end-int(w["first_frame_60hz"]),58)
                self.assertEqual(end,2*(int(meta["settled"])-int(w["lead_frames"])))

    def test_saved_ai_answers(self):
        rows = recorded()
        matched = [k for k,r in self.info.items() if r["group"]=="evaluation"
                   and (k,9) in rows and (k,150) in rows]
        self.assertEqual(len(matched),178)
        self.assertEqual(rows["C10",150][0],12)
        self.assertEqual(rows["C10",9][0],29)

    def test_prefix(self):
        for name in ("F001","C10"):
            seq = self.traces[name]
            prefix = seq[:len(seq)*3//4]
            for ver, model in enumerate(self.models,4):
                with self.subTest(spin=name, version=ver):
                    f,p,c = predict(seq, model, ver, name.startswith("C"))
                    g,q,d = predict(prefix, model, ver, name.startswith("C"))
                    np.testing.assert_array_equal(g, f[:len(g)])
                    np.testing.assert_allclose(q, p[:len(g)], atol=1e-10,rtol=0)
                    self.assertEqual(d,c if c<=g[-1] else -1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
