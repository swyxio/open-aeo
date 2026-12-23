#!/usr/bin/env python3
"""Check newly collected answers for anything private, then push the clean ones with their picks and scores.

    python3 scripts/publish_answers.py --from DIR --clone DIR --check    look, change nothing
    python3 scripts/publish_answers.py --from DIR --clone DIR            copy, score, commit and push

--from   the data/catalog folder that has answers/ and extractions/, or host:path to fetch it over ssh (--ssh-key FILE)
--clone  a checkout used only for this, so nobody's unfinished work is ever committed

Only answers, picks (extractions/) and _wave.json are taken from --from, never code. The scores are made here, by the
clone's own catalog.py, so what is on GitHub is always what its own files give.

A file is held, never pushed, if it has a key, a home folder, a personal email address, an unexpected field, or any
line of --private FILE (default ~/.config/private-terms.txt: names, addresses and so on, one per line; keep that file
out of the repo). Values in ~/.config/keys.env are looked for too, and never shown. An answer that is already
published and now differs is also held.

Picks and scores go up only when every published answer has a valid pick by the reader that the clone's catalog.py
names (aeo.EXTRACT_MODEL). Once that is so, a new answer waits until it has been read. Until then, answers go up alone.
Exit 0: all clean. Exit 3: some files are held. Exit 1: nothing was pushed because something failed.
"""
import argparse
import getpass
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

FIELDS = {"model", "category", "frame", "prompt_hash", "prompt", "answer", "via", "system_prompt", "search", "effort",
          "served_by", "provider", "finish_reason", "usage", "collected"}
ANSWER = re.compile(r"\d{4}-\d\d-\d\d/answers/[\w.-]+/[\w.-]+/[\w-]+\.json")
PICK = re.compile(r"\d{4}-\d\d-\d\d/extractions/[\w.-]+/[\w.-]+/[\w-]+\.json")
WAVE = re.compile(r"\d{4}-\d\d-\d\d/_wave\.json")
RULES = {
    "a key or token": r"\b(?:sk-[\w-]{16,}|gh[pousr]_\w{20,}|github_pat_\w{20,}|AKIA[0-9A-Z]{16}|AIza[\w-]{30,}"
                      r"|xox[baprs]-[\w-]{10,}|eyJ[\w-]{15,}\.[\w-]{10,}|sk_live_\w+)|-----BEGIN [A-Z ]*PRIVATE KEY",
    "a home folder": r"/Users/(?!Shared\b)[a-z][\w.-]+|C:\\Users\\\w+|(?<![\w./-])/home/[a-z][\w.-]+/",
    "a personal email address": r"(?i)\b[\w.+-]+@(?:gmail|googlemail|icloud|me|hotmail|outlook|yahoo|proton|protonmail)\.\w+",
}
# Gemini cites through these long random links, which can contain anything that looks like a key
REDIRECT = re.compile(r"https://vertexaisearch\.cloud\.google\.com/grounding-api-redirect/[\w=-]+")


def private_terms(terms_file: Path, keys_file: Path) -> list[tuple[str, str]]:
    """(what to call it, text to look for). The text itself is never printed."""
    out = [("this computer's user folder", f"/{base}/{getpass.getuser()}") for base in ("home", "Users")]
    if terms_file.exists():
        lines = [x.strip() for x in terms_file.read_text().splitlines()]
        out += [(f"private term {i}", x) for i, x in enumerate(lines, 1) if x and not x.startswith("#")]
    if keys_file.exists():
        for line in keys_file.read_text().splitlines():
            name, eq, value = line.strip().removeprefix("export ").partition("=")
            if eq and len(value.strip("'\" ")) >= 8:
                out.append((f"the value of {name.strip()}", value.strip("'\" ")))
    return out


def problems(text: str, terms: list[tuple[str, str]]) -> list[str]:
    """Why this answer file can't be published; empty when it is clean."""
    try:
        d = json.loads(text)
    except ValueError:
        return ["not complete JSON"]
    if not isinstance(d, dict) or not isinstance(d.get("answer"), str) or not d["answer"].strip():
        return ["no answer text"]
    found = [f"unexpected field {k!r}" for k in sorted(d.keys() - FIELDS)]
    return found + private(d, terms)


def private(value, terms: list[tuple[str, str]]) -> list[str]:
    # ensure_ascii would hide accented names behind \u escapes; strings are joined so escapes can't split a match
    parts = []

    def walk(v):
        if isinstance(v, dict):
            for k, x in v.items():
                parts.append(str(k))
                walk(x)
        elif isinstance(v, list):
            for x in v:
                walk(x)
        else:
            parts.append(str(v))
    walk(value)
    whole = "\n".join(parts)
    low, plain = whole.casefold(), REDIRECT.sub("", whole)
    return ([name for name, rule in RULES.items() if re.search(rule, plain)]
            + [name for name, term in terms if term.casefold() in low])


def git(clone: Path, *args: str) -> str:
    p = subprocess.run(["git", "-C", str(clone), *args], capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError(f"git {args[0]}: {p.stderr.strip() or p.stdout.strip()}")
    return p.stdout


def fetch(source: str, ssh_key: str | None, published: Path, to: Path) -> Path:
    """A local folder is read in place. From a host:path, only files that aren't published yet, or differ, are copied."""
    if ":" not in source:
        return Path(source).expanduser()
    ssh = "ssh -o BatchMode=yes -o ConnectTimeout=20" + (f" -i {Path(ssh_key).expanduser()}" if ssh_key else "")
    subprocess.run(["rsync", "-azc", "-m", "--no-links", f"--compare-dest={published.resolve()}/", "-e", ssh, "--include=*/",
                    "--include=_wave.json", "--include=answers/***", "--include=extractions/***", "--exclude=*", source.rstrip("/") + "/", str(to)], check=True)
    return to


def sort_files(source: Path, published: Path, terms, settle: float) -> tuple[list[str], dict[str, list[str]], int]:
    """Clean new files, held files with the reasons, and how many are too fresh to be sure they are finished."""
    clean, held, waiting = [], {}, 0
    for path in sorted(source.rglob("*.json")):
        rel = path.relative_to(source).as_posix()
        if not (ANSWER.fullmatch(rel) or WAVE.fullmatch(rel)):
            continue
        if path.is_symlink():
            held[rel] = ["a link, not a file"]
            continue
        text, there = path.read_text(), published / rel
        if there.exists() and there.read_text() == text:
            continue
        if time.time() - path.stat().st_mtime < settle:
            waiting += 1
            continue
        if ANSWER.fullmatch(rel):
            why = problems(text, terms) + (["differs from the published answer"] if there.exists() else [])
        else:
            why = private(json.loads(text), terms)
        if why:
            held[rel] = why
        else:
            clean.append(rel)
    return clean, held, waiting


def reader(clone: Path) -> str | None:
    """The model that the published code reads answers with; None if that code can't score yet."""
    p = subprocess.run([sys.executable, "-B", "-c", "import aeo, catalog; catalog.cmd_score; print(getattr(catalog, 'EXTRACTOR', {}).get('id') or aeo.EXTRACT_MODEL)"],
                       cwd=clone, capture_output=True, text=True)
    return p.stdout.split()[0] if p.returncode == 0 else None


def sort_picks(source: Path, published: Path, answers: list[str], by: str, terms) -> tuple[list[str], dict[str, list[str]]]:
    """For these answers: picks to copy, and the reason for every answer that has no good pick yet."""
    clean, bad = [], {}
    for rel in answers:
        pick = rel.replace("/answers/", "/extractions/")
        new = source / pick
        here = new if new.exists() and not new.is_symlink() else published / pick
        answer = published / rel if (published / rel).exists() else source / rel
        try:
            text = here.read_text()
            d = json.loads(text)
            right = d["answer_hash"] == hashlib.sha256(json.loads(answer.read_text())["answer"].encode()).hexdigest()[:16]
            why = [] if d["valid"] and right and d["extract_model"] == by else ["not read yet"]
        except (OSError, ValueError, KeyError):
            why = ["not read yet"]
        if not why and here is new:
            why = private(d, terms)
            if not why and not ((published / pick).exists() and (published / pick).read_text() == text):
                clean.append(pick)
        if why:
            bad[rel] = why
    return clean, bad


def copy(source: Path, published: Path, files: list[str]) -> None:
    for rel in files:
        (published / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / rel, published / rel)


def score(clone: Path, terms) -> None:
    p = subprocess.run([sys.executable, "-B", "catalog.py", "score"], cwd=clone, capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError(f"scoring failed: {p.stderr.strip()[-300:]}")
    print("  " + p.stdout.strip().split(" -> ")[0])
    for path in clone.glob("data/catalog/*/SCORES.md"):
        for f in (path, *sorted((path.parent / "scores").glob("*.json"))):
            if why := private(json.loads(f.read_text()) if f.suffix == ".json" else f.read_text(), terms):
                raise RuntimeError(f"{f.name}: {', '.join(why)}")


def push(clone: Path, args, message: str) -> None:
    git(clone, "add", "--", "data/catalog")
    git(clone, "commit", "-q", "-m", message, "-m", "Checked for private details by scripts/publish_answers.py.")
    try:
        git(clone, "push", args.remote, f"HEAD:{args.branch}")
    except RuntimeError:  # someone else pushed in between
        git(clone, "pull", "--rebase", args.remote, args.branch)
        git(clone, "push", args.remote, f"HEAD:{args.branch}")
    print(f"  pushed {git(clone, 'rev-parse', '--short', 'HEAD').strip()}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--from", dest="source", required=True)
    ap.add_argument("--clone", required=True, type=Path)
    ap.add_argument("--branch", default="latent-space-parity")
    ap.add_argument("--remote", default="origin")
    ap.add_argument("--ssh-key")
    ap.add_argument("--private", type=Path, default=Path("~/.config/private-terms.txt"))
    ap.add_argument("--keys", type=Path, default=Path("~/.config/keys.env"))
    ap.add_argument("--settle", type=float, default=60, help="leave files younger than this many seconds for next time")
    ap.add_argument("--check", action="store_true", help="report only")
    args = ap.parse_args()
    clone, terms_file = args.clone.expanduser(), args.private.expanduser()
    if not terms_file.exists():
        print(f"no {terms_file}: refusing to publish without your list of private terms", file=sys.stderr)
        return 1
    try:
        if git(clone, "branch", "--show-current").strip() != args.branch:
            raise RuntimeError(f"{clone} is not on {args.branch}")
        if git(clone, "status", "--porcelain"):
            raise RuntimeError(f"{clone} has changes; it must be a checkout used only for this")
        git(clone, "pull", "--ff-only", args.remote, args.branch)
        with tempfile.TemporaryDirectory() as tmp:
            published, terms = clone / "data" / "catalog", private_terms(terms_file, args.keys.expanduser())
            source = fetch(args.source, args.ssh_key, published, Path(tmp))
            clean, held, waiting = sort_files(source, published, terms, args.settle)
            old = [f.relative_to(published).as_posix() for f in sorted(published.glob("*/answers/*/*/*.json"))]
            by, picks, scoring = reader(clone), [], "scores wait: the code on GitHub doesn't name the reader yet"
            if by:
                picks, bad = sort_picks(source, published, old, by, terms)
                scoring = f"scores wait: {len(bad)} published answers not read by {by} yet" if bad else ""
                if not bad:  # from here on a new answer goes up together with its pick
                    more, unread = sort_picks(source, published, [r for r in clean if ANSWER.fullmatch(r)], by, terms)
                    picks, clean = picks + more, [r for r in clean if r not in unread]
                    waiting += sum(why == ["not read yet"] for why in unread.values())
                    held |= {r: why for r, why in unread.items() if why != ["not read yet"]}
            answers = [r for r in clean if ANSWER.fullmatch(r)]
            print(f"{time.strftime('%Y-%m-%d %H:%M')}  {len(answers)} new and clean, {len(held)} held, {waiting} wait for next time")
            for rel, why in held.items():
                print(f"  held {rel}: {', '.join(why)}")
            print(f"  {scoring or f'{len(picks)} picks to update'}")
            picks = [] if scoring else picks
            if (clean or picks) and not args.check:
                before, wave = git(clone, "rev-parse", "HEAD").strip(), (clean + picks)[-1].split("/")[0]
                try:
                    copy(source, published, clean + picks)
                    if not scoring:
                        score(clone, terms)
                    push(clone, args, f"Add {len(answers)} answers to wave {wave}" + ("" if scoring else " and update its scores"))
                except BaseException:  # put this checkout back as it was (it was clean), so the next run starts over
                    git(clone, "reset", "-q", "--hard", before)
                    git(clone, "clean", "-fdq", "data/catalog")
                    raise
    except (RuntimeError, subprocess.CalledProcessError, OSError, ValueError) as e:
        print(f"nothing pushed: {e}", file=sys.stderr)
        return 1
    return 3 if held else 0


if __name__ == "__main__":
    sys.exit(main())
