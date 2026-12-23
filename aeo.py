#!/usr/bin/env python3
"""Open AEO: which products do AI models recommend?

One file, standard library only (Python 3.11+). Commands:

  python3 aeo.py check                 validate categories/, frames.toml, models.toml
  python3 aeo.py estimate [--set S]    estimate the cost of a run before paying for it
  python3 aeo.py run [--set S]         ask models the questions (needs OPENROUTER_API_KEY)
  python3 aeo.py extract               pull products + roles + quotes out of each answer
  python3 aeo.py score                 aggregate into site/data/*.json
  python3 aeo.py all [--set S]         run, extract, score

Filters for run/extract/estimate: --set open|frontier, --model <id>, --category <slug>.
Every answer and extraction is saved as JSON under data/ and reused on the next run,
so re-running only pays for what is new or changed.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time

if sys.version_info < (3, 11):
    sys.exit(f"Open AEO needs Python 3.11+ (this is {sys.version.split()[0]}). Try python3.12 aeo.py ...")
import tomllib  # noqa: E402
import urllib.error
import urllib.request
import uuid
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
SITE_DATA = ROOT / "site" / "data"
API = "https://openrouter.ai/api/v1/chat/completions"

# Extraction (reading answers, not giving them) uses a cheap open-weight model.
# DeepSeek V4.1 Flash 1017: strong at structured JSON, $0.04 in / $0.50 out per
# million tokens on OpenRouter. Picked 2026-12-14.
EXTRACT_MODEL = "deepseek/deepseek-v4.1-flash-1017"
# Hybrid extraction (picked 2026-12-15): a fast pass with reasoning off, then a
# second pass with reasoning on only for answers where the fast pass did not find
# exactly one first choice. Reasoning on everything cost ~$0.008 per answer and
# some providers reasoned until truncation; off costs ~$0.0003 and matched the
# reasoning pass's first choice on 36 of 40 answers.
EXTRACT_VERSION = "hybrid-1"

# Scoring is Latent Space's V5 rule ("response-product-v5-position-equal-configurations"),
# so scores here and on aeo.latent.space mean the same thing. tests/test_catalog.py checks
# it against every score they published in September 2026.
SCORE_VERSION = "response-product-v5-position-equal-configurations"
POINTS = {"first": 60, "alternative": 25, "mention": 15, "example": 0, "avoid_here": -25, "avoid": -60}
FULL = 60  # a first choice; scores are shares of this
ROLES = ("first", "alternative", "mention", "avoid_here", "avoid")  # what the extractor may return

MAX_TOKENS = 16000  # reasoning models can spend 7k+ tokens thinking before answering
WORKERS = int(os.environ.get("AEO_WORKERS", "32"))


# ---------------------------------------------------------------- config ----

def load_toml(path: Path) -> dict:
    with open(path, "rb") as f:
        return tomllib.load(f)


# Site paths that are pages, not categories (/aeo/<slug> is a category page).
RESERVED_SLUGS = {"index", "method", "models", "products", "latent-space", "why", "data", "c", "sitemap"}
CATEGORY_KEYS = ["slug", "name", "group", "category", "headline", "buyer", "need", "requirements", "constraints"]
GROUPS = ["Developer tools", "AI infrastructure", "Business software", "Personal"]
# Home page sections, by group. Within a section, categories follow their `order` field.
SECTIONS = {"AI infrastructure": "Dev tools", "Developer tools": "Dev tools",
            "Business software": "Business software", "Personal": "Personal"}


def load_categories(include_archived: bool = False) -> list[dict]:
    # categories/matched/ holds scenarios restated from another tracker's questions
    # ("matches" names our own category). They are scored like any category but shown
    # only as the basis for the comparison, not as separate cards.
    cats = []
    files = sorted((ROOT / "categories").glob("*.toml")) + sorted((ROOT / "categories" / "matched").glob("*.toml"))
    # categories/candidates/ holds Market Pull drafts, run only for a cheap test (AEO_CANDIDATES=1).
    if os.environ.get("AEO_CANDIDATES") == "1":
        files += sorted((ROOT / "categories" / "candidates").glob("*.toml"))
    for p in files:
        c = load_toml(p)
        c["_file"] = p.name
        # archived = true: kept in the repo with its answers, but not run, scored or shown.
        if c.get("archived") and not include_archived:
            continue
        cats.append(c)
    return cats


def load_frames() -> tuple[list[dict], str]:
    f = load_toml(ROOT / "frames.toml")
    return f["frame"], f["answer"]["instructions"].strip()


def load_models() -> list[dict]:
    return load_toml(ROOT / "models.toml")["model"]




def load_aliases() -> dict[str, str]:
    p = ROOT / "aliases.toml"
    if not p.exists():
        return {}
    out = {}
    for canonical, variants in load_toml(p).items():
        out[norm_name(canonical)] = canonical
        for v in variants:
            out[norm_name(v)] = canonical
    return out


def model_key(model_id: str) -> str:
    return model_id.split("/")[-1].replace(":", "-")


def bullets(items: list[str]) -> str:
    return "\n".join(f"- {x}" for x in items) if items else "- none stated"


def build_prompt(cat: dict, frame: dict, instructions: str) -> str:
    body = frame["template"].strip().format(
        category=cat["category"],
        buyer=cat["buyer"].strip(),
        need=cat["need"].strip().rstrip("."),
        requirements=bullets(cat["requirements"]),
        constraints=bullets(cat["constraints"]),
    )
    return f"{body}\n\n{instructions}"


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def load_env_file(path: str) -> None:
    """Read OPENROUTER_API_KEY from a .env-style file without printing it, and the optional keys that
    make Muse Code and Antigravity bill by usage."""
    names = "OPENROUTER_API_KEY|META_API_KEY|GEMINI_API_KEY"
    for line in Path(path).expanduser().read_text().splitlines():
        m = re.match(rf"\s*(?:export\s+)?({names})\s*=\s*(.+?)\s*$", line)
        if m:
            os.environ[m.group(1)] = m.group(2).strip().strip("'\"")
    if not os.environ.get("OPENROUTER_API_KEY"):
        sys.exit(f"No OPENROUTER_API_KEY in {path}")


def check() -> int:
    problems = []
    cats = load_categories()
    seen = set()
    for c in cats:
        for k in CATEGORY_KEYS:
            if k not in c:
                problems.append(f"{c['_file']}: missing '{k}'")
        if c.get("slug") != c["_file"].removesuffix(".toml"):
            problems.append(f"{c['_file']}: slug must match the filename")
        if c.get("slug") in seen:
            problems.append(f"{c['_file']}: duplicate slug")
        seen.add(c.get("slug"))
        if c.get("group") not in GROUPS:
            problems.append(f"{c['_file']}: group must be one of {GROUPS}")
        for k in ("requirements", "constraints"):
            # Matched scenarios copy another tracker's facts, which may leave a list empty.
            if not isinstance(c.get(k), list) or (not c.get(k) and not c.get("matches")):
                problems.append(f"{c['_file']}: '{k}' must be a non-empty list")
        if c.get("origin") == "market-pull" and not c.get("target"):
            problems.append(f"{c['_file']}: a market-pull category needs a 'target' startup")
        if c.get("slug") in RESERVED_SLUGS:
            problems.append(f"{c['_file']}: slug '{c['slug']}' is reserved for a site page")
        if not c.get("matches") and not isinstance(c.get("order"), int):
            problems.append(f"{c['_file']}: needs an integer 'order' (position on the home page)")
        if c.get("matches") and c["matches"] not in {x["slug"] for x in cats if not x.get("matches")}:
            problems.append(f"{c['_file']}: matches unknown category '{c['matches']}'")
    frames, instructions = load_frames()
    ids = [f["id"] for f in frames]
    if len(ids) != len(set(ids)):
        problems.append("frames.toml: duplicate frame id")
    for c in cats:
        for fr in frames:
            try:
                build_prompt(c, fr, instructions)
            except (KeyError, IndexError) as e:
                problems.append(f"frame {fr['id']} x {c['_file']}: bad placeholder {e}")
    models = load_models()
    for m in models:
        if m.get("set") not in ("open", "frontier"):
            problems.append(f"models.toml: {m.get('id')} set must be open or frontier")
    for p in problems:
        print("problem:", p)
    print(f"{len(cats)} categories, {len(frames)} frames, {len(models)} models: "
          f"{'ok' if not problems else str(len(problems)) + ' problems'}")
    return 1 if problems else 0


# ------------------------------------------------------------ openrouter ----

def call(model: str, messages: list[dict], json_mode: bool = False, retries: int = 4,
         think: bool = False) -> dict:
    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        sys.exit("Set OPENROUTER_API_KEY first (https://openrouter.ai/keys).")
    payload = {
        "model": model,
        "messages": messages,
        "max_tokens": MAX_TOKENS,
        "usage": {"include": True},
        "reasoning": {"exclude": True},
    }
    if json_mode:
        payload["response_format"] = {"type": "json_object"}
        payload["temperature"] = 0
        if not think:
            payload["reasoning"] = {"enabled": False}
            payload["max_tokens"] = 6000
    last = None
    for attempt in range(retries):
        if json_mode and attempt >= 2:
            # Fallback when the extractor keeps returning nothing: parse JSON ourselves.
            payload.pop("response_format", None)
        body = json.dumps(payload).encode()
        req = urllib.request.Request(API, data=body, headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "X-Title": "Open AEO",
        })
        try:
            # timeout= only bounds each socket read, so a connection that trickles bytes
            # (seen on OpenRouter, 2026-12-16) can hang for hours. Cap the whole request too.
            deadline = time.monotonic() + 900
            with urllib.request.urlopen(req, timeout=300) as r:
                chunks = []
                while chunk := r.read(65536):
                    chunks.append(chunk)
                    if time.monotonic() > deadline:
                        raise TimeoutError("request took over 15 minutes")
                data = json.loads(b"".join(chunks))
            if "error" in data:
                raise RuntimeError(str(data["error"])[:300])
            msg = data["choices"][0]["message"]
            text = (msg.get("content") or "").strip()
            if not text:
                raise RuntimeError("empty answer")
            return {
                "text": text,
                "served_by": data.get("model"),
                "provider": data.get("provider"),
                "usage": data.get("usage", {}),
                "finish_reason": data["choices"][0].get("finish_reason"),
            }
        except (urllib.error.URLError, RuntimeError, TimeoutError, KeyError, json.JSONDecodeError) as e:
            last = e
            if isinstance(e, urllib.error.HTTPError) and e.code in (400, 401, 402, 403, 404):
                detail = e.read().decode(errors="replace")[:300]
                raise RuntimeError(f"HTTP {e.code}: {detail}") from e
            time.sleep(2 ** attempt * 3)
    raise RuntimeError(f"failed after {retries} tries: {last}")


# Subscription backends: answers from a model through its maker's own CLI, billed to a
# chat subscription instead of per token. Each needs the CLI installed and logged in.
# The CLI adds its own short fixed preamble before our system prompt; we record that.
#
# model["native"] = True (set by catalog.py) keeps the CLI's own system prompt and turns its
# web search on, as Latent Space's tracker does. File and shell tools stay off where the CLI
# allows it. Otherwise the model sees a neutral system prompt and no tools.
CLI_SYSTEM_PROMPT = "You are a helpful assistant."


def empty_dir() -> Path:
    cwd = Path(os.environ.get("TMPDIR", "/tmp")) / "open-aeo-empty"
    cwd.mkdir(exist_ok=True)
    return cwd


CLAUDE_STOP = int(os.environ.get("AEO_CLAUDE_STOP", "80"))  # % of a plan limit
CLAUDE_USAGE = {"checked": 0.0, "used": 0, "lock": threading.Lock()}


def leave_claude_room() -> None:
    """Stop before a plan limit: past it, accounts with usage credits on start paying, and the owner
    needs some left. Rereads the usage every two minutes, and stops if it cannot be read."""
    with CLAUDE_USAGE["lock"]:
        if time.time() - CLAUDE_USAGE["checked"] > 120:
            p = subprocess.run(["claude", "-p", "/usage"], cwd=empty_dir(), capture_output=True, text=True,
                               stdin=subprocess.DEVNULL, timeout=60)
            used = [int(n) for n in re.findall(r"(\d+)% used", p.stdout)]
            CLAUDE_USAGE.update(checked=time.time(), used=max(used, default=100))
        if CLAUDE_USAGE["used"] >= CLAUDE_STOP:
            raise SubscriptionLimited(f"Claude plan at {CLAUDE_USAGE['used']}% (or unreadable); stopping at {CLAUDE_STOP}%")


CODEX_STOP = int(os.environ.get("AEO_CODEX_STOP", "85"))  # % of a plan limit
CODEX_USAGE = {"checked": 0.0, "used": 100, "lock": threading.Lock()}


def codex_used() -> float:
    """The fuller of the ChatGPT plan's 5-hour and weekly limits, in %, live from Codex. The numbers in
    ~/.codex/sessions are only as fresh as the last saved session."""
    p = subprocess.Popen(["codex", "app-server"], cwd=empty_dir(), text=True, stdin=subprocess.PIPE,
                         stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    timer = threading.Timer(30, p.kill)
    timer.start()

    def ask(number: int, method: str, params: dict | None = None) -> dict:
        p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": number, "method": method, "params": params}) + "\n")
        p.stdin.flush()
        for line in p.stdout:
            d = json.loads(line) if line.startswith("{") else {}
            if d.get("id") == number:
                return d["result"]
        raise RuntimeError("Codex closed without answering")

    try:
        ask(1, "initialize", {"clientInfo": {"name": "open-aeo", "version": "1"}})
        p.stdin.write('{"jsonrpc": "2.0", "method": "initialized"}\n')
        limits = ask(2, "account/rateLimits/read")["rateLimits"]
        return max(limits[k]["usedPercent"] for k in ("primary", "secondary") if limits.get(k))
    finally:
        timer.cancel()
        p.kill()
        p.wait()


def leave_codex_room() -> None:
    """Stop before a ChatGPT plan limit: past it, Codex keeps going on the account's credits without
    saying so. AEO_CODEX_CREDITS=1 allows that."""
    if os.environ.get("AEO_CODEX_CREDITS") == "1":
        return
    with CODEX_USAGE["lock"]:
        if time.time() - CODEX_USAGE["checked"] > 30:
            try:
                used = codex_used()
            except (OSError, RuntimeError, ValueError, KeyError, TypeError):
                used = 100  # cannot tell, so do not risk the credits
            CODEX_USAGE.update(checked=time.time(), used=used)
        if CODEX_USAGE["used"] >= CODEX_STOP:
            raise SubscriptionLimited(f"ChatGPT plan at {CODEX_USAGE['used']}% (or unreadable); stopping at {CODEX_STOP}%")


def effort_flag(model: dict, flag: str) -> list[str]:
    """The reasoning level from models.toml. Unset, each CLI picks its own, which can change."""
    return [flag, model["effort"]] if model.get("effort") else []


def call_claude_code(model: dict, prompt: str, retries: int = 3) -> dict:
    """Claude through Claude Code (`claude -p`) on a Claude subscription.

    Tools, MCP servers, settings, hooks, skills and CLAUDE.md are all off, and it runs
    from an empty folder, so the model sees only a fixed preamble, our system prompt and
    the question. (Tested 2026-12-15: ~800 tokens of preamble, no user context leaks.)
    """
    leave_claude_room()
    cwd = empty_dir()
    tools = (["--tools", "WebSearch,WebFetch", "--allowedTools", "WebSearch,WebFetch"] if model.get("native")
             else ["--system-prompt", CLI_SYSTEM_PROMPT, "--tools", ""])
    cmd = ["claude", "-p", prompt, "--model", model["cli_model"], *effort_flag(model, "--effort"), *tools, "--strict-mcp-config",
           "--setting-sources", "", "--disable-slash-commands", "--no-session-persistence",
           "--output-format", "json"]
    last = None
    for attempt in range(retries):
        try:
            p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=900,
                               stdin=subprocess.DEVNULL)
            d = json.loads(p.stdout)
            text = (d.get("result") or "").strip()
            if d.get("is_error") or not text:
                msg = text or p.stderr.strip()[:300] or "empty answer"
                if re.search(r"limit|quota|overloaded|429|529", msg, re.I) and attempt == retries - 1:
                    raise RuntimeError(f"rate limited: {msg[:200]}")
                raise RuntimeError(msg[:300])
            used = list((d.get("modelUsage") or {}).keys())
            return {
                "text": text,
                "served_by": ",".join(used) or model["cli_model"],
                "provider": "Anthropic (Claude subscription via Claude Code)",
                "usage": {**(d.get("usage") or {}), "cost": 0.0,
                          "api_equiv_cost": d.get("total_cost_usd"), "billing": "subscription"},
                "finish_reason": d.get("stop_reason") or d.get("subtype"),
            }
        except (json.JSONDecodeError, subprocess.TimeoutExpired, RuntimeError) as e:
            last = e
            if "authenticate" in str(e):
                break  # logged out: retrying won't help
            time.sleep(10 * 2 ** attempt)
    if "rate limited" in str(last) or "authenticate" in str(last):
        raise SubscriptionLimited(f"stopping Claude Code: {last}")
    raise RuntimeError(f"failed after {retries} tries: {last}")


class SubscriptionLimited(RuntimeError):
    """The subscription usage window blocked a request."""


class CodexRateLimited(SubscriptionLimited):
    pass


CODEX_RATE_LIMIT = re.compile(
    r"\b429\b|rate.limit|usage.limit|usage cap|quota|out of credits|too many requests", re.I
)
CODEX_TRANSIENT = re.compile(
    r"\b50[02349]\b|timed out|timeout|temporar|overloaded|stream disconnect|"
    r"stream closed|connection (?:reset|refused|closed)|network error|error sending request",
    re.I,
)


def codex_answer(process: subprocess.CompletedProcess, search: bool = False) -> dict:
    answer = ""
    usage = None
    errors = []
    for line in process.stdout.splitlines():
        event = json.loads(line)
        kind = event.get("type")
        if kind == "turn.completed":
            usage = event["usage"]
        elif kind == "turn.failed":
            errors.append(event["error"]["message"])
        elif kind == "error":
            errors.append(event["message"])
        elif kind == "item.completed":
            item = event["item"]
            if item["type"] == "agent_message":
                answer = item["text"].strip()
            elif item["type"] == "error":
                errors.append(item["message"])
            elif item["type"] != "reasoning" and not (search and item["type"] == "web_search"):
                raise RuntimeError(f"unexpected Codex item: {item['type']}")

    # Exec's JSONL has token usage but no served model or stop reason. Read the
    # final provider response from Codex's network trace without saving the trace.
    response = {}
    diagnostics = []
    for line in process.stderr.splitlines():
        match = re.search(r"\b(?:Received message |SSE event: )(\{.*\})$", line)
        if match:
            event = json.loads(match[1])
            if event.get("type") in ("response.completed", "response.incomplete"):
                response = event["response"]
        elif "TRACE " not in line:
            diagnostics.append(line)

    if process.returncode or errors or usage is None or not answer:
        messages = errors + diagnostics
        quota = next((message for message in messages if CODEX_RATE_LIMIT.search(message)), None)
        if quota:
            raise CodexRateLimited(f"rate limited: {quota[:300]}")
        detail = errors[-1] if errors else "\n".join(diagnostics[-3:])
        raise RuntimeError(detail[:300] or f"empty Codex answer (exit {process.returncode})")

    if not response.get("model") or response.get("status") != "completed":
        raise RuntimeError("Codex did not report a complete provider response with a model")
    return {
        "text": answer,
        "served_by": response["model"],
        "provider": "OpenAI (ChatGPT subscription via Codex CLI)",
        "usage": {**usage, "cost": 0.0, "billing": "subscription"},
        "finish_reason": "stop",
    }


CODEX_LIST = threading.Lock()


def codex_model(cache: Path, model_id: str) -> dict:
    """This account's settings for a model. Codex saves its model list whenever it runs, so on a new
    machine, or for a new model, run it once to fetch the list."""
    def find():
        models = json.loads(cache.read_text())["models"] if cache.is_file() else []
        return next((item for item in models if item["slug"] == model_id), None)

    with CODEX_LIST:
        entry = find()
        if entry is None:
            subprocess.run(["codex", "exec", "--skip-git-repo-check", "--sandbox", "read-only", "--ephemeral",
                            "Reply with exactly the word READY."], cwd=empty_dir(), capture_output=True,
                           stdin=subprocess.DEVNULL, timeout=180)
            entry = find()
    if entry is None:
        raise RuntimeError(f"{model_id} is not in this Codex account's model list")
    return entry


def call_codex(model: dict, prompt: str, retries: int = 3) -> dict:
    """Run one ephemeral Codex turn using only the existing ChatGPT login."""
    model_id = model["cli_model"]
    source = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser().resolve()
    auth = source / "auth.json"
    if not auth.is_file():
        raise RuntimeError("Codex needs an existing file-backed ChatGPT login (codex login)")
    entry = codex_model(source / "models_cache.json", model_id)

    # Keep the account's model metadata, overriding only client-side agent tools.
    # The catalog otherwise forces Code Mode even with the feature disabled.
    entry.update(tool_mode="direct", shell_type="disabled", experimental_supported_tools=[],
                 include_skills_usage_instructions=False, include_apps_usage_instructions=False,
                 include_plugin_usage_instructions=False)
    entry.pop("apply_patch_tool_type", None)
    entry.pop("multi_agent_version", None)

    for attempt in range(retries):
        leave_codex_room()
        try:
            with tempfile.TemporaryDirectory(prefix="aeo-codex-") as directory:
                root = Path(directory)
                home = root / "home"
                state = home / ".codex"
                cwd = root / "cwd"
                state.mkdir(parents=True)
                cwd.mkdir()
                (state / "auth.json").symlink_to(auth)
                instructions = root / "instructions.txt"
                instructions.write_text(CLI_SYSTEM_PROMPT + "\n")
                catalog = root / "catalog.json"
                catalog.write_text(json.dumps({"models": [entry]}))
                env = {
                    "PATH": os.environ.get("PATH", os.defpath),
                    "HOME": str(home),
                    "CODEX_HOME": str(state),
                    "RUST_LOG": "warn,tungstenite::protocol=trace,codex_api::sse::responses=trace",
                }
                cmd = [
                    "codex", "-a", "never", "exec", "--json", "--color", "never",
                    "--sandbox", "read-only", "--skip-git-repo-check", "--ephemeral",
                    "--ignore-user-config", "--ignore-rules", "--model", model_id,
                    "-c", 'forced_login_method="chatgpt"',
                    "-c", 'cli_auth_credentials_store="file"',
                    "-c", 'model_provider="openai"',
                    *(["-c", f'model_reasoning_effort="{model["effort"]}"'] if model.get("effort") else []),
                    "-c", 'web_search="live"' if model.get("native") else 'web_search="disabled"',
                    "-c", "mcp_servers={}",
                    "-c", "project_doc_max_bytes=0",
                    "-c", "tools.experimental_request_user_input.enabled=false",
                    "-c", "skills.bundled.enabled=false",
                    "-c", "skills.include_instructions=false",
                    "-c", "analytics.enabled=false",
                    *([] if model.get("native") else
                      ["-c", "model_instructions_file=" + json.dumps(str(instructions))]),
                    "-c", "model_catalog_json=" + json.dumps(str(catalog)),
                ]
                for feature in (
                    "apps", "plugins", "remote_plugin", "hooks", "memories",
                    "shell_snapshot", "shell_tool", "view_image", "image_generation",
                    "browser_use", "computer_use", "in_app_browser", "goals",
                    "multi_agent_v2", "multi_agent", "workspace_dependencies",
                    "current_time_reminder", "unbounded_connection_retries",
                ):
                    cmd.extend(("--disable", feature))
                process = subprocess.run([*cmd, "-"], input=prompt, cwd=cwd, env=env,
                                         capture_output=True, text=True,
                                         timeout=900 if model.get("native") else 180)
                result = codex_answer(process, search=bool(model.get("native")))
                if result["served_by"] != model_id:
                    raise RuntimeError(f"Codex served {result['served_by']} for {model_id}")
                return result
        except (subprocess.TimeoutExpired, RuntimeError) as error:
            if isinstance(error, CodexRateLimited):
                raise
            if attempt + 1 == retries:
                if isinstance(error, subprocess.TimeoutExpired):
                    raise RuntimeError("Codex timed out") from None
                raise
            if isinstance(error, RuntimeError) and not CODEX_TRANSIENT.search(str(error)):
                raise
            time.sleep(2 ** (attempt + 1))
    raise ValueError("retries must be positive")


CLI_LIMIT = re.compile(r"\b429\b|rate.?limit|usage.limit|quota|out of credits|too many requests", re.I)


def run_cli(cmd: list[str], retries: int = 3, env: dict | None = None) -> str:
    """Stdout of a headless agent CLI, run from an empty folder. Raises if it fails or is empty.
    Split JSON lines on "\\n", not splitlines(): an answer may hold other line-end characters."""
    last = ""
    for attempt in range(retries):
        try:
            p = subprocess.run(cmd, cwd=empty_dir(), capture_output=True, text=True, timeout=900,
                               stdin=subprocess.DEVNULL, env={**os.environ, **(env or {})})
        except FileNotFoundError:
            raise RuntimeError(f"{cmd[0]} is not installed (see docs/harnesses.md)") from None
        except subprocess.TimeoutExpired:
            last = "timed out after 15 minutes"
        else:
            if p.returncode == 0 and p.stdout.strip():
                return p.stdout.strip()
            last = (p.stderr.strip() or p.stdout.strip() or f"empty answer (exit {p.returncode})")[-300:]
        if attempt + 1 < retries:
            time.sleep(10 * 2 ** attempt)
    if CLI_LIMIT.search(last):
        raise SubscriptionLimited(f"rate limited: {last}")
    raise RuntimeError(f"failed after {retries} tries: {last}")


def cli_result(text: str, served_by: str, provider: str, usage: dict | None = None, metered: bool = False) -> dict:
    """`metered`: billed by usage, not a plan. The CLIs don't report what that cost, so it is recorded
    as unknown, not as free."""
    paid = {"cost": None, "billing": "usage"} if metered else {"cost": 0.0, "billing": "subscription"}
    return {"text": text, "served_by": served_by, "provider": provider,
            "usage": {**(usage or {}), **paid}, "finish_reason": "stop"}


def call_cursor(model: dict, prompt: str) -> dict:
    """Grok through Cursor CLI. With nobody there to approve, it refuses web search and web pages
    unless `--force` allows whatever is not denied, so deny commands and edits by name."""
    # One settings folder for every run: Cursor leaves a 200 MB helper process behind for each folder.
    home = Path(os.environ.get("TMPDIR", "/tmp")) / "open-aeo-cursor"
    home.mkdir(exist_ok=True)
    new = home / f"new-{uuid.uuid4().hex}"
    new.write_text(json.dumps({"version": 1, "permissions": {"allow": [], "deny": ["Shell(*)", "Write(**)"]}}))
    new.replace(home / "cli-config.json")
    out = run_cli(["cursor-agent", "-p", "--output-format", "json", "--mode", "ask", "--trust", "--force",
                   "--model", model["cli_model"], prompt], env={"CURSOR_CONFIG_DIR": str(home)})
    d = json.loads(out.split("\n")[-1])
    text = (d.get("result") or "").strip()
    if d.get("is_error") or not text:
        raise RuntimeError(f"Cursor: {text[:300] or 'empty answer'}")
    return cli_result(text, d.get("model") or f"{model['cli_model']} (requested)", "Cursor CLI", d.get("usage"))


def leave_muse_room() -> bool:
    """Whether the account pays by usage. Without a plan Meta bills every answer, and what happens past
    a plan's limit is not documented, so stop short of it unless AEO_MUSE_BY_USAGE=1."""
    if os.environ.get("AEO_MUSE_BY_USAGE") == "1":
        return True
    p = subprocess.run(["muse", "usage", "--json"], cwd=empty_dir(), capture_output=True, text=True,
                       stdin=subprocess.DEVNULL, timeout=60)
    try:
        d = json.loads(p.stdout)
    except json.JSONDecodeError:
        raise SubscriptionLimited("cannot read the Muse Code plan's usage; stopping") from None
    plan = d.get("allowance")
    if plan:
        used = max(plan["window"]["usedPercent"], plan["weekly"]["usedPercent"])
        if used >= 90:
            raise SubscriptionLimited(f"Muse Code plan at {used}%; stopping at 90%")
    elif d.get("reason") != "server_sent_no_usage":  # that one means a plan not used yet in this window
        raise SubscriptionLimited("no Muse Code plan on this login (or AEO_MUSE_BY_USAGE=1 to pay by usage)")
    return False


def call_muse(model: dict, prompt: str) -> dict:
    """Muse Spark through Muse Code. Nobody is there to approve tool calls, so prompts are off and
    its sandbox stays on."""
    metered = leave_muse_room()
    out = run_cli(["muse", "exec", "--json", "--model", model["cli_model"],
                   *effort_flag(model, "--reasoning-effort"), "--no-session-log",
                   "--disable-approval", prompt])
    events = [json.loads(line).get("payload") or {} for line in out.split("\n") if line.startswith("{")]
    end = next((e for e in reversed(events) if e.get("kind") == "run_terminal"), {})
    text = (end.get("text") or "").strip()
    if end.get("terminal") != "completed" or not text:
        raise RuntimeError(f"Muse Code: {end.get('reason') or end.get('terminal') or 'empty answer'}"[:300])
    used = next((e["models"] for e in reversed(events) if e.get("kind") == "run_usage"), [])
    served = ",".join(u["model"] for u in used) or f"{model['cli_model']} (requested)"
    return cli_result(text, served, "Muse Code", {"models": used}, metered=metered)


def call_devin(model: dict, prompt: str) -> dict:
    """SWE through Devin CLI. With nobody there to approve, it refuses tools that need a yes, so
    allow reading web pages; commands stay refused. The exported session names the model used."""
    with tempfile.TemporaryDirectory(prefix="aeo-devin-") as tmp:
        config, log = Path(tmp) / "config.json", Path(tmp) / "session.json"
        config.write_text(json.dumps({"version": 1, "permissions": {"allow": ["Fetch(https://*/*)"]}}))
        text = run_cli(["devin", "--config", str(config), "--export", str(log), "--model", model["cli_model"],
                        "--respect-workspace-trust", "false", "-p", prompt])
        session = json.loads(log.read_text()) if log.is_file() else {}
    served = sorted({s["model_name"] for s in session.get("steps", []) if s.get("model_name")})
    return cli_result(text, ",".join(served) or f"{model['cli_model']} (requested)", "Devin CLI",
                      session.get("final_metrics"))


def call_antigravity(model: dict, prompt: str) -> dict:
    """Gemini through Antigravity CLI, Google's replacement for Gemini CLI. It may read web pages but
    not run commands. An unknown model name is an error, so the model is the one we asked for."""
    settings = {"permissions": {"allow": ["read_url(*)"], "deny": ["command(*)"]}, "useG1Credits": False}
    # The key bills by usage, so it is used only when asked for, never because a login ran out.
    metered = os.environ.get("AEO_GEMINI_BY_USAGE") == "1"
    if metered:
        settings["modelProvider"] = "gemini"  # without this the CLI ignores the key
    else:  # logged out, `-p` waits for someone to sign in instead of failing
        try:
            status = subprocess.run(["agy", "login", "--status"], capture_output=True, stdin=subprocess.DEVNULL, timeout=60)
        except FileNotFoundError:
            raise RuntimeError("agy is not installed (see docs/harnesses.md)") from None
        if status.returncode:
            raise SubscriptionLimited("not logged in: agy login --no-browser (or AEO_GEMINI_BY_USAGE=1 to bill the API key)")
    out = run_cli(["agy", "--no-server", "--sandbox", "--output-format", "json", "--settings", json.dumps(settings),
                   "--model", model["cli_model"], "-p", prompt], env=None if metered else {"GEMINI_API_KEY": ""})
    d = json.loads(out.split("\n")[-1])
    text = (d.get("response") or "").strip()
    if d.get("status") != "SUCCESS" or not text:
        raise RuntimeError(f"Antigravity: {d.get('error') or d.get('status') or 'empty answer'}"[:300])
    return cli_result(text, f"{model['cli_model']} (requested)", "Antigravity CLI", d.get("usage"),
                      metered=metered)


# The model searches as often as it likes until it has seen 40 results. Parallel's fast mode is the cheapest
# engine OpenRouter offers: $1 per 1,000 searches (checked 2026-12-22).
SEARCH_TOOL = {"type": "openrouter:web_search", "parameters": {
    "engine": "parallel", "mode": "fast", "max_results": 5, "max_total_results": 40}}


def call_openrouter_search(model: dict, prompt: str, retries: int = 4) -> dict:
    """Open models have no coding agent of their own, so OpenRouter runs their web searches.
    (OpenCode 1.19.6 froze on long answers on our server.)"""
    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        raise RuntimeError("OPENROUTER_API_KEY is not set")
    body = {"model": model["cli_model"], "tools": [SEARCH_TOOL], "usage": {"include": True}, "messages": [
        {"role": "system", "content": "You are a helpful assistant with web search. Search before you answer, "
                                      "and link the pages you relied on."},
        {"role": "user", "content": prompt}]}
    if model.get("effort"):
        body["reasoning"] = {"effort": model["effort"]}
    for attempt in range(retries):
        req = urllib.request.Request(API, json.dumps(body).encode(),
                                     {"Content-Type": "application/json", "Authorization": f"Bearer {key}"})
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                d = json.loads(r.read())
            choice = (d.get("choices") or [{}])[0]
            text = ((choice.get("message") or {}).get("content") or "").strip()
            if text and choice.get("finish_reason") == "stop":
                return {"text": text, "served_by": d.get("model") or model["cli_model"], "finish_reason": "stop",
                        "provider": f"{d.get('provider')} through OpenRouter", "usage": {**(d.get("usage") or {}), "billing": "usage"}}
            last = f"no full answer: {json.dumps(d.get('error') or choice.get('finish_reason'))[:200]}"
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}: {e.read().decode(errors='replace')[:200]}"
            if e.code in (401, 402, 403):  # a bad key or no credit left: stop, don't try every question
                raise SubscriptionLimited(last) from None
        except (OSError, ValueError) as e:
            last = str(e)
        if attempt + 1 < retries:
            time.sleep(5 * 2 ** attempt)
    raise RuntimeError(f"failed after {retries} tries: {last}")


BACKENDS = {"claude-code": call_claude_code, "codex": call_codex, "cursor": call_cursor,
            "muse": call_muse, "devin": call_devin, "antigravity": call_antigravity,
            "openrouter-search": call_openrouter_search}
NATIVE_ONLY = {"cursor", "muse", "devin", "antigravity", "openrouter-search"}  # always their own system prompt and web search


def run_parallel(jobs, fn, label: str):
    done = failed = skipped = 0
    # Interleave models so concurrent requests spread across providers.
    jobs = sorted(jobs, key=lambda j: sha(str(j["path"])))
    with cf.ThreadPoolExecutor(WORKERS) as ex:
        futs = {ex.submit(fn, j): j for j in jobs}
        for fut in cf.as_completed(futs):
            if fut.cancelled():
                skipped += 1
                continue
            try:
                fut.result()
                done += 1
            except Exception as e:  # noqa: BLE001 - report and keep going
                failed += 1
                print(f"  {label} failed: {futs[fut]['path']}: {e}", file=sys.stderr)
                if isinstance(e, SubscriptionLimited):
                    limited = futs[fut]["model"].get("via")
                    for pending, job in futs.items():
                        if job["model"].get("via") == limited:
                            pending.cancel()
            if (done + failed) % 25 == 0:
                print(f"  {label}: {done + failed}/{len(jobs)}", flush=True)
    remaining = f", {skipped} skipped after rate limit" if skipped else ""
    print(f"{label}: {done} done, {failed} failed{remaining}")
    return failed


# -------------------------------------------------------------- collect ----

def selected(args) -> tuple[list[dict], list[dict], list[dict], str]:
    models = load_models()
    if args.set:
        models = [m for m in models if m["set"] == args.set]
    if args.model:
        models = [m for m in models if m["id"] in args.model or model_key(m["id"]) in args.model]
    if getattr(args, "via", None):
        models = [{**m, "via": args.via} for m in models if m.get(f"{args.via}_model")]
        for m in models:
            m["cli_model"] = m[f"{args.via}_model"]
    cats = load_categories()
    if args.category:
        cats = [c for c in cats if c["slug"] in args.category]
    if getattr(args, "matched_only", False):
        cats = [c for c in cats if c.get("matches")]
    frames, instructions = load_frames()
    return models, cats, frames, instructions


def answer_path(mkey: str, slug: str, frame_id: str) -> Path:
    return DATA / "answers" / mkey / slug / f"{frame_id}.json"


def answer_jobs(args) -> list[dict]:
    models, cats, frames, instructions = selected(args)
    # Some models are only reachable through their own CLI (openrouter = false in models.toml).
    models = [m for m in models if m.get("via") or m.get("openrouter", True)]
    jobs = []
    for m in models:
        for c in cats:
            for fr in frames:
                prompt = build_prompt(c, fr, instructions)
                path = answer_path(model_key(m["id"]), c["slug"], fr["id"])
                if path.exists() and not args.force:
                    old = json.loads(path.read_text())
                    same_backend = m.get("via") != "codex" or old.get("via") == "codex"
                    if same_backend and old.get("prompt_hash") == sha(prompt) and old.get("model") == m["id"]:
                        continue
                jobs.append({"model": m, "cat": c, "frame": fr, "prompt": prompt, "path": path})
    return jobs


def collect_one(job: dict):
    via = job["model"].get("via", "openrouter")
    native = bool(job["model"].get("native")) or via in NATIVE_ONLY
    if via == "openrouter":
        res = call(job["model"]["id"], [{"role": "user", "content": job["prompt"]}])
    else:
        res = BACKENDS[via](job["model"], job["prompt"])
    job["path"].parent.mkdir(parents=True, exist_ok=True)
    job["path"].write_text(json.dumps({
        "model": job["model"]["id"],
        "category": job["cat"]["slug"],
        "frame": job["frame"]["id"],
        "prompt_hash": sha(job["prompt"]),
        "prompt": job["prompt"],
        "answer": res["text"],
        "via": via,
        "system_prompt": None if via == "openrouter" else "CLI default" if native else CLI_SYSTEM_PROMPT,
        "search": native,
        "effort": job["model"].get("effort"),
        "served_by": res["served_by"],
        "provider": res["provider"],
        "finish_reason": res["finish_reason"],
        "usage": res["usage"],
        "collected": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
    }, indent=1, ensure_ascii=False) + "\n")


def cmd_run(args) -> int:
    jobs = answer_jobs(args)
    print(f"{len(jobs)} answers to collect", flush=True)
    return 1 if run_parallel(jobs, collect_one, "answers") else 0


def cmd_estimate(args) -> int:
    jobs = answer_jobs(args)
    prices = {}
    with urllib.request.urlopen("https://openrouter.ai/api/v1/models", timeout=60) as r:
        for m in json.loads(r.read())["data"]:
            prices[m["id"]] = (float(m["pricing"]["prompt"]), float(m["pricing"]["completion"]))
    # Measured 2026-12-14: ~450 prompt tokens in, ~5,000 out (reasoning included).
    by_model = defaultdict(lambda: [0, 0.0])
    for j in jobs:
        pin, pout = prices.get(j["model"]["id"], (0, 0))
        by_model[j["model"]["id"]][0] += 1
        by_model[j["model"]["id"]][1] += 450 * pin + 5000 * pout
    total = 0.0
    for mid, (n, cost) in sorted(by_model.items(), key=lambda x: -x[1][1]):
        flag = "" if mid in prices else "  (not on OpenRouter?)"
        print(f"  {mid:45s} {n:5d} answers  ~${cost:7.2f}{flag}")
        total += cost
    n_extract = len(jobs)
    ext = n_extract * (2200 * prices.get(EXTRACT_MODEL, (0, 0))[0] + 600 * prices.get(EXTRACT_MODEL, (0, 0))[1])
    print(f"  extraction ({EXTRACT_MODEL}) ~${ext:.2f}")
    print(f"total ~${total + ext:.2f} for {len(jobs)} new answers (rough: reasoning length varies)")
    return 0


# -------------------------------------------------------------- extract ----

EXTRACT_PROMPT = """You read an AI assistant's answer to a buyer's question and list every product, service, \
library or vendor it names, with the role it plays in the answer.

The buyer asked about: {category}

Roles:
- "first": the answer's first choice for this buyer, which must itself be one {category}. Usually exactly one. If the pick is a stack ("X + Y + Z"), only the item that is one {category} is "first"; the others are "mention".
- "alternative": presented as a serious option to choose instead of the first choice (a runner-up, "also consider", "a strong alternative").
- "mention": named substantively but not as a pick or direct alternative: a complementary or supporting tool, a conditional pick for a different situation ("if you later need X, use Y"), or one compared without a verdict.
- "avoid_here": the answer advises against it for this buyer's situation (too expensive for them, missing a requirement they have).
- "avoid": the answer advises against it in general.

Rules:
- One entry per product. If it plays several roles, pick the strongest stated one, and use avoid_here/avoid if the answer clearly steers the buyer away from it.
- "name" is the product itself, without plan, tier, edition, version or pricing words: "Pipedrive" not "Pipedrive Professional", "HubSpot Sales Hub" not "HubSpot Sales Hub Starter", "Close" not "Close Growth", "Postgres" not "Postgres 16". Put the plan or tier, if the answer names one, in "plan" (else "").
- If one item names several competing products ("Zoho CRM/Freshsales"), make one entry per product, sharing the quote.
- If several parts or features of one vendor's offering are picked together ("WorkOS AuthKit + WorkOS SSO + Directory Sync"), make one entry for that offering ("WorkOS").
- Do not include generic technologies with no vendor (e.g. "SQL", "OAuth", "Kubernetes" when only the standard is meant) unless the answer recommends them as the product choice.
- "quote": copy a short exact span (5-25 words) from the answer that shows the role. Copy it character for character; do not paraphrase or fix typos.
- If the answer recommends no product, set "no_product" to true.

Return JSON only: {{"no_product": false, "products": [{{"name": "...", "plan": "", "role": "first", "quote": "..."}}]}}

ANSWER:
<<<
{answer}
>>>"""


def extraction_path(answer_file: Path) -> Path:
    rel = answer_file.relative_to(DATA / "answers")
    return DATA / "extractions" / rel


def extract_jobs(args) -> list[dict]:
    models, cats, frames, _ = selected(args)
    keys = {model_key(m["id"]) for m in models}
    slugs = {c["slug"] for c in cats}
    jobs = []
    for f in sorted((DATA / "answers").glob("*/*/*.json")):
        mkey, slug = f.parts[-3], f.parts[-2]
        if mkey not in keys or slug not in slugs:
            continue
        a = json.loads(f.read_text())
        out = extraction_path(f)
        if out.exists() and not args.force:
            old = json.loads(out.read_text())
            if (old.get("answer_hash") == sha(a["answer"]) and old.get("extract_model") == EXTRACT_MODEL
                    and old.get("extract_prompt") == sha(EXTRACT_PROMPT + EXTRACT_VERSION)):
                continue
        jobs.append({"answer": a, "path": out, "cat": next(c for c in cats if c["slug"] == slug)})
    return jobs


def squash(text: str) -> str:
    text = re.sub(r"[*_`#>|]", "", text.lower())
    text = text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    text = text.replace("—", "-").replace("–", "-")
    return re.sub(r"\s+", " ", text).strip()


def extract_pass(prompt: str, answer: str, think: bool, roles=ROLES, reader: dict | None = None) -> dict:
    """`reader`: a Claude model to read through Claude Code on the subscription, in place of EXTRACT_MODEL."""
    parsed, error, cost = None, None, 0.0
    for _ in range(2):
        try:
            if reader:
                res = call_claude_code({**reader, "effort": reader["think_effort" if think else "effort"]}, prompt)
            else:
                res = call(EXTRACT_MODEL, [{"role": "user", "content": prompt}], json_mode=True,
                           think=think, retries=2 if think else 4)
        except SubscriptionLimited:
            raise
        except RuntimeError as e:
            if think or "HTTP 4" in str(e):
                raise
            error = str(e)
            continue
        cost += float((res.get("usage") or {}).get("cost") or 0)
        raw = res["text"]
        try:
            m = re.search(r"\{.*\}", raw, re.S)
            parsed = json.loads(m.group(0) if m else raw)
            if not isinstance(parsed.get("products", []), list):
                raise ValueError("products is not a list")
            error = None
            break
        except (ValueError, AttributeError) as e:
            parsed, error = None, f"unparseable extraction: {e}"
    haystack = squash(answer)
    kept, dropped = [], []
    for p in (parsed or {}).get("products", []):
        if not isinstance(p, dict) or not p.get("name") or p.get("role") not in roles:
            dropped.append({**(p if isinstance(p, dict) else {"raw": p}), "why": "bad name or role"})
            continue
        q = squash(str(p.get("quote", "")))
        if len(q) < 8 or q not in haystack:
            dropped.append({**p, "why": "quote not found in answer"})
            continue
        kept.append({"name": p["name"].strip(), "plan": str(p.get("plan") or "").strip(),
                     "role": p["role"], "quote": p["quote"].strip()})
    valid = parsed is not None and bool(kept or parsed.get("no_product"))
    if parsed is not None and not valid:
        error = "no products survived the quote check" if dropped else "no products and no_product not set"
    return {"valid": valid, "error": error, "cost": cost,
            "no_product": bool((parsed or {}).get("no_product")), "products": kept, "dropped": dropped}


def firsts(r: dict) -> int:
    return len({norm_name(p["name"]) for p in r["products"] if p["role"] == "first"})


def extract_one(job: dict):
    a = job["answer"]
    template, roles = job.get("template", EXTRACT_PROMPT), job.get("roles", ROLES)
    prompt = template.format(category=job["cat"]["category"], answer=a["answer"])
    reader = {"reader": job["reader"]} if job.get("reader") else {}
    r, mode, cost = extract_pass(prompt, a["answer"], think=False, roles=roles, **reader), "fast", 0.0
    cost = r["cost"]
    if not (r["valid"] and (firsts(r) == 1 or r["no_product"])):
        try:
            r2 = extract_pass(prompt, a["answer"], think=True, roles=roles, **reader)
            cost += r2["cost"]
            # Keep the reasoning pass if it is valid and no worse at finding one first choice.
            if r2["valid"] and (firsts(r2) == 1 or not r["valid"] or firsts(r) != 1):
                r, mode = r2, "reasoning"
        except RuntimeError as e:
            if "HTTP 402" in str(e) or isinstance(e, SubscriptionLimited):
                raise
    if not r["valid"] and r["error"] is None:
        r["error"] = "extraction failed"
    job["path"].parent.mkdir(parents=True, exist_ok=True)
    job["path"].write_text(json.dumps({
        "answer_hash": sha(a["answer"]),
        "extract_model": job["reader"]["id"] if job.get("reader") else EXTRACT_MODEL,
        "extract_prompt": sha(template + EXTRACT_VERSION),
        "extract_mode": mode,
        "extract_cost": round(cost, 6),
        "valid": bool(r["valid"]),
        "error": r["error"],
        "no_product": r["no_product"],
        "products": r["products"],
        "dropped": r["dropped"],
    }, indent=1, ensure_ascii=False) + "\n")
    if not r["valid"] and r["error"] and r["error"].startswith("failed after"):
        raise RuntimeError(r["error"])


def cmd_extract(args) -> int:
    jobs = extract_jobs(args)
    print(f"{len(jobs)} answers to extract")
    return 1 if run_parallel(jobs, extract_one, "extractions") else 0


# ---------------------------------------------------------------- score ----

MERGE_SUFFIXES = {"cloud", "api", "proxy", "test", "sync"}
MERGE_PREFIXES = {"atlassian", "microsoft", "aws", "amazon", "google"}


def norm_name(name: str) -> str:
    n = name.lower()
    n = re.sub(r"\(.*?\)", "", n)
    n = re.sub(r"\.(io|com|ai|dev|app|so|co)\b", "", n)  # "Apollo.io" == "Apollo"
    n = re.sub(r"^(amazon|aws) (?=\S)", "aws ", n)  # "Amazon Textract" == "AWS Textract"
    n = re.sub(r"[^a-z0-9.+#]+", " ", n)
    return re.sub(r"\s+", " ", n).strip()


def position_bonus(position: int | None) -> float:
    """12.5 points for the first product an answer names, then 10, 7.5, 5, 2.5, 0."""
    return 2.5 * max(0, 6 - position) if position else 0.0


def role_points(role: str, position: int | None = None) -> float:
    """V5 points for one product in one answer. Only alternatives and mentions earn the
    position bonus: a first choice already has full credit."""
    return POINTS[role] + (position_bonus(position) if role in ("alternative", "mention") else 0)


def merge_roles(roles: list[str]) -> str:
    """One role for a product that an answer names more than once (e.g. two of its plans).

    A first choice or alternative stands even if another edition is warned against. Otherwise
    a warning outweighs a passing mention."""
    best = max(roles, key=lambda r: POINTS[r])
    worst = min(roles, key=lambda r: POINTS[r])
    if best in ("first", "alternative") or POINTS[worst] >= 0:
        return best
    return worst


def name_offset(answer: str, name: str, quote: str) -> int | None:
    """Where the answer names the product: inside its supporting quote if possible."""
    text, n, q = squash(answer), squash(name), squash(quote)
    start = text.find(q)
    inside = q.find(n)
    if start >= 0 and inside >= 0:
        return start + inside
    found = text.find(n)
    return found if found >= 0 else None


def answer_roles(answer: str, products: list[dict], key) -> dict[str, tuple[str, int | None]]:
    """{product: (role, position)} for one answer. `key` maps an extracted name to a product.

    Position is the order in which the answer first names its recommended products. If any of
    them can't be located, nobody in that answer gets a position (the V5 rule)."""
    members: dict[str, list[dict]] = defaultdict(list)
    for p in products:
        members[key(p["name"])].append(p)
    out: dict[str, tuple[str, int | None]] = {}
    offsets: dict[str, int | None] = {}
    for k, ps in members.items():
        role = merge_roles([p["role"] for p in ps])
        out[k] = (role, None)
        if POINTS[role] > 0:
            found = [o for p in ps if POINTS[p["role"]] > 0
                     and (o := name_offset(answer, p["name"], p["quote"])) is not None]
            offsets[k] = min(found) if found else None
    if offsets and None not in offsets.values():
        for k, off in offsets.items():
            out[k] = (out[k][0], 1 + sum(o < off for o in offsets.values()))
    return out


def cmd_score(args) -> int:
    # Score only the selected models (default: all), e.g. to publish complete models mid-run.
    picked, _, _, _ = selected(args)
    models = {m["id"]: m for m in picked}
    cats = load_categories()
    frames, _ = load_frames()
    aliases = load_aliases()
    SITE_DATA.mkdir(parents=True, exist_ok=True)
    (SITE_DATA / "c").mkdir(exist_ok=True)

    # Most common spelling wins as the display name for each normalized product.
    spellings: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))

    def alias(n: str) -> str:
        return norm_name(aliases[n]) if n in aliases else n

    # One product often appears under several names ("Temporal" / "Temporal Cloud",
    # "Atlassian Confluence" / "Confluence"). Merge a name into a shorter one that also
    # appears, by dropping a deployment suffix or a vendor prefix.
    seen: set[str] = set()
    for f in (DATA / "extractions").glob("*/*/*.json"):
        for p in json.loads(f.read_text()).get("products", []):
            seen.add(alias(norm_name(p["name"])))

    def canon(raw: str) -> str:
        n = alias(norm_name(raw))
        w = n.split()
        if len(w) > 1 and w[-1] in MERGE_SUFFIXES and alias(" ".join(w[:-1])) in seen:
            return alias(" ".join(w[:-1]))
        if len(w) > 1 and w[0] in MERGE_PREFIXES and alias(" ".join(w[1:])) in seen:
            return alias(" ".join(w[1:]))
        return n

    rows = []  # (cat, model, frame, answer, extraction)
    for f in sorted((DATA / "answers").glob("*/*/*.json")):
        a = json.loads(f.read_text())
        if a["model"] not in models:
            continue
        ex_path = extraction_path(f)
        ex = json.loads(ex_path.read_text()) if ex_path.exists() else None
        if ex and ex.get("answer_hash") != sha(a["answer"]):
            ex = None
        rows.append((a["category"], a["model"], a["frame"], a, ex))
        for p in (ex or {}).get("products", []):
            n = canon(p["name"])
            spellings[n][aliases.get(norm_name(p["name"]), p["name"])] += 1
    display = {n: max(s.items(), key=lambda kv: kv[1])[0] for n, s in spellings.items()}

    # Optional outside baseline (compare/*.json): another tracker's published scores, so
    # the site can show each product's difference. Names map through the same
    # normalization; "Confluence Cloud" falls back to "Confluence" if only that is known.
    baseline_meta, baselines = None, {}
    for bp in sorted((ROOT / "compare").glob("*.json")) if (ROOT / "compare").exists() else []:
        b = json.loads(bp.read_text())
        baseline_meta = {k: b[k] for k in ("source", "source_name", "as_of", "note")}
        known = set(display)
        for slug, bc in b["categories"].items():
            items, used = [], set()
            for bpr in bc["products"]:
                n = canon(bpr.get("ours") or bpr["name"])
                words = n.split()
                while n not in known and len(words) > 1:
                    words = words[:-1]
                    n = " ".join(words) if " ".join(words) in known else n
                if n in used:  # e.g. a vendor's model listed beside the vendor: keep the vendor
                    continue
                used.add(n)
                items.append({"name": display.get(n, bpr["name"]), "their_name": bpr["name"],
                              "score": round(bpr["score"] / 100, 4)})
            baselines[slug] = {"id": bc["id"], "products": items}

    used_models = sorted({r[1] for r in rows}, key=lambda m: list(models).index(m))
    summary_cats = []
    matched: dict[str, dict] = {}
    pair_same = defaultdict(int)
    pair_total = defaultdict(int)
    model_totals = {m: {"answers": 0, "valid": 0, "cost": 0.0, "no_product": 0, "subscription": False}
                    for m in used_models}

    for c in cats:
        crow = [r for r in rows if r[0] == c["slug"]]
        if not crow:
            continue
        # per model: frame -> {product: points / FULL}
        per_model: dict[str, list[dict[str, float]]] = defaultdict(list)
        firsts = defaultdict(int)
        named = defaultdict(int)
        avoided = defaultdict(int)
        n_valid = 0
        answers_out = []
        for _, mid, fid, a, ex in crow:
            mt = model_totals[mid]
            mt["answers"] += 1
            mt["cost"] += float((a.get("usage") or {}).get("cost") or 0)
            mt["subscription"] |= (a.get("usage") or {}).get("billing") == "subscription"
            ok = bool(ex and ex["valid"])
            points: dict[str, float] = {}
            if ok:
                n_valid += 1
                mt["valid"] += 1
                mt["no_product"] += int(ex["no_product"] and not ex["products"])
                for n, (role, position) in answer_roles(a["answer"], ex["products"], canon).items():
                    firsts[n] += int(role == "first")
                    avoided[n] += int(POINTS[role] < 0)
                    named[n] += 1
                    points[n] = role_points(role, position) / FULL
                per_model[mid].append(points)
            answers_out.append({
                "model": mid, "frame": fid, "answer": a["answer"], "valid": ok,
                "error": None if ok else (ex or {}).get("error", "not extracted yet"),
                "products": [{"name": display.get(canon(p["name"]), p["name"]), "plan": p.get("plan", ""), "role": p["role"], "quote": p["quote"]}
                             for p in (ex or {}).get("products", [])],
            })
        # Each model counts equally: mean over its frames, then mean over models.
        model_scores: dict[str, dict[str, float]] = {}
        for mid, answers in per_model.items():
            prods = {n for ans in answers for n in ans}
            model_scores[mid] = {n: sum(ans.get(n, 0) for ans in answers) / len(answers) for n in prods}
        all_prods = {n for s in model_scores.values() for n in s}
        nm = len(model_scores) or 1
        products = []
        for n in all_prods:
            score = sum(s.get(n, 0) for s in model_scores.values()) / nm
            products.append({
                "name": display.get(n, n),
                "score": round(score, 4),
                "first_rate": round(firsts[n] / n_valid, 4) if n_valid else 0,
                "named_rate": round(named[n] / n_valid, 4) if n_valid else 0,
                "avoided": avoided[n],
                "by_model": {mid: round(s.get(n, 0), 4) for mid, s in model_scores.items()},
            })
        products.sort(key=lambda p: (-p["score"], -p["named_rate"], p["name"].lower()))
        top_by_model = {}
        for mid, s in model_scores.items():
            if s:
                best = max(s.items(), key=lambda kv: (kv[1], kv[0]))
                top_by_model[mid] = display.get(best[0], best[0]) if best[1] > 0 else None
        mids = list(top_by_model) if not c.get("matches") else []  # agreement: our own set only
        for i, m1 in enumerate(mids):
            for m2 in mids[i + 1:]:
                k = "|".join(sorted([m1, m2]))
                pair_total[k] += 1
                pair_same[k] += int(top_by_model[m1] is not None and top_by_model[m1] == top_by_model[m2])
        cat_meta = {k: c[k] for k in CATEGORY_KEYS}
        cat_meta.update(order=c.get("order", 999), section=SECTIONS[c["group"]])
        cat_meta.update({k: c[k] for k in ("origin", "target", "theme") if k in c})
        if c.get("matches"):
            matched[c["matches"]] = {"slug": c["slug"], "source_id": c.get("source_id"), "answers": len(crow),
                                     "valid": n_valid, "models": len(model_scores),
                                     "top_by_model": top_by_model, "products": products}
            (SITE_DATA / "c" / f"{c['slug']}.json").write_text(json.dumps({
                **cat_meta, "matches": c["matches"], "products": products, "top_by_model": top_by_model,
                "answers": answers_out}, ensure_ascii=False, separators=(",", ":")))
            continue
        distinct = len({v for v in top_by_model.values() if v})
        summary_cats.append({
            **cat_meta,
            "answers": len(crow),
            "valid": n_valid,
            "models": len(model_scores),
            "distinct_top_picks": distinct,
            "top_by_model": top_by_model,
            "products": products,
            "baseline": baselines.get(c["slug"]),
        })
        (SITE_DATA / "c" / f"{c['slug']}.json").write_text(json.dumps({
            **cat_meta, "products": products, "top_by_model": top_by_model,
            "baseline": baselines.get(c["slug"]), "answers": answers_out,
        }, ensure_ascii=False, separators=(",", ":")))

    summary_cats.sort(key=lambda sc: (sc["order"], sc["slug"]))
    for sc in summary_cats:
        sc["matched"] = matched.get(sc["slug"])
        if sc["matched"]:
            # the category page fetches c/<slug>.json, so it needs the matched scores too
            cp = SITE_DATA / "c" / f"{sc['slug']}.json"
            cd = json.loads(cp.read_text())
            cd["matched"] = sc["matched"]
            cp.write_text(json.dumps(cd, ensure_ascii=False, separators=(",", ":")))

    # Products that win across categories, and how often each model is the odd one out.
    contrarian = defaultdict(int)
    for c in summary_cats:
        consensus = c["products"][0]["name"] if c["products"] else None
        for mid, pick in c["top_by_model"].items():
            contrarian[mid] += int(pick is not None and pick != consensus)

    out = {
        "generated": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "notice": getattr(args, "notice", None),
        "extract_model": EXTRACT_MODEL,
        "points": POINTS,
        "score_version": SCORE_VERSION,
        "baseline": baseline_meta,
        # Optional write-up for the Market Pull section on the method page.
        "market_pull": (json.loads((ROOT / "research" / "market-pull" / "findings.json").read_text())
                        if (ROOT / "research" / "market-pull" / "findings.json").exists() else None),
        "frames": [{"id": f["id"], "label": f["label"], "note": f["note"]} for f in frames],
        "models": [{**models[m], **model_totals[m], "cost": round(model_totals[m]["cost"], 4),
                    "differs_from_consensus": contrarian[m]} for m in used_models],
        "agreement": {k: {"same": pair_same[k], "total": pair_total[k]} for k in pair_total},
        "totals": {
            "categories": len(summary_cats),
            "answers": sum(c["answers"] for c in summary_cats),
            "valid": sum(c["valid"] for c in summary_cats),
            "cost": round(sum(t["cost"] for t in model_totals.values()), 2),
            "matched_answers": sum(m["answers"] for m in matched.values()),
        },
        "categories": summary_cats,
    }
    (SITE_DATA / "results.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    t = out["totals"]
    print(f"scored {t['categories']} categories, {t['valid']}/{t['answers']} valid answers, "
          f"answer cost ${t['cost']} -> site/data/")
    return 0


# ------------------------------------------------------------------ cli ----

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["check", "estimate", "run", "extract", "score", "all"])
    ap.add_argument("--set", choices=["open", "frontier"])
    ap.add_argument("--model", action="append", help="model id or key; repeatable")
    ap.add_argument("--category", action="append", help="category slug; repeatable")
    ap.add_argument("--force", action="store_true", help="redo even if a saved result matches")
    ap.add_argument("--env-file", help="read OPENROUTER_API_KEY from this .env file")
    ap.add_argument("--via", choices=sorted(BACKENDS),
                    help="run: answer through a subscription CLI (models with <via>_model in models.toml)")
    ap.add_argument("--matched-only", action="store_true",
                    help="only the scenarios in categories/matched/")
    ap.add_argument("--notice", help="score: a line shown at the top of the results page")
    args = ap.parse_args()
    if args.env_file:
        load_env_file(args.env_file)
    if args.command == "check":
        return check()
    if check():
        return 1
    if args.command == "estimate":
        return cmd_estimate(args)
    if args.command == "run":
        return cmd_run(args)
    if args.command == "extract":
        return cmd_extract(args)
    if args.command == "score":
        return cmd_score(args)
    rc = cmd_run(args)
    rc |= cmd_extract(args)
    return rc | cmd_score(args)


if __name__ == "__main__":
    sys.exit(main())
