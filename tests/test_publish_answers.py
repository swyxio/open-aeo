"""The check that decides which collected answers may be pushed. Uses throwaway git repos, no network."""
import contextlib
import hashlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import publish_answers as pa  # noqa: E402

GOOD = {"model": "m/x", "category": "email", "frame": "baseline", "prompt": "Q", "answer": "Pick Resend. Ask help@resend.com.",
        "usage": {"cost": 0.0}}
FAKE_KEY = "sk-" + "or-v1-0123456789abcdef0123"


def git(at, *a):
    return subprocess.run(["git", "-C", str(at), *a], check=True, capture_output=True, text=True).stdout


class Check(unittest.TestCase):
    def why(self, answer="", **more):
        return pa.problems(json.dumps({**GOOD, "answer": answer or GOOD["answer"], **more}), [("private term 1", "Zed Quill")])

    def test_ordinary_answers_pass(self):
        for text in ("", "See https://docs.x.com/home/releases/change-history and support@paddle.com",
                     "The workspace `/tmp/open-aeo-empty` had no files.", "Keep CLAUDE.md in the repo; cache /root/.npm",
                     "[a](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZ-sk-O9l0123456789abcdefgh==)"):
            self.assertEqual(self.why(text), [], text)

    def test_private_details_are_held(self):
        for text in (f"key {FAKE_KEY}", "in /Users/someone/Documents", "from /home/aeo/open-aeo/x", "write jo.bloggs@gmail.com",
                     "Hello zed quill,", "-----BEGIN OPENSSH PRIVATE KEY-----"):
            self.assertTrue(self.why(text), text)
        self.assertTrue(self.why(usage={"note": "Zed Quill"}), "every field is read, not only the answer")
        self.assertTrue(self.why(account="x"), "a field nobody has reviewed")
        self.assertEqual(pa.problems('{"answer": "cut o', []), ["not complete JSON"])


class Publish(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.t = Path(t.name)
        subprocess.run(["git", "init", "-q", "--bare", "-b", "b", str(self.t / "hub")], check=True)
        subprocess.run(["git", "clone", "-q", str(self.t / "hub"), str(self.t / "clone")], check=True, capture_output=True)
        c = self.t / "clone"
        git(c, "checkout", "-q", "-B", "b"), git(c, "config", "user.name", "t"), git(c, "config", "user.email", "t@example.com")
        (c / "README").write_text("x")
        git(c, "add", "."), git(c, "commit", "-qm", "start"), git(c, "push", "-q", "origin", "b")
        (self.t / "terms").write_text("# mine\nZed Quill\n")
        (self.t / "keys").write_text(f"SOME_KEY={'k' * 12}\n")

    def put(self, name, answer="Pick Resend.", raw=None):
        p = self.t / "src/2026-12-23/answers/m" / name / "baseline.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(raw or json.dumps({**GOOD, "answer": answer}))

    def run_it(self, *more):
        argv = ["x", "--from", str(self.t / "src"), "--clone", str(self.t / "clone"), "--branch", "b", "--private", str(self.t / "terms"),
                "--keys", str(self.t / "keys"), "--settle", "0", *more]
        out = io.StringIO()
        with mock.patch.object(sys, "argv", argv), contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            return pa.main(), out.getvalue()

    def pushed(self):
        return {x.split("/")[-2] for x in git(self.t / "hub", "ls-tree", "-r", "--name-only", "b").split() if "answers" in x}

    def test_clean_is_pushed_and_private_is_held(self):
        self.put("ok"), self.put("name", "Dear Zed Quill"), self.put("key", "k" * 12), self.put("half", raw='{"answer": "')
        self.assertEqual(self.run_it("--check")[0], 3)
        self.assertEqual(self.pushed(), set(), "--check changes nothing")
        code, out = self.run_it()
        self.assertEqual((code, self.pushed()), (3, {"ok"}))
        self.assertNotIn("k" * 12, out)
        self.assertNotIn("Quill", out)
        before = git(self.t / "hub", "rev-parse", "b")
        self.run_it()
        self.assertEqual(git(self.t / "hub", "rev-parse", "b"), before, "nothing new: no commit")

    def test_changed_answer_is_held(self):
        self.put("ok")
        self.assertEqual(self.run_it()[0], 0)
        self.put("ok", "Pick Postmark.")
        self.assertIn("differs from the published answer", self.run_it()[1])

    def test_refuses_without_terms_or_with_unfinished_work(self):
        self.put("ok")
        (self.t / "clone/README").write_text("edited")
        self.assertEqual(self.run_it()[0], 1)
        git(self.t / "clone", "checkout", "README")
        (self.t / "terms").unlink()
        self.assertEqual(self.run_it()[0], 1)
        self.assertEqual(self.pushed(), set())

    def test_a_failed_push_is_tried_again(self):
        self.put("ok")
        (self.t / "hub/hooks/pre-receive").write_text("#!/bin/sh\nexit 1\n")
        (self.t / "hub/hooks/pre-receive").chmod(0o755)
        self.assertEqual((self.run_it()[0], self.pushed()), (1, set()))
        (self.t / "hub/hooks/pre-receive").unlink()
        hook = self.t / "clone/.git/hooks/pre-commit"
        hook.write_text("#!/bin/sh\nexit 1\n"), hook.chmod(0o755)
        self.assertEqual(self.run_it()[0], 1)
        self.assertEqual(git(self.t / "clone", "status", "--porcelain"), "", "a failed commit leaves nothing behind")
        hook.unlink()
        self.assertEqual((self.run_it()[0], self.pushed()), (0, {"ok"}))

    def read(self, name, reader="haiku", answer="Pick Resend.", quote="Pick Resend."):
        p = self.t / "src/2026-12-23/extractions/m" / name / "baseline.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({"answer_hash": hashlib.sha256(answer.encode()).hexdigest()[:16], "extract_model": reader,
                                 "valid": True, "products": [{"name": "Resend", "quote": quote}]}))

    def test_scores_go_up_with_the_picks_once_every_published_answer_is_read(self):
        files = lambda: git(self.t / "hub", "ls-tree", "-r", "--name-only", "b")  # noqa: E731
        self.put("a"), self.put("b"), self.read("a")
        self.assertIn("doesn't name the reader yet", self.run_it()[1])
        self.assertEqual(self.pushed(), {"a", "b"}, "without a reader, answers go up alone")
        c = self.t / "clone"
        (c / "aeo.py").write_text("EXTRACT_MODEL = 'haiku'\n")
        (c / "catalog.py").write_text(
            "import pathlib, sys\ndef cmd_score():\n    w = pathlib.Path('data/catalog/2026-12-23')\n"
            "    (w / 'SCORES.md').write_text(str(len(list(w.glob('extractions/*/*/*.json')))))\n    print('scored -> x')\n"
            "if __name__ == '__main__': cmd_score()\n")
        git(c, "add", "."), git(c, "commit", "-qm", "code"), git(c, "push", "-q", "origin", "b")
        for wrong in (lambda: None, lambda: self.read("b", answer="Something else"), lambda: self.read("b", reader="deepseek"),
                      lambda: self.read("b", quote="Dear Zed Quill")):
            wrong()
            self.assertIn("scores wait: 1 published", self.run_it()[1])
            self.assertNotIn("extractions", files())
        self.read("b"), self.put("unread"), self.put("name"), self.read("name", quote="Dear Zed Quill")
        code, out = self.run_it()
        self.assertEqual((code, self.pushed()), (3, {"a", "b"}), out)
        self.assertEqual(git(self.t / "hub", "show", "b:data/catalog/2026-12-23/SCORES.md"), "2")
        self.read("unread"), self.run_it()
        self.assertEqual(self.pushed(), {"a", "b", "unread"})
        self.assertEqual(git(self.t / "hub", "show", "b:data/catalog/2026-12-23/SCORES.md"), "3")

    def test_fresh_files_wait(self):
        self.put("ok")
        self.assertIn("1 wait for next time", self.run_it("--settle", "600")[1])
        self.assertEqual(self.pushed(), set())


if __name__ == "__main__":
    unittest.main()
