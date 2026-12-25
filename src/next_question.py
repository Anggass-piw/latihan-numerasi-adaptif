"""Pemilihan soal berikutnya yang memaksimalkan informasi Fisher."""
import json
from pathlib import Path
from irt_model import fisher_information, estimate_theta

ROOT = Path(__file__).resolve().parents[1]


def load_questions(path=ROOT / "data/question_bank.json"):
    data = json.loads(Path(path).read_text())
    questions = data["questions"] if isinstance(data, dict) else data
    for q in questions:
        if "b" not in q:
            q["b"] = q.get("difficulty_b", 0.0)
    return questions


def select_next(theta, answered_ids, questions):
    candidates = [q for q in questions if q["id"] not in answered_ids]
    if not candidates:
        return None
    scored = [(fisher_information(theta, q["b"], q.get("a", 1.0)), q) for q in candidates]
    scored.sort(key=lambda t: -t[0])
    return scored[0][1]


def current_ability(responses):
    return estimate_theta([(r["b"], r.get("a", 1.0), r["correct"]) for r in responses], None)[0] if responses else 0.0


if __name__ == "__main__":
    qs = load_questions()
    resp = [{"b": -1.0, "a": 1.0, "correct": True}]
    theta = current_ability(resp)
    print("theta:", round(theta, 3), "| soal berikutnya:", select_next(theta, {resp[0].get("id")}, qs)["text"])
