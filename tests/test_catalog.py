"""Offline checks on the Latent Space question catalog.

    python3 -m unittest discover tests
"""
import argparse
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import aeo  # noqa: E402
import catalog  # noqa: E402


class Questions(unittest.TestCase):
    def setUp(self):
        self.q = catalog.questions()

    def test_counts(self):
        ids = [c["id"] for c in self.q["categories"]]
        self.assertEqual((len(ids), len(set(ids)), len(self.q["frames"])), (183, 183, 6))
        self.assertEqual(sum(not c.get("by") for c in self.q["categories"]), 161)

    def test_prompt_rule(self):
        """Question, then the frame's sentence (none for baseline), then the shared rules."""
        for cat in self.q["categories"]:
            for frame in self.q["frames"]:
                parts = catalog.build_prompt(self.q, cat, frame).split("\n\n")
                n = len(cat["question"])
                self.assertEqual(parts[:n], cat["question"])
                self.assertEqual(parts[-2:], self.q["shared_rules"])
                self.assertEqual(parts[n:-2], [] if frame["id"] == "baseline" else [frame["instruction"]])

    def test_no_question_is_asked_twice(self):
        """Each of Rhys' original questions is either asked in the new format or covered by one of theirs."""
        theirs = {c["id"] for c in self.q["categories"] if not c.get("by")}
        rhys = [c for c in self.q["categories"] if c.get("by")]
        covered = catalog.load(catalog.PAIRS)["pairs"]
        originals = sorted(c["slug"] for c in aeo.load_categories() if not c.get("matches"))
        self.assertEqual(sorted([c["from"] for c in rhys] + [p["ours"] for p in covered]), originals)
        self.assertLessEqual({p["official"] for p in covered}, theirs)
        self.assertLessEqual({c["group"] for c in rhys}, {c["group"] for c in self.q["categories"] if not c.get("by")})

    def test_question_list_is_current(self):
        self.assertEqual(catalog.QUESTIONS_MD.read_text(), catalog.questions_md(), "run: python3 catalog.py list")


class Merges(unittest.TestCase):
    """catalog/merges.json: names that count as one product."""

    def test_list_is_sound(self):
        ids, groups = {c["id"] for c in catalog.questions()["categories"]}, catalog.load(catalog.MERGES)["questions"]
        self.assertLessEqual(set(groups), ids)
        for cat, merges in groups.items():
            names = [n for main, others in merges.items() for n in (main, *others)]
            self.assertEqual(len(names), len(set(names)), f"{cat}: a name is in two groups")
            self.assertTrue(all(merges.values()), f"{cat}: a group with one name")

    def test_two_names_are_one_product(self):
        names = catalog.Names()
        found = catalog.our_products(names, "site-search", "Pick Typesense. Typesense Cloud is the hosted one. Avoid Solr.", [
            {"name": "Typesense Cloud", "role": "alternative", "quote": "Typesense Cloud is the hosted one"},
            {"name": "Typesense", "role": "first", "quote": "Pick Typesense."},
            {"name": "Solr", "role": "avoid", "quote": "Avoid Solr."}])
        self.assertEqual([(p["name"], p["role"], p["position"]) for p in found],
                         [("Typesense", "primary", 1), ("Solr", "strong_negative", None)])

    def test_every_spelling_is_joined(self):
        """Capitals and punctuation don't matter, as for any other name."""
        names = catalog.Names()
        ids = {names.find("slow-docker-builds", n) for n in ("Depot", "Depot container builds", "Depot Container Builds")}
        self.assertEqual({n for _, n in ids}, {"Depot"})
        self.assertEqual(len(ids), 1)

    def test_september_is_joined_the_same_way(self):
        """The best role and the first position count, and the products after it move up."""
        names = catalog.Names()
        names.merged["x"] = {"B": ("b", "B"), "B Cloud": ("b", "B")}
        wave = {"category": "x", "products": [{"id": i, "name": n, "resolved": True, "raw": [n]} for i, n in
                                              (("a", "A"), ("b", "B"), ("bc", "B Cloud"), ("c", "C"))],
                "answers": [{"id": "1", "valid": True, "picks": [[2, "supporting", 1, 0, 0, 1], [0, "alternative", 2, 0, 1, 1],
                                                                 [1, "primary", 3, 1, 0, 1], [3, "supporting", 4, 0, 0, 1]]}]}
        out = catalog.merge_september(wave, names)
        self.assertEqual([p["name"] for p in out["products"]], ["A", "B", "C"])
        self.assertEqual(sorted(out["answers"][0]["picks"]), [[0, "alternative", 2, 0, 1, 1], [1, "primary", 1, 1, 0, 1],
                                                              [2, "supporting", 3, 0, 0, 1]])


class September(unittest.TestCase):
    def test_scores_reproduced(self):
        """Our scoring gives every score Latent Space published, and no extra products."""
        files = sorted((catalog.WAVES / catalog.SEPTEMBER).glob("[!_]*.json"))
        self.assertEqual({f.stem for f in files}, {c["id"] for c in catalog.questions()["categories"] if not c.get("by")})
        valid = 0
        for f in files:
            wave = catalog.load(f)
            ours = {r["id"]: r["score"] for r in catalog.rank(wave)}
            self.assertEqual(set(ours), set(wave["published_scores"]), f.stem)
            for pid, score in wave["published_scores"].items():
                self.assertAlmostEqual(ours[pid], score, places=6, msg=f"{f.stem} {pid}")
            valid += sum(a["valid"] for a in wave["answers"])
        self.assertEqual(valid, 6742)


class Schedule(unittest.TestCase):
    def test_next_wave(self):
        n = catalog.next_wave
        self.assertEqual(n(None, False, "2026-12-22", 14), "2026-12-22")                # first ever
        self.assertEqual(n("2026-12-22", False, "2027-01-20", 14), "2026-12-22")        # unfinished: continue
        self.assertIsNone(n("2026-12-22", True, "2027-01-04", 14))                      # finished, 13 days
        self.assertEqual(n("2026-12-22", True, "2027-01-05", 14), "2027-01-05")         # finished, 14 days

    def test_waves_end_to_end(self):
        """Two made-up waves: a usage limit cuts the first short, the next tick finishes it, nothing
        is shown until most models are done, and the report then serves the newest wave."""
        q = catalog.questions()
        small = {**q, "categories": [c for c in q["categories"] if c["id"] in ("ai-sandbox", "e-signature")]}
        calls, limit, wave = [], [5], len(catalog.lineup()) * 2 * 6

        def fake_backend(model, prompt):
            if len(calls) >= limit[0]:
                raise aeo.SubscriptionLimited("rate limited")
            calls.append(model["id"])
            return {"text": "Use E2B. Modal is an alternative.", "served_by": "fake", "provider": "fake",
                    "usage": {}, "finish_reason": "stop"}

        def fake_extract(job):
            job["path"].parent.mkdir(parents=True, exist_ok=True)
            catalog.save(job["path"], {
                "answer_hash": aeo.sha(job["answer"]["answer"]), "valid": True,
                "extract_prompt": aeo.sha(catalog.EXTRACT + aeo.EXTRACT_VERSION), "extract_model": job["reader"]["id"],
                "products": [{"name": "E2B", "role": "first", "quote": "Use E2B."},
                             {"name": "Modal", "role": "alternative", "quote": "Modal is an alternative."}]})

        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            tmp = Path(tmp)
            args = argparse.Namespace(every=14, model=None, category=None, frame=None, force=False)
            with mock.patch.multiple(catalog, DATA=tmp / "data", SITE=tmp / "site", questions=lambda: small), \
                    mock.patch.object(catalog, "today", side_effect=lambda: day[0]), \
                    mock.patch.object(aeo, "extract_one", fake_extract), mock.patch.object(aeo, "WORKERS", 1), \
                    mock.patch.dict(aeo.BACKENDS, {k: fake_backend for k in aeo.BACKENDS}):
                day = ["2026-12-22"]
                self.assertEqual(catalog.cmd_tick(args), 75)
                self.assertFalse((tmp / "site").exists())
                self.assertEqual(catalog.cmd_score(args), 0)     # scores what there is, and says it is partial
                early = (tmp / "data/2026-12-22/SCORES.md").read_text()
                self.assertIn(f"**Partial: 5 of {wave} answers.**", early)
                scores = catalog.load(tmp / "data/2026-12-22/scores/ai-sandbox.json")["scores"]
                self.assertEqual([(r["name"], r["score"], r["primary"]) for r in scores][0], ("E2B", 100, scores[0]["validated"]))
                self.assertEqual(catalog.cmd_build(args), 0)     # too few models are done for the site to show it
                self.assertEqual([w["id"] for w in catalog.load(tmp / "site/data/catalog/index.json")["waves"]], ["2026-09"])
                limit[0] = wave - 5                              # now most models are done
                self.assertEqual(catalog.cmd_tick(args), 75)
                self.assertEqual(catalog.cmd_build(args), 0)
                unfinished = catalog.load(tmp / "site/data/catalog/index.json")["waves"][-1]
                self.assertEqual((unfinished["id"], sum(unfinished["progress"].values()), unfinished["per_model"]), ("2026-12-22", wave - 5, 12))
                limit[0], day[0] = 10_000, "2026-12-23"
                self.assertEqual(catalog.cmd_tick(args), 0)
                self.assertEqual(len(calls), wave)               # no answer was asked twice
                self.assertEqual(catalog.cmd_tick(args), 0)      # not due: asks nothing
                self.assertEqual(len(calls), wave)
                day[0] = "2027-01-05"
                self.assertEqual(catalog.cmd_tick(args), 0)
                self.assertEqual(len(calls), 2 * wave)
            index = catalog.load(tmp / "site/data/catalog/index.json")
            self.assertEqual([w["id"] for w in index["waves"]], ["2026-09", "2026-12-22", "2027-01-05"])
            report = catalog.unpack(catalog.load(tmp / "site/data/report/ai-sandbox.json"))
            self.assertEqual({c["model"] for c in report["cells"]}, {m["id"] for m in catalog.lineup()})
            top, second = report["ranks"][:2]
            self.assertEqual((top["name"], top["score"], top["primary"], top["validated"]), ("E2B", 100, wave // 2, wave // 2))
            self.assertAlmostEqual(second["score"], 100 * (25 + 10) / 60)  # alternative, named second


class Packing(unittest.TestCase):
    def test_round_trip(self):
        value = {"a": [1, 0, -2.5, "x", "x", None, True, False, "", 0.25],
                 "rows": [{"k": "v", "n": -1}, {"k": "w", "n": 3}], "empty": {}, "none": []}
        self.assertEqual(catalog.unpack(catalog.pack(value)), value)


if __name__ == "__main__":
    unittest.main()
