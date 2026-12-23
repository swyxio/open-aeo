"""The Charts page's numbers, on a round small enough to work out by hand.

    python3 -m unittest discover tests
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import charts  # noqa: E402

PRODUCTS = [{"id": "c", "name": "Claude Opus 5.6"}, {"id": "g", "name": "GPT-6.3 Astra"}, {"id": "k", "name": "Kling 4.0"}]


def answer(model: str, frame: str, *first: int, valid: bool = True) -> dict:
    """An answer that names these products first and Kling as an alternative."""
    return {"model": model, "frame": frame, "valid": valid,
            "picks": [[i, "primary", 1, 1, 0, 1] for i in first] + ([] if 2 in first else [[2, "alternative", 2, 0, 1, 1]])}


class Charts(unittest.TestCase):
    def setUp(self):
        self.waves = {
            "model-chat": {"products": PRODUCTS, "answers": [
                answer("anthropic/a", "one", 0), answer("anthropic/a", "two", 0),
                answer("openai/b", "one", 1), answer("openai/b", "two", 0, 1)]},
            "crm": {"products": PRODUCTS, "answers": [
                answer("anthropic/a", "one", 2), answer("anthropic/a", "two", 1),
                answer("openai/b", "one", 2), answer("openai/b", "two", 2, valid=False)]},
        }
        self.got = charts.charts(self.waves, {"model-chat": "k", "crm": "k"}, {"model-chat": "model-selection", "crm": "business"},
                                 {"anthropic/a": "Claude A", "openai/b": "GPT-B"})

    def test_favorite_is_the_most_common_first_choice(self):
        chat, crm = self.got["questions"]
        self.assertEqual((chat["favorite"], chat["leads"], chat["first"], chat["answers"]), ("Claude Opus 5.6", False, 3, 4))
        self.assertEqual(chat["models"], {"anthropic/a": [2, 2, "Claude Opus 5.6", 2], "openai/b": [1, 2, "GPT-6.3 Astra", 2]})
        # An answer that could not be scored is left out.
        self.assertEqual((crm["favorite"], crm["leads"], crm["first"], crm["answers"]), ("Kling 4.0", True, 2, 3))

    def test_agreement(self):
        a, b = "anthropic/a", "openai/b"
        self.assertEqual(self.got["alike"][a][b], [2, 3])  # chat two, crm one; not chat one
        self.assertEqual(self.got["alike"][b][a], [2, 3])
        self.assertEqual(self.got["alike"][a][a], [1, 2])  # the same in both chat wordings, not in crm
        self.assertEqual(self.got["steady"], {a: [1, 2], b: [1, 1]})

    def test_makers(self):
        self.assertEqual(self.got["home_questions"], 1)
        self.assertEqual(self.got["home"]["anthropic/a"], {"maker": "Anthropic", "share": {"Anthropic": 100.0}})
        self.assertEqual(self.got["home"]["openai/b"], {"maker": "OpenAI", "share": {"OpenAI": 100.0, "Anthropic": 50.0}})
        for name, who in {"Sonnet 4.5": "Anthropic", "muse-video-2.0": "Meta", "Veo 3.1": "Google", "OpenAI Whisper large-v3": "OpenAI", "Wan2.2-I2V-A14B": "Alibaba",
                          "SWE-2.1": "Cognition", "GLM 5.4": "Z.ai", "Runway Gen-4.5": "Others", "Mistral Large 3": "Others", "Voyage rerank-3": "Others"}.items():
            self.assertEqual(charts.maker(name), who, name)


if __name__ == "__main__":
    unittest.main()
