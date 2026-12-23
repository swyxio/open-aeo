"""The numbers behind the Charts page. catalog.py's build writes them to data/catalog/charts.json for tracker/charts.js.

Everything here counts first choices in scored answers. An answer can name more than one first choice.
"""
import collections
import itertools
import re

MODEL_QUESTIONS = "model-selection"  # the group of questions that ask which AI model to use
# Which company makes a model, from the model's name. Add a family here when a new one appears; anything else is "Others".
MAKERS = {
    "Anthropic": r"claude|anthropic|\b(sonnet|opus|haiku)\b",
    "OpenAI": r"\bgpt|openai|codex|\bsora\b|whisper|dall.?e|\bo[134]\b",
    "Google": r"gemini|gemma|google|\bveo\b|imagen|vertex|lyria|chirp|nano banana|\bneural2",
    "Meta": r"\bllama|\bmeta\b|\bmuse[ -](spark|video|image)|segment anything",
    "xAI": r"grok|\bxai\b",
    "Alibaba": r"qwen|alibaba|\bwan ?\d|happywan",
    "DeepSeek": r"deepseek",
    "Z.ai": r"\bglm|z\.ai|zhipu|cogv",
    "Cognition": r"cognition|\bswe-",
}
OTHERS = "Others"


def maker(name: str) -> str:
    return next((who for who, pattern in MAKERS.items() if re.search(pattern, name, re.I)), OTHERS)


def charts(waves: dict[str, dict], leaders: dict[str, str], groups: dict[str, str], names: dict[str, str]) -> dict:
    """One round. waves: question -> its answers and products; leaders: question -> the id of its #1 product;
    groups: question -> topic; names: model id -> name."""
    first = collections.defaultdict(dict)  # (model, question) -> wording -> the products named first
    product = {}
    for cat, w in waves.items():
        for a in w["answers"]:
            if a["valid"]:
                chosen = {w["products"][i]["id"] for i, _, _, primary, *_ in a["picks"] if primary}
                first[a["model"], cat][a["frame"]] = chosen
        product |= {p["id"]: p["name"] for p in w["products"]}
    models = sorted({m for m, _ in first}, key=lambda m: names[m])

    # For each question: its most common first choice, how many answers name that first, in all and by model, and each
    # model's own favorite. That choice is usually the page's #1, but a product can lead on score as everyone's second.
    questions = []
    for cat in waves:
        everyone = collections.Counter(p for m in models for chosen in first.get((m, cat), {}).values() for p in chosen)
        if not everyone:
            continue
        top = min(everyone, key=lambda p: (-everyone[p], p != leaders[cat], product[p].lower()))
        by_model = {}
        for m in models:
            if (answers := first.get((m, cat))):
                counts = collections.Counter(p for chosen in answers.values() for p in chosen)
                own = min(counts, key=lambda p: (-counts[p], p != top, product[p].lower())) if counts else None
                by_model[m] = [counts[top], len(answers), product[own] if own else None, counts[own] if own else 0]
        questions.append({"id": cat, "favorite": product[top], "leads": top == leaders[cat], "first": sum(x[0] for x in by_model.values()),
                          "answers": sum(x[1] for x in by_model.values()), "models": by_model})

    # How often two models share a first choice on the same question and wording. A model is compared with itself
    # across the wordings, so its own cell is how steady it is.
    alike = {m: {n: [0, 0] for n in models} for m in models}
    steady = {m: [0, 0] for m in models}
    wordings = max(len(x) for x in first.values())
    for m, cat in first:
        answers = first[m, cat]
        for n in models:
            pairs = itertools.combinations(answers.values(), 2) if n == m else \
                ((chosen, first[n, cat][f]) for f, chosen in answers.items() if f in first.get((n, cat), {}))
            for a, b in pairs:
                if a and b:
                    alike[m][n][0] += bool(a & b)
                    alike[m][n][1] += 1
        if len(answers) == wordings:
            steady[m][0] += bool(set.intersection(*answers.values()))
            steady[m][1] += 1

    # Which makers each model picks when asked which AI model to use. Every question counts the same.
    asked = [c for c in waves if groups[c] == MODEL_QUESTIONS]
    home = {}
    for m in models:
        if asked and all((m, c) in first for c in asked):
            share = collections.Counter()
            for c in asked:
                for chosen in first[m, c].values():
                    for who in {maker(product[p]) for p in chosen}:
                        share[who] += 100 / len(first[m, c]) / len(asked)
            home[m] = {"maker": maker(names[m]), "share": {who: round(x, 1) for who, x in share.items()}}
    return {"models": models, "questions": questions, "alike": alike, "steady": steady,
            "home": home, "home_questions": len(asked)}
