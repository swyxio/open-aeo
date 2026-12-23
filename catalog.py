#!/usr/bin/env python3
"""The question catalog: Latent Space's 161 buyer questions, word for word, and 22 of Rhys'.

Latent Space's Frontier AEO tracker (https://aeo.latent.space) published one wave of answers
in September 2026. This file holds the same questions, the same scoring and the same report
format, so new waves continue that series. Our own scenarios stay in categories/ (aeo.py).

  python3 catalog.py import            refetch questions and the September wave (public report API)
  python3 catalog.py verify            recompute every published September score from its answers' roles
  python3 catalog.py list              write catalog/QUESTIONS.md: every question, theirs and ours
  python3 catalog.py doctor            check that each harness is installed, logged in and answering
  python3 catalog.py run               ask the questions, each model through its own CLI
  python3 catalog.py status            how many questions each model has answered in this wave
  python3 catalog.py extract           pull products + roles + quotes out of each answer
  python3 catalog.py score             score the newest wave so far, finished or not, into data/catalog/<wave>/
  python3 catalog.py build             score, then write site/data/catalog/ and the report API files

  python3 catalog.py tick              what cron calls: start or continue a wave, then extract and build

A wave is one round of every question to every model, named by the day it started. `tick` starts
one when the last is finished and at least --every days old (14 by default); a wave cut short by a
usage limit is picked up by the next tick. `build` shows a wave once more than half of its models
have answered everything, and the site says which models are still being asked.

Filters for run/extract/doctor: --model <id or key>, --category <id>, --frame <id>.
Answers are cached like aeo.py's: a rerun only asks what is missing.
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

import aeo
import charts

ROOT = Path(__file__).resolve().parent
CATALOG = ROOT / "catalog"
QUESTIONS = CATALOG / "questions.json"
WAVES = CATALOG / "waves"
PAIRS = CATALOG / "pairs.json"  # which of our questions ask the same thing as one of theirs
RHYS = CATALOG / "rhys.json"  # which of our questions ask the same thing as one of theirs
QUESTIONS_MD = CATALOG / "QUESTIONS.md"
MERGES = CATALOG / "merges.json"  # names that count as one product, for each question
DATA = ROOT / "data" / "catalog"
SITE = ROOT / "site"
TRACKER = "https://aeo.latent.space"
SEPTEMBER = "2026-09"
EVERY_DAYS = 14

# V5 points by role, as Latent Space names the roles.
POINTS = {"primary": 60, "alternative": 25, "conditional": 15, "supporting": 15, "incidental": 15,
          "illustrative": 0, "none": 0, "mixed": 0, "negative": -25, "strong_negative": -60}
BONUS = {"alternative", "conditional", "supporting", "incidental"}
RANK = {"primary": 5, "alternative": 4, "conditional": 3, "supporting": 2, "incidental": 1,
        "illustrative": 0, "none": -1, "unclear": -2}
# How our extractor's roles map onto theirs.
ROLE = {"first": "primary", "alternative": "alternative", "mention": "supporting",
        "example": "illustrative", "avoid_here": "negative", "avoid": "strong_negative"}


def load(path: Path):
    return json.loads(path.read_text())


def save(path: Path, value, indent=None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    seps = None if indent else (",", ":")
    path.write_text(json.dumps(value, ensure_ascii=False, indent=indent, separators=seps) + "\n")


# ------------------------------------------------------------ questions ----

def questions() -> dict:
    """The one list we ask: Latent Space's questions, then Rhys' Questions that they don't cover."""
    q = load(QUESTIONS)
    return {**q, "categories": q["categories"] + load(RHYS)["categories"]}


def build_prompt(q: dict, cat: dict, frame: dict) -> str:
    """The exact prompt Latent Space sent: question, then the frame's sentence, then shared rules."""
    middle = [frame["instruction"]] if frame["instruction"] else []
    return "\n\n".join([*cat["question"], *middle, *q["shared_rules"]])


NAMES = {"cicd": "CI/CD", "crm": "CRM", "seo": "SEO", "aeo": "AEO", "ai-sre": "AI SRE", "ai-sdk": "AI SDKs",
         "ai-mcp": "MCP servers", "orm-db-tools": "ORMs & database tools", "etf-providers": "ETF providers",
         "ma-advisers": "M&A advisers", "coding-interactive": "Coding agents", "ai-youtube": "AI YouTube",
         "coding-delegated": "Delegated coding agents", "api-layer": "API layer", "api-management": "API management",
         "gpu-compute": "GPU compute", "observability": "Error tracking", "ai-browser": "Browser automation", "ui-components": "UI components", "hr-people-management": "HR & people management",
         "ai-search": "AI web search", "ai-vector": "Vector databases", "ai-framework": "AI agent frameworks",
         "personal-managed": "Personal agents (managed)", "personal-self-hosted": "Personal agents (self-hosted)"}


def pretty(cid: str) -> str:
    if cid in NAMES:
        return NAMES[cid]
    if cid.startswith("model-"):
        return "Models: " + cid[6:].replace("-", " ")
    words = cid.replace("-", " ")
    words = words[0].upper() + words[1:]
    return words.replace("Ai ", "AI ").replace("Vc ", "VC ")


# --------------------------------------------------------------- import ----

def unpack(payload: dict):
    """Decode the tracker's packed report format (string dictionary + object schemas)."""
    if payload["version"] != 1:
        raise ValueError("unrecognized report format")
    strings = payload["strings"]
    keys = [[strings[-i - 1] for i in schema] for schema in payload["schemas"]]

    def decode(v):
        if v is None or isinstance(v, (bool, str)):
            return v
        if isinstance(v, (int, float)):
            return strings[int(-v - 1)] if v < 0 else v
        if isinstance(v, list):
            return [decode(x) for x in v]
        if "n" in v:
            return v["n"]
        schema, *fields = v["o"]
        return dict(zip(keys[schema], map(decode, fields), strict=True))
    return decode(payload["value"])


def pack(value) -> dict:
    """Inverse of unpack()."""
    strings: dict[str, int] = {}
    schemas: dict[tuple, int] = {}

    def intern(s: str) -> int:
        return -strings.setdefault(s, len(strings)) - 1

    def encode(v):
        if v is None or isinstance(v, bool):
            return v
        if isinstance(v, str):
            return intern(v)
        if isinstance(v, (int, float)):
            return {"n": v} if v < 0 else v
        if isinstance(v, list):
            return [encode(x) for x in v]
        schema = schemas.setdefault(tuple(intern(k) for k in v), len(schemas))
        return {"o": [schema, *(encode(x) for x in v.values())]}
    body = encode(value)
    return {"version": 1, "strings": list(strings), "schemas": [list(s) for s in schemas], "value": body}


def fetch(path: str):
    req = urllib.request.Request(f"{TRACKER}/{path}", headers={"User-Agent": "open-aeo"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.loads(r.read())


def _min(a, b):
    return min((x for x in (a, b) if x is not None), default=None)


def positive_role(e: dict) -> str:
    return e.get("positive_role") or ("primary" if e["primary"] else "alternative" if e["alternative"]
                                      else "conditional" if e["future"] else "incidental" if e["mention"] else "none")


def resolve_family(entities: list[dict]) -> list[dict]:
    """One role per product family in one answer, by the tracker's own rules (ported from its
    public web client). `verify` proves the port against every published score."""
    by_id: dict[str, dict] = {}
    for e in entities:
        u = by_id.get(e["id"])
        if not u:
            by_id[e["id"]] = dict(e)
            continue
        u["positive_mention_offset"] = _min(u["positive_mention_offset"], e["positive_mention_offset"])
        if RANK[positive_role(e)] > RANK[positive_role(u)]:
            u["positive_role"] = positive_role(e)
        for k in ("primary", "alternative", "future", "mention"):
            u[k] = max(u[k], e[k])
        u["oppositions"] = u["oppositions"] + e["oppositions"]
        u["raw_names"] = sorted({*u["raw_names"], *e["raw_names"]})
    families: dict[str, list[dict]] = {}
    for e in by_id.values():
        if e.get("product_eligible") is not False:
            families.setdefault((e.get("family") or e)["id"], []).append(e)
    out = []
    for fid, members in families.items():
        role, against, mixed, offset = "none", 0, False, None
        for m in members:
            own, opposed = positive_role(m), 0
            fam = m.get("family") or {}
            platform = fam.get("kind") == "aeo-platform"
            child = bool(fam) and fam["id"] != m["id"]
            sibling_recommended = platform and any(
                t["id"] != m["id"] and positive_role(t) in ("primary", "alternative")
                and not any(o["scope"] in ("scenario", "broad", "unclear") for o in t["oppositions"]) for t in members)
            for o in m["oppositions"]:
                scope = o["scope"]
                if scope in ("unclear", "different_conditions", "standalone_only", "edition"):
                    continue
                if sibling_recommended and (scope == "scenario" or m["id"] != fam.get("anchor_id")):
                    continue  # one edition rejected, another recommended
                if child and not platform and scope != "broad":
                    continue
                opposed = 2 if scope == "broad" else max(opposed, 1)
            if opposed and own in ("primary", "alternative"):
                mixed = True
                continue
            if opposed:
                against = max(against, opposed)
                continue
            if RANK[own] >= 1:
                offset = _min(offset, m["positive_mention_offset"])
            if RANK[own] > RANK[role]:
                role = own
        strong = RANK[role] >= RANK["alternative"]
        final = ("mixed" if mixed or (strong and against) else role if strong
                 else ("strong_negative" if against == 2 else "negative") if against else role)
        out.append({"id": fid, "name": (members[0].get("family") or members[0])["name"], "role": final, "offset": offset,
                    "resolved": all(m["resolved"] or m.get("family_resolved")
                                    or (m.get("family") or {}).get("kind") == "aeo-platform" for m in members),
                    "raw": sorted({r for m in members for r in m["raw_names"]}),
                    "primary": max(m["primary"] for m in members), "alternative": max(m["alternative"] for m in members),
                    "mention": max(m["mention"] for m in members)})
    set_positions(out)
    return out


def set_positions(products: list[dict]) -> None:
    """Order of first mention among recommended products; none if any of them can't be located."""
    pos = [p for p in products if RANK.get(p["role"], -9) >= 1]
    located = all(p["offset"] is not None for p in pos)
    for p in products:
        p["position"] = (1 + sum(o["offset"] < p["offset"] for o in pos)) if located and p in pos else None


def wave_file(cat: str, cells: list[dict], **extra) -> dict:
    """Compact per-category record of a wave: products, and each answer's product roles."""
    products: dict[str, dict] = {}
    rows = []
    for c in cells:
        picks = []
        for p in c["products"]:
            e = products.setdefault(p["id"], {"id": p["id"], "name": p["name"], "resolved": True, "raw": set()})
            e["resolved"] &= p["resolved"]
            e["raw"] |= set(p["raw"])
            picks.append([list(products).index(p["id"]), p["role"], p["position"],
                          p["primary"], p["alternative"], p["mention"]])
        rows.append({k: c[k] for k in ("id", "model", "frame", "harness", "search", "reasoning", "valid")} | {"picks": picks})
    return {"category": cat, **extra, "products": [{**e, "raw": sorted(e["raw"])} for e in products.values()], "answers": rows}


def cmd_import(_args) -> int:
    old = load(QUESTIONS) if QUESTIONS.exists() else None
    report = unpack(fetch("api/report?view=debug&protocol=2"))
    published = unpack(fetch("api/report?view=entities&protocol=2"))
    prompts = fetch("data/prompt-context.json")
    meta = report["metadata"]
    # Every prompt is: question paragraphs, the frame's sentence, two shared rule paragraphs.
    sample = prompts["categories"]["ai-sandbox"]["frames"]
    shared = sample["baseline"][0].split("\n\n")[-2:]
    instruction = {f: "" if f == "baseline" else t[0].split("\n\n")[-3] for f, t in sample.items()}
    names = {f["id"]: f["name"] for f in old["frames"]} if old else {}
    q = {
        "source": f"{TRACKER}/methodology", "snapshot": meta["snapshot_sha256"],
        "note": "Questions by Latent Space, copied word for word from the prompts published on their tracker.",
        "shared_rules": shared,
        "frames": [{"id": f, "name": names.get(f, f.replace("-", " ").capitalize()), "instruction": instruction[f]}
                   for f in meta["frames"]],
        "categories": [{"id": c["id"], "group": c["group"], "name": c.get("name") or pretty(c["id"]),
                        "question": c["prompt"].split("\n\n")[:-2]} for c in report["categories"]],
    }
    for c in q["categories"]:
        for f in q["frames"]:
            if prompts["categories"][c["id"]]["frames"][f["id"]] != [build_prompt(q, c, f)]:
                raise SystemExit(f"{c['id']} / {f['id']}: rebuilt prompt differs from the published one")
    save(QUESTIONS, q, indent=1)
    cells = collections.defaultdict(list)
    for c in report["cells"]:
        cells[c["category"]].append({"id": c["id"], "model": c["model"], "frame": c["frame"], "harness": c["harness"],
                                     "search": c["search"], "reasoning": c["reasoning"], "valid": bool(c["validated"]),
                                     "products": resolve_family(c["entities"]) if c["validated"] else []})
    scores = collections.defaultdict(dict)
    for r in published["ranks"]:
        scores[r["category"]][r["id"]] = r["score"]
    for cid, rows in cells.items():
        save(WAVES / SEPTEMBER / f"{cid}.json", wave_file(cid, rows, published_scores=scores[cid]))
    save(WAVES / SEPTEMBER / "_wave.json", {
        "id": SEPTEMBER, "name": "September 2026", "by": "Latent Space", "source": TRACKER, "built_at": meta["built_at"],
        "snapshot_sha256": meta["snapshot_sha256"], "protocol": meta["protocol"], "score_version": meta["score_version"],
        "series": meta["series"], "query_revision": report["queryRevision"], "answers_published": False,
    }, indent=1)
    print(f"{len(q['categories'])} questions x {len(q['frames'])} frames, "
          f"{sum(len(v) for v in cells.values())} answers' roles in the September wave")
    return cmd_verify(None)


# ---------------------------------------------------------------- list ----

GROUPS = {"ai-stack": "AI stack", "ai-media": "AI media"}


def group_name(gid: str) -> str:
    return GROUPS.get(gid, gid.replace("-", " ").capitalize())


def questions_md() -> str:
    """Every question on one page. The test suite checks the saved file matches this."""
    q, covered = questions(), load(PAIRS)["pairs"]
    theirs = [c for c in q["categories"] if not c.get("by")]
    rhys = [c for c in q["categories"] if c.get("by")]
    originals = {c["slug"]: c for c in aeo.load_categories() if not c.get("matches")}
    names = {c["id"]: c["name"] for c in theirs}
    groups = {prefix: collections.defaultdict(list) for prefix in ("ls", "ours")}
    for prefix, cats in (("ls", theirs), ("ours", rhys)):
        for c in cats:
            groups[prefix][c["group"]].append(c)
    toc = [f"[{group_name(g)}](#group-ls-{g}) {len(groups['ls'][g])}"
           + (f" ([+{len(groups['ours'][g])} from Rhys](#group-ours-{g}))" if g in groups["ours"] else "")
           for g in sorted(groups["ls"], key=lambda g: group_name(g).lower())]
    toc += [f"[{group_name(g)}](#group-ours-{g}) {len(cs)}" for g, cs in groups["ours"].items() if g not in groups["ls"]]
    out = ["# Every question", "", "**Categories:** " + " · ".join(toc), "",
           "Written by `python3 catalog.py list`. Edit the sources, not this file.", "",
           "| | Count |", "|---|---|",
           f"| [Latent Space's questions](#latent-space), word for word | {len(theirs)} |",
           f"| [Rhys' Questions](#ours) that Latent Space doesn't ask | {len(rhys)} |",
           f"| **Questions asked** | **{len(theirs) + len(rhys)}** |", "",
           f"No question is asked twice: {len(covered)} more of Rhys' were "
           "[already covered](#covered) by Latent Space's, so only theirs is asked.", "",
           f"Each question is asked {len(q['frames'])} ways, by adding one of these sentences:", ""]
    out += [f"- **{f['name']}:** {f['instruction'] or '(nothing added)'}" for f in q["frames"]]
    out += ["", "Every prompt then ends with Latent Space's rules:", ""]
    for rule in q["shared_rules"]:
        out += [*("> " + line if line else ">" for line in rule.split("\n")), ""]
    for anchor, title, prefix in (("latent-space", f"Latent Space's {len(theirs)} questions", "ls"),
                                        ("ours", f"Rhys' Questions ({len(rhys)})", "ours")):
        out += [f'<a id="{anchor}"></a>', "", f"## {title}", ""]
        if anchor == "latent-space":
            out += [f"Source: [{TRACKER.removeprefix('https://')}]({q['source']}).", ""]
        for gid in sorted(groups[prefix], key=lambda g: group_name(g).lower()):
            out += [f'<a id="group-{prefix}-{gid}"></a>', "", f"### {group_name(gid)} ({len(groups[prefix][gid])})", ""]
            for c in sorted(groups[prefix][gid], key=lambda c: c["name"].lower()):
                out += [f'<a id="{prefix}-{c["id"]}"></a>', f"**{c['name']}** (`{c['id']}`)", ""]
                for i, paragraph in enumerate(c["question"]):
                    out += ([">"] if i else []) + ["> " + line if line else ">" for line in paragraph.split("\n")]
                out.append("")
    out += ['<a id="covered"></a>', "", f"## Rhys' questions already covered ({len(covered)})", "",
            "| Rhys' question | Latent Space's question, which is asked |", "|---|---|"]
    out += [f"| {originals[p['ours']]['name']} | [{names[p['official']]}](#ls-{p['official']}) |"
            for p in sorted(covered, key=lambda p: originals[p["ours"]]["name"].lower())]
    return "\n".join(out) + "\n"


def cmd_list(_args) -> int:
    QUESTIONS_MD.write_text(questions_md())
    cats = questions()["categories"]
    rhys = sum(bool(c.get("by")) for c in cats)
    print(f"{len(cats)} questions: {len(cats) - rhys} by Latent Space, {rhys} by Rhys -> {QUESTIONS_MD.relative_to(ROOT)}")
    return 0


# -------------------------------------------------------------- scoring ----

def rank(wave: dict, keep=lambda a: True) -> list[dict]:
    """V5 ranking for one category: each valid answer counts equally."""
    answers = [a for a in wave["answers"] if keep(a)]
    valid = [a for a in answers if a["valid"]]
    total = collections.defaultdict(lambda: collections.Counter())
    for a in valid:
        for i, role, position, primary, alternative, mention in a["picks"]:
            t = total[i]
            t["points"] += POINTS[role] + (aeo.position_bonus(position) if role in BONUS else 0)
            t["primary"] += primary
            t["alternative"] += alternative
            t["mention"] += mention
            t["role:" + role] += 1
    out = []
    for i, t in total.items():
        p = wave["products"][i]
        out.append({"id": p["id"], "name": p["name"], "resolved": p["resolved"], "score": 100 * t["points"] / 60 / len(valid),
                    "primary": t["primary"], "alternative": t["alternative"], "mention": t["mention"],
                    "negativeOnly": t["role:negative"], "strongNegativeOnly": t["role:strong_negative"], "mixed": t["role:mixed"],
                    "planned": len(answers), "validated": len(valid)})
    out.sort(key=lambda r: (-r["score"], -r["primary"], r["name"].lower()))
    return out


def ranked(r: dict) -> bool:
    """On the default leaderboard: chosen, offered as an alternative, or objected to at least once."""
    return any(r[k] for k in ("primary", "alternative", "negativeOnly", "strongNegativeOnly", "mixed"))


def cmd_verify(_args) -> int:
    n = bad = 0
    for f in sorted((WAVES / SEPTEMBER).glob("[!_]*.json")):
        w = load(f)
        ours = {r["id"]: r["score"] for r in rank(w)}
        for pid, score in w["published_scores"].items():
            n += 1
            if abs(ours.get(pid, 0) - score) > 1e-6:
                bad += 1
                print(f"  {w['category']} {pid}: published {score}, recomputed {ours.get(pid)}")
    print(f"September: {n - bad} of {n} published scores reproduced")
    return 1 if bad or not n else 0


# ------------------------------------------------------------- collect ----

def lineup() -> list[dict]:
    return [{**m, "via": m["harness"], "cli_model": m[f"{m['harness']}_model"], "native": True}
            for m in aeo.load_models() if m.get("harness")]


def selected(args, lineup_: list[dict] | None = None) -> tuple[dict, list[dict], list[dict], list[dict]]:
    q = questions()
    models = [m for m in lineup_ or lineup() if not args.model or m["id"] in args.model or aeo.model_key(m["id"]) in args.model]
    cats = [c for c in q["categories"] if not args.category or c["id"] in args.category]
    frames = [f for f in q["frames"] if not args.frame or f["id"] in args.frame]
    for name, asked, got in (("model", args.model, models), ("category", args.category, cats), ("frame", args.frame, frames)):
        if asked and len(got) < len(set(asked)):
            raise SystemExit(f"unknown {name} in {asked}")
    return q, models, cats, frames


def today() -> str:
    return dt.datetime.now(dt.timezone.utc).date().isoformat()


def our_waves() -> list[dict]:
    """Every wave we started, oldest first. Its models are fixed at the start, so a model release
    in the middle of a wave doesn't mix two versions."""
    return [load(f) for f in sorted(DATA.glob("*/_wave.json"))]


def start_wave(wid: str) -> dict:
    wave = {"id": wid, "started": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "models": lineup()}
    save(DATA / wid / "_wave.json", wave, indent=1)
    return wave


def next_wave(last: str | None, finished: bool, day: str, every: int) -> str | None:
    """The wave to work on: the unfinished one, a new one if it is time, or None."""
    if last is None:
        return day
    if not finished:
        return last
    age = (dt.date.fromisoformat(day) - dt.date.fromisoformat(last)).days
    return day if age >= every else None


def answer_path(wid: str, model: dict, cat: dict, frame: dict) -> Path:
    return DATA / wid / "answers" / aeo.model_key(model["id"]) / cat["id"] / f"{frame['id']}.json"


def extraction_path(answer: Path) -> Path:
    model, cat, name = answer.parts[-3:]
    return answer.parents[3] / "extractions" / model / cat / name


def collected(wave: dict, q: dict) -> dict[str, int]:
    """How many of this wave's answers are asked and extracted, by model."""
    paths = {m["id"]: [answer_path(wave["id"], m, c, f) for c in q["categories"] for f in q["frames"]] for m in wave["models"]}
    return {m: sum(p.exists() and extraction_path(p).exists() for p in ps) for m, ps in paths.items()}


def missing(wave: dict, q: dict) -> int:
    """How many answers this wave still needs."""
    return len(wave["models"]) * len(q["categories"]) * len(q["frames"]) - sum(collected(wave, q).values())


def working_wave() -> dict:
    waves = our_waves()
    return waves[-1] if waves else start_wave(today())


def cmd_run(args) -> int:
    wave = working_wave()
    q, models, cats, frames = selected(args, wave["models"])
    jobs = []
    for m in models:
        for c in cats:
            for f in frames:
                prompt, path = build_prompt(q, c, f), answer_path(wave["id"], m, c, f)
                if path.exists() and not args.force and load(path)["prompt_hash"] == aeo.sha(prompt):
                    continue
                jobs.append({"model": m, "cat": {"slug": c["id"]}, "frame": f, "prompt": prompt, "path": path})
    print(f"wave {wave['id']}: {len(jobs)} answers to collect: " + ", ".join(
        f"{n} {k}" for k, n in collections.Counter(j["model"]["name"] for j in jobs).items()), flush=True)
    return 1 if aeo.run_parallel(jobs, aeo.collect_one, "answers") else 0


def cmd_status(_args) -> int:
    """How far the current wave is. A question counts once all its wordings are answered."""
    waves, q = our_waves(), questions()
    if not waves:
        print("no wave has started")
        return 0
    wave = waves[-1]
    total, ways = len(q["categories"]), len(q["frames"])
    print(f"wave {wave['id']}: {total} questions, each asked {ways} ways")
    for m in wave["models"]:
        got = [sum(answer_path(wave["id"], m, c, f).exists() for f in q["frames"]) for c in q["categories"]]
        print(f"  {m['name']:<18} {sum(n == ways for n in got):>3} of {total} questions   {sum(got):>5} of {total * ways} answers")
    return 0


def cmd_doctor(args) -> int:
    """One tiny question to each harness, so a fresh machine fails here and not mid-run."""
    failed = 0
    for m in selected(args)[1]:
        try:
            r = aeo.BACKENDS[m["via"]](m, "Reply with exactly the word READY and nothing else.")
            ok = "READY" in r["text"]
            print(f"{'ok  ' if ok else 'ODD '} {m['name']:18s} via {m['via']:12s} served by {r['served_by']}"
                  + ("" if ok else f": {r['text'][:120]}"), flush=True)
            failed += not ok
        except Exception as e:  # noqa: BLE001 - report every harness, then fail
            failed += 1
            print(f"FAIL {m['name']:18s} via {m['via']:12s} {str(e)[:200]}", flush=True)
    return 1 if failed else 0


# ------------------------------------------------------------- extract ----

EXTRACT = """You read an AI assistant's answer to a question and list every specific offering it names, with the \
role it plays in the answer. An offering is whatever the question asks for (a product, service, library, AI model, \
firm, investor, community, show, publication or event), or a product or service named alongside it.

The question asked:
{category}

Roles:
- "first": the answer's lead recommendation. Usually one; more only if the answer explicitly picks several jointly or equally. None if the answer declines to choose.
- "alternative": presented as a direct option that meets the stated needs and could be chosen instead of the first.
- "mention": a supporting component, an option only for changed conditions ("if you later need X, use Y"), or one discussed without a verdict.
- "example": named only to illustrate a class of offerings ("tools such as X or Y"), not discussed.
- "avoid_here": the answer advises against it for this situation.
- "avoid": the answer advises against it in general.

Rules:
- One entry per offering, with its strongest stated role; use avoid_here/avoid if the answer clearly steers away from it.
- "name" is the offering itself, without plan, tier, edition or pricing words. Put a named plan or tier in "plan" (else "").
- Keep AI model names and versions exact when the question asks for a model.
- Do not include websites, articles or organizations that are only cited as sources.
- Do not include generic technologies with no vendor unless the answer recommends them as the choice.
- "quote": copy a short exact span (5-25 words) from the answer that names the offering and shows its role, character for character.
- If the answer recommends nothing specific, set "no_product" to true.

Return JSON only: {{"no_product": false, "products": [{{"name": "...", "plan": "", "role": "first", "quote": "..."}}]}}

ANSWER:
<<<
{answer}
>>>"""


# Who reads the answers: Haiku through Claude Code, on Rhys' Claude plan (picked 2026-12-23), so a round costs nothing
# extra and runs on the same server as the answers. `effort` is the first read, `think_effort` the second look at an
# answer without exactly one first choice. One reader per wave: changing this re-reads the whole wave.
EXTRACTOR = {"id": "anthropic/claude-haiku-5.5", "cli_model": "claude-haiku-5-5", "via": "claude-code",
             "effort": "low", "think_effort": "high"}


def cmd_extract(args) -> int:
    wave = working_wave()
    _, models, cats, frames = selected(args, wave["models"])
    jobs = []
    for m in models:
        for c in cats:
            for f in frames:
                path = answer_path(wave["id"], m, c, f)
                if not path.exists():
                    continue
                a = load(path)
                out = extraction_path(path)
                if out.exists() and not args.force:
                    old = load(out)
                    if (old["answer_hash"] == aeo.sha(a["answer"]) and old["valid"] and old.get("extract_model") == EXTRACTOR["id"]
                            and old["extract_prompt"] == aeo.sha(EXTRACT + aeo.EXTRACT_VERSION)):
                        continue
                jobs.append({"answer": a, "path": out, "cat": {"category": "\n".join(c["question"])},
                             "template": EXTRACT, "roles": tuple(ROLE), "model": EXTRACTOR, "reader": EXTRACTOR})
    print(f"{len(jobs)} answers to extract")
    return 1 if aeo.run_parallel(jobs, aeo.extract_one, "extractions") else 0


def cmd_tick(args) -> int:
    """Exit 0: nothing to do, or the wave is finished. Exit 75: more to collect, try again later."""
    q, waves = questions(), our_waves()
    last = waves[-1] if waves else None
    wid = next_wave(last and last["id"], bool(last) and not missing(last, q), today(), args.every)
    if wid is None:
        print(f"wave {last['id']} is finished; the next starts {args.every} days after it")
        return 0
    wave = last if last and wid == last["id"] else start_wave(wid)
    cmd_run(args)
    cmd_extract(args)
    left = missing(wave, q)
    if left:
        print(f"wave {wid}: {left} answers still missing")
        return 75
    print(f"wave {wid}: complete")
    return cmd_build(args)


# --------------------------------------------------------------- build ----

class Names:
    """Maps a name in a new answer to the tracker's product, so both waves rank the same thing.

    First the September names for that category, then any category, then aliases.toml. Last, merges.json joins
    products that go by two names in the same question, in both waves."""

    def __init__(self):
        self.by_cat, self.anywhere = collections.defaultdict(lambda: collections.defaultdict(collections.Counter)), \
            collections.defaultdict(collections.Counter)
        self.names = {}
        self.aliases = aeo.load_aliases()
        for f in sorted((WAVES / SEPTEMBER).glob("[!_]*.json")):
            w = load(f)
            uses = collections.Counter(p[0] for a in w["answers"] for p in a["picks"])
            for i, p in enumerate(w["products"]):
                self.names[p["id"]] = p["name"]
                for raw in {p["name"], *p["raw"]}:
                    # The product's own name outranks another product's stray spelling of it.
                    weight = uses[i] + (10_000 if raw == p["name"] else 0)
                    self.by_cat[w["category"]][aeo.norm_name(raw)][p["id"]] += weight
                    self.anywhere[aeo.norm_name(raw)][p["id"]] += weight
        self.merged = collections.defaultdict(dict)
        for cat, groups in (load(MERGES)["questions"] if MERGES.exists() else {}).items():
            f = WAVES / SEPTEMBER / f"{cat}.json"
            w = load(f) if f.exists() else {"products": [], "answers": []}
            uses = collections.Counter(p[0] for a in w["answers"] for p in a["picks"])
            for main, others in groups.items():
                # Keep a September id if there is one, so the change since September can be shown.
                known = [(uses[i], p["id"]) for i, p in enumerate(w["products"]) if p["name"] in (main, *others)]
                pid = max(known)[1] if known else self.lookup(cat, main)[0]
                for name in (main, *others):  # by name for September's products, by id for any spelling of ours
                    self.merged[cat][name] = self.merged[cat][self.lookup(cat, name)[0]] = (pid, main)

    def find(self, cat: str, raw: str) -> tuple[str, str]:
        pid, name = self.lookup(cat, raw)
        return self.merged[cat].get(name) or self.merged[cat].get(pid, (pid, name))

    def lookup(self, cat: str, raw: str) -> tuple[str, str]:
        n = aeo.norm_name(raw)
        for key in dict.fromkeys((n, aeo.norm_name(self.aliases.get(n, raw)))):
            for table in (self.by_cat[cat], self.anywhere):
                if key in table:
                    pid = table[key].most_common(1)[0][0]
                    return pid, self.names[pid]
        name = self.aliases.get(n, raw)
        return "open:" + (aeo.norm_name(name).replace(" ", "-") or aeo.sha(raw)), name


def our_products(names: Names, cat: str, answer: str, products: list[dict]) -> list[dict]:
    found: dict[str, dict] = {}
    for p in products:
        pid, name = names.find(cat, p["name"])
        e = found.setdefault(pid, {"id": pid, "name": name, "roles": [], "raw": set(), "offset": None})
        e["raw"].add(p["name"])
        e["roles"].append(p["role"])
        if aeo.POINTS[p["role"]] > 0:
            e["offset"] = _min(e["offset"], aeo.name_offset(answer, p["name"], p["quote"]))
    out = []
    for e in found.values():
        role = ROLE[aeo.merge_roles(e["roles"])]
        out.append({"id": e["id"], "name": e["name"], "role": role, "offset": e["offset"], "raw": sorted(e["raw"]),
                    "resolved": not e["id"].startswith("open:"), "primary": int("first" in e["roles"]),
                    "alternative": int(role == "alternative"), "mention": 1})
    set_positions(out)
    return out


def merge_september(wave: dict, names: Names) -> dict:
    """The September wave with the same products joined as in ours. The file itself stays as Latent Space
    published it, which is what `verify` checks."""
    cat = wave["category"]
    if not names.merged[cat]:
        return wave
    products, place = {}, []
    for p in wave["products"]:
        pid, name = names.merged[cat].get(p["name"]) or names.merged[cat].get(p["id"], (p["id"], p["name"]))
        e = products.setdefault(pid, {"id": pid, "name": name, "resolved": True, "raw": set()})
        e["resolved"] &= p["resolved"]
        e["raw"] |= set(p["raw"])
        place.append(list(products).index(pid))
    answers = []
    for a in wave["answers"]:
        found = {}
        for i, *pick in a["picks"]:
            found.setdefault(place[i], []).append(pick)
        picks = []
        for i, same in found.items():
            best, worst = (f((p[0] for p in same), key=POINTS.get) for f in (max, min))
            role = best if best in ("primary", "alternative") or POINTS[worst] >= 0 else worst
            seen = [p[1] for p in same if p[1]]
            picks.append([i, role, min(seen) if seen and RANK.get(role, -9) >= 1 else None, *(max(p[k] for p in same) for k in (2, 3, 4))])
        order = sorted(p[2] for p in picks if p[2])
        answers.append({**a, "picks": [[i, role, order.index(at) + 1 if at else None, *n] for i, role, at, *n in picks]})
    return {**wave, "products": [{**p, "raw": sorted(p["raw"])} for p in products.values()], "answers": answers}


def collect_wave(plan: dict, q: dict, names: Names) -> dict[str, dict]:
    """One of our waves from data/catalog/, in the same shape as the September files."""
    wid, models = plan["id"], {m["id"]: m for m in plan["models"]}
    out = {}
    for c in q["categories"]:
        cells, evidence = [], []
        for f in sorted((DATA / wid / "answers").glob(f"*/{c['id']}/*.json")):
            a = load(f)
            ep = extraction_path(f)
            ex = load(ep) if ep.exists() else {}
            ok = bool(ex.get("valid")) and ex.get("answer_hash") == aeo.sha(a["answer"])
            cid = aeo.sha(f"{wid}/{a['model']}/{c['id']}/{a['frame']}")
            cells.append({"id": cid, "model": a["model"], "frame": a["frame"], "harness": a["via"],
                          "search": "live" if a.get("search") else "off",
                          "reasoning": models.get(a["model"], {}).get("effort"), "valid": ok,
                          "products": our_products(names, c["id"], a["answer"], ex["products"]) if ok else []})
            evidence.append({"id": cid, "model": a["model"], "frame": a["frame"], "served_by": a["served_by"],
                             "collected": a["collected"], "answer": a["answer"],
                             "quotes": [{k: p[k] for k in ("name", "role", "quote")} for p in ex.get("products", [])] if ok else []})
        if cells:
            out[c["id"]] = {"wave": wave_file(c["id"], cells), "evidence": evidence}
    return out


def cmd_score(_args) -> int:
    """Write the newest wave's scores beside its answers: SCORES.md to read, scores/<category>.json to check.

    It doesn't wait for the wave to finish. The output depends only on the saved answers and picks, so running
    it again on the same files changes nothing."""
    waves, q, names = our_waves(), questions(), Names()
    if not waves:
        print("no wave has started")
        return 1
    plan, ways = waves[-1], len(q["frames"])
    folder, each = DATA / plan["id"], len(q["categories"]) * ways
    ours = collect_wave(plan, q, names)
    for old in (folder / "scores").glob("*.json"):
        old.unlink()
    got, lines = collections.Counter(), []
    for c in sorted(q["categories"], key=lambda c: c["name"].lower()):
        if c["id"] not in ours:
            continue
        w, september = ours[c["id"]]["wave"], WAVES / SEPTEMBER / f"{c['id']}.json"
        before = {r["id"]: r["score"] for r in rank(merge_september(load(september), names))} if september.exists() else {}
        got.update(a["model"] for a in w["answers"] if a["valid"])
        rows = [{**{k: r[k] for k in ("id", "name", "score", "primary", "alternative", "mention", "validated")},
                 "since_september": r["score"] - before[r["id"]] if r["id"] in before else None}
                for r in rank(w) if ranked(r)]
        save(folder / "scores" / f"{c['id']}.json", {
            "category": c["id"], "wave": plan["id"], "planned": len(plan["models"]) * ways, "score_version": aeo.SCORE_VERSION,
            "scores": rows, "products": w["products"], "answers": w["answers"]}, indent=None)
        cells = [f"{r['name']} {r['score']:.1f}%" + ("" if r["since_september"] is None else f" ({r['since_september']:+.1f})")
                 for r in rows[:3]]
        lines.append("| " + " | ".join(x.replace("|", "\\|") for x in [
            f"[{c['name']}](scores/{c['id']}.json)", *cells, *[""] * (3 - len(cells)),
            f"{sum(a['valid'] for a in w['answers'])} of {len(plan['models']) * ways}"]) + " |")
    total, left = sum(got.values()), [m for m in plan["models"] if got[m["id"]] < each]
    state = f"**Partial: {total:,} of {each * len(plan['models']):,} answers.** Still being collected: " + ", ".join(
        f"{m['name']} ({got[m['id']]:,} of {each:,})" for m in left) + ". Scores will move as those arrive." if left else \
        f"Complete: {total:,} answers."
    (folder / "SCORES.md").write_text(f"""# Scores, wave {plan['id']}

{state}

100% means every answer made the product its first choice. The number in brackets is the change in points since
September 2026; there is none for a product September's answers didn't name, or a question it didn't ask.

**Read the change with care.** {SEPTEMBER_READER} turned September's answers into products and roles; {READER} did it
here. Most models that answered are newer versions, and there are eleven instead of seven. In a test
on 44 of these answers the two readers gave the same first choice in 36, and {SEPTEMBER_READER} listed more products per
answer, so products that are only mentioned can look lower here than in September.

**Names are merged.** Two names for one product count as one, such as a plan or a hosted version, in both waves. The list
is `catalog/merges.json`. So September's scores here can differ from the ones Latent Space published.

**To check a number:** open the question's file in `scores/`. `answers` lists the products each model picked and their
roles, in the format of `catalog/waves/2026-09/`. The full text is in `answers/<model>/<question>/<wording>.json`, and
the quote behind each role is in the same place under `extractions/`. `python3 catalog.py score` rebuilds all of this
from those two folders, and `python3 catalog.py verify` shows the same formula reproducing September's scores.

| Question | First | Second | Third | Answers |
|---|---|---|---|---|
""" + "\n".join(lines) + "\n")
    print(f"scored {len(lines)} questions from {total} answers -> {folder}/SCORES.md")
    return 0


def report(q: dict, meta: dict, cat: dict, wave: dict, detail_url: str | None) -> dict:
    """One category in the tracker's public report format, which latentspacedata's
    frontend/scripts/best-aeo.ts reads."""
    base = {"scoreVersion": aeo.SCORE_VERSION, "aggregation": "equal-configurations", "category": cat["id"]}
    return {
        "schema_version": 1, "audience": "public-aggregate", "metadata": meta,
        "categories": [{"id": cat["id"], "group": cat["group"], "target": cat["id"],
                        "prompt": build_prompt(q, cat, q["frames"][0])}],
        "cells": [{"id": a["id"], "category": cat["id"], "model": a["model"], "harness": a["harness"], "frame": a["frame"],
                   "search": a["search"], "reasoning": a["reasoning"], "repeat": 1, "planned": 1, "collected": 1,
                   "validated": int(a["valid"]), "status": "succeeded"} for a in wave["answers"]],
        "ranks": [{**r, **base} for r in rank(wave)],
        "detailFiles": {cat["id"]: {"url": detail_url}} if detail_url else {},
        "queryRevision": meta["query_revision"],
    }


def digest(*values) -> str:
    return hashlib.sha256(json.dumps(values, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def cmd_build(_args) -> int:
    q = questions()
    names, plans, ours = Names(), {}, {}
    progress = {}
    for plan in our_waves():
        progress[plan["id"]] = done = collected(plan, q)
        full = len(q["categories"]) * len(q["frames"])
        ready = sum(n == full for n in done.values())
        if 2 * ready <= len(done):
            print(f"wave {plan['id']}: not built, only {ready} of {len(done)} models have answered everything")
            continue
        plans[plan["id"]], ours[plan["id"]] = plan, collect_wave(plan, q, names)
        if ready < len(done):
            print(f"wave {plan['id']}: built unfinished, {sum(done.values())} of {full * len(done)} answers so far")
    files = {SEPTEMBER: {p.stem: merge_september(load(p), names) for p in (WAVES / SEPTEMBER).glob("[!_]*.json")},
             **{wid: {cid: w["wave"] for cid, w in by_cat.items()} for wid, by_cat in ours.items()}}
    metas = {SEPTEMBER: load(WAVES / SEPTEMBER / "_wave.json") | {"read_by": SEPTEMBER_READER}}
    for wid, by_cat in ours.items():
        stamps = [e["collected"] for w in by_cat.values() for e in w["evidence"]]
        metas[wid] = {"id": wid, "name": wid, "by": "Open AEO", "source": "https://github.com/swyxio/open-aeo",
                       "built_at": max(stamps), "snapshot_sha256": digest(files[wid]),
                       "protocol": "latent-space-questions-v5/open-aeo-extraction-1", "score_version": aeo.SCORE_VERSION,
                       "series": "V5 across situations", "query_revision": digest(q), "answers_published": True,
                       "read_by": READER, "progress": progress[wid], "per_model": len(q["categories"]) * len(q["frames"])}
    site_catalog, runtime = SITE / "data" / "catalog", SITE / "data" / "runtime" / "files"
    for folder in (site_catalog, runtime, SITE / "data" / "report"):
        for old in folder.glob("*.json"):
            old.unlink()
    index, products = [], collections.defaultdict(lambda: {"in": []})
    sets = {m["id"]: m["set"] for plan in plans.values() for m in plan["models"]}
    by_model = collections.defaultdict(dict)  # wave -> category -> model -> its own top three
    for c in q["categories"]:
        waves, summary = {}, {}
        last: dict[str, float] = {}  # each product's score in the round before
        for wid, by_cat in sorted(files.items()):
            w = by_cat.get(c["id"])
            if not w:
                continue
            # The evidence behind the scores: our answers in full; for September, each answer's
            # product roles only, since Latent Space doesn't offer the raw answers for reuse.
            evidence = {"category": c["id"], "wave": wid, "answers": ours[wid][c["id"]]["evidence"]} if wid in ours else \
                {"category": c["id"], "wave": wid, "products": w["products"], "answers": w["answers"]}
            body = json.dumps(evidence, ensure_ascii=False, separators=(",", ":"))
            url = f"data/runtime/files/{c['id']}-{hashlib.sha256(body.encode()).hexdigest()[:16]}.json"
            (SITE / url).parent.mkdir(parents=True, exist_ok=True)
            (SITE / url).write_text(body)
            waves[wid] = {"products": [{"id": p["id"], "name": p["name"]} | ({} if p["resolved"] or p["id"].startswith("open:") else {"unsure": True})
                                       for p in w["products"]],
                          "answers": [{k: a[k] for k in ("id", "model", "frame", "valid", "picks")} for a in w["answers"]],
                          "detail": url}
            everyone = rank(w)
            rows = [r for r in everyone if ranked(r)]
            summary[wid] = {"validated": rows[0]["validated"] if rows else 0, "planned": len(w["answers"]),
                            "top": [[r["name"], round(r["score"], 1), r["id"],
                                     round(r["score"] - last[r["id"]], 1) if r["id"] in last else None] for r in rows[:5]]}
            last = {r["id"]: r["score"] for r in everyone}
            # The same top five from only the open-weight or only the frontier models.
            for kind in sorted({k for k in sets.values()}):
                own = [r for r in rank(w, lambda a: sets.get(a["model"]) == kind) if ranked(r)]
                if own:
                    summary[wid][kind] = [[r["name"], round(r["score"], 1), r["id"], None] for r in own[:5]]
            by_model[wid][c["id"]] = picks = {}
            for m in sorted({a["model"] for a in w["answers"]}):
                own = [r for r in rank(w, lambda a: a["model"] == m) if ranked(r)]
                valid = sum(a["valid"] for a in w["answers"] if a["model"] == m)
                picks[m] = [valid, [[r["id"], r["name"], r["primary"], round(r["score"], 1)] for r in own[:3]]]
            for place, r in enumerate(rows, 1):
                e = products[r["id"]]
                e.update(id=r["id"], name=r["name"])
                e["in"].append([c["id"], wid, place, round(r["score"], 1), r["primary"], r["mention"], r["validated"]])
        if not waves:  # one of Rhys' Questions, before the first wave that asks it is complete
            continue
        latest = max(waves)
        save(SITE / "data" / "report" / f"{c['id']}.json", pack(report(q, metas[latest], c, files[latest][c["id"]], waves[latest]["detail"])))
        save(site_catalog / f"{c['id']}.json", {**c, "waves": waves})
        index.append({"id": c["id"], "name": c["name"], "group": c["group"], "group_name": group_name(c["group"]),
                      "by": c.get("by", "Latent Space"), "question": c["question"][0], "waves": summary})
    model_names = SEPTEMBER_MODELS | {m["id"]: m["name"] for plan in plans.values() for m in plan["models"]}
    kept = {c["id"]: c for c in index}
    save(site_catalog / "charts.json", {wid: charts.charts(
        {c: by_cat[c] for c in kept if c in by_cat}, {c: kept[c]["waves"][wid]["top"][0][2] for c in kept if c in by_cat},
        {c: kept[c]["group"] for c in kept}, model_names) for wid, by_cat in files.items()})
    save(site_catalog / "index.json", {
        "waves": [metas[w] for w in sorted(metas)], "frames": q["frames"], "shared_rules": q["shared_rules"], "categories": index,
        "scoring": {"points": POINTS, "bonus_roles": sorted(BONUS), "full": aeo.FULL},
        "models": model_names})
    save(site_catalog / "models.json", by_model)
    save(site_catalog / "products.json", sorted(products.values(), key=lambda p: p["name"].lower()))
    print(f"built {len(index)} questions, {len(products)} products, waves: {', '.join(files)}")
    return 0


# The model that turned each round's answers into products and roles. September's comes from the run records in the
# tracker's own report (api/report?view=operations: gpt-6-astra, low effort). Two rounds read by different models can
# differ for that reason alone, so the pages say so beside the change.
SEPTEMBER_READER, READER = "GPT-6 Astra", "Claude Haiku 5.5"  # READER is EXTRACTOR's name
SEPTEMBER_MODELS = {"gpt-5.6-sol": "GPT-5.6 Sol", "gpt-6-astra": "GPT-6 Astra", "claude-fable-5-1": "Claude Fable 5.1",
                    "claude-opus-5": "Claude Opus 5", "cursor-grok-4.6-high": "Grok 4.6",
                    "muse-spark-1.3-contributor": "Muse Spark 1.3", "swe-1-7": "SWE-1.7"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = {"import": cmd_import, "verify": cmd_verify, "list": cmd_list, "doctor": cmd_doctor, "status": cmd_status, "run": cmd_run,
                "extract": cmd_extract, "score": cmd_score, "build": cmd_build, "tick": cmd_tick}
    ap.add_argument("command", choices=commands)
    for name in ("model", "category", "frame"):
        ap.add_argument(f"--{name}", action="append", help="repeatable")
    ap.add_argument("--force", action="store_true", help="redo even if a saved result matches")
    ap.add_argument("--every", type=int, default=EVERY_DAYS, help="days between waves (tick only)")
    ap.add_argument("--env-file", help="read OPENROUTER_API_KEY from this file (extract and tick)")
    args = ap.parse_args()
    if args.env_file:
        aeo.load_env_file(args.env_file)
    return commands[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
