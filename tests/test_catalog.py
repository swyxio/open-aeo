"""Offline checks on the Latent Space question catalog.

    python3 -m unittest discover tests
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import aeo  # noqa: E402
import catalog  # noqa: E402


class Questions(unittest.TestCase):
    def setUp(self):
        self.q = catalog.questions()

    def test_counts(self):
        ids = [c["id"] for c in self.q["categories"]]
        self.assertEqual((len(ids), len(set(ids)), len(self.q["frames"])), (161, 161, 6))

    def test_prompt_rule(self):
        """Question, then the frame's sentence (none for baseline), then the shared rules."""
        for cat in self.q["categories"]:
            for frame in self.q["frames"]:
                parts = catalog.build_prompt(self.q, cat, frame).split("\n\n")
                n = len(cat["question"])
                self.assertEqual(parts[:n], cat["question"])
                self.assertEqual(parts[-2:], self.q["shared_rules"])
                self.assertEqual(parts[n:-2], [] if frame["id"] == "baseline" else [frame["instruction"]])

    def test_pairs_exist(self):
        linked = catalog.load(catalog.PAIRS)
        official = {c["id"] for c in self.q["categories"]}
        cats = aeo.load_categories()
        ours = {c["slug"] for c in cats if not c.get("matches")}
        for p in linked["pairs"] + linked["doubtful"]:
            self.assertIn(p["ours"], ours)
            self.assertIn(p["official"], official)
        paired = [p["ours"] for p in linked["pairs"]]
        self.assertEqual(len(paired), len(set(paired)))
        self.assertEqual(len(paired), len({p["official"] for p in linked["pairs"]}))
        self.assertFalse(set(paired) & {p["ours"] for p in linked["doubtful"]})
        # Every question already restated in categories/matched/ is paired the same way.
        restated = {(c["matches"], c["source_id"]) for c in cats if c.get("matches")}
        self.assertLessEqual(restated, {(p["ours"], p["official"]) for p in linked["pairs"]})

    def test_question_list_is_current(self):
        self.assertEqual(catalog.QUESTIONS_MD.read_text(), catalog.questions_md(), "run: python3 catalog.py list")


class September(unittest.TestCase):
    def test_scores_reproduced(self):
        """Our scoring gives every score Latent Space published, and no extra products."""
        files = sorted((catalog.WAVES / catalog.SEPTEMBER).glob("[!_]*.json"))
        self.assertEqual({f.stem for f in files}, {c["id"] for c in catalog.questions()["categories"]})
        valid = 0
        for f in files:
            wave = catalog.load(f)
            ours = {r["id"]: r["score"] for r in catalog.rank(wave)}
            self.assertEqual(set(ours), set(wave["published_scores"]), f.stem)
            for pid, score in wave["published_scores"].items():
                self.assertAlmostEqual(ours[pid], score, places=6, msg=f"{f.stem} {pid}")
            valid += sum(a["valid"] for a in wave["answers"])
        self.assertEqual(valid, 6742)


class Packing(unittest.TestCase):
    def test_round_trip(self):
        value = {"a": [1, 0, -2.5, "x", "x", None, True, False, "", 0.25],
                 "rows": [{"k": "v", "n": -1}, {"k": "w", "n": 3}], "empty": {}, "none": []}
        self.assertEqual(catalog.unpack(catalog.pack(value)), value)


if __name__ == "__main__":
    unittest.main()
