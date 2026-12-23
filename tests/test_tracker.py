"""The tracker page scores answers itself, so check it against catalog.py on every September category.

    python3 -m unittest discover tests
"""
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import aeo  # noqa: E402
import catalog  # noqa: E402

JS = """
import {rank, ranked} from %s;
import {readFileSync} from 'node:fs';
const {scoring, files, model, frame} = JSON.parse(readFileSync(0));
const out = {};
for (const f of files) {
  const w = JSON.parse(readFileSync(f)), rows = (keep) => rank(w, scoring, keep).rows
    .map((r) => [r.id, r.score, r.primary, r.alternative, r.mention, ranked(r)]);
  out[w.category] = [rows(), rows((a) => a.model === model), rows((a) => a.frame === frame)];
}
process.stdout.write(JSON.stringify(out));
"""


@unittest.skipUnless(shutil.which("node"), "needs Node")
class Scores(unittest.TestCase):
    def test_page_matches_catalog(self):
        files = sorted((catalog.WAVES / catalog.SEPTEMBER).glob("[!_]*.json"))
        model, frame = "gpt-6-astra", "direct-fit"
        scoring = {"points": catalog.POINTS, "bonus_roles": sorted(catalog.BONUS), "full": aeo.FULL}
        got = json.loads(subprocess.run(
            ["node", "--input-type=module", "-e", JS % json.dumps((ROOT / "tracker" / "score.js").as_uri())],
            input=json.dumps({"scoring": scoring, "files": [str(f) for f in files], "model": model, "frame": frame}),
            capture_output=True, text=True, check=True).stdout)
        self.assertEqual(len(got), 161)
        for f in files:
            wave = catalog.load(f)
            for rows, keep in zip(got[wave["category"]], (lambda a: True, lambda a: a["model"] == model, lambda a: a["frame"] == frame)):
                want = {r["id"]: r for r in catalog.rank(wave, keep)}
                self.assertEqual({r[0] for r in rows}, set(want), wave["category"])
                for pid, score, primary, alternative, mention, on_board in rows:
                    w = want[pid]
                    self.assertAlmostEqual(score, w["score"], places=6)
                    self.assertEqual((primary, alternative, mention, on_board),
                                     (w["primary"], w["alternative"], w["mention"], catalog.ranked(w)))


if __name__ == "__main__":
    unittest.main()
