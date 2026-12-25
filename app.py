"""Aplikasi latihan numerasi adaptif: CLI demo dan API Flask."""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).parent / "src"))
from session_tracker import AdaptiveSession

DEFAULT_QUESTIONS = 8


def run_demo(true_ability=0.8, n_questions=DEFAULT_QUESTIONS, seed=42):
    rng = np.random.default_rng(seed)
    session = AdaptiveSession("demo-001")
    for _ in range(n_questions):
        q = session.next_question()
        if q is None:
            break
        p_correct = 1 / (1 + np.exp(-(true_ability - q["b"])))
        correct = bool(rng.random() < p_correct)
        answer = q["answer"] if correct else (q["answer"] + 1) % len(q["options"])
        session.submit(q["id"], answer)
    return session.summary(), session


try:
    from flask import Flask, jsonify, request
    app = Flask(__name__)
    _sessions = {}

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"})

    @app.post("/session")
    def create_session():
        sid = f"s{len(_sessions)+1}"
        _sessions[sid] = AdaptiveSession(sid)
        q = _sessions[sid].next_question()
        return jsonify({"session_id": sid, "question": {k: q[k] for k in ("id", "topic", "text", "options", "difficulty")}})

    @app.post("/session/<sid>/answer")
    def answer(sid):
        sess = _sessions[sid]; data = request.get_json()
        res = sess.submit(data["question_id"], int(data["answer"]))
        q = sess.next_question()
        nxt = None if q is None else {k: q[k] for k in ("id", "topic", "text", "options", "difficulty")}
        return jsonify({"result": res, "next_question": nxt, "summary": sess.summary()})
except ImportError:
    app = None


if __name__ == "__main__":
    if "--serve" in sys.argv:
        app.run(host="0.0.0.0", port=5000)
    else:
        summary, session = run_demo()
        print("ringkasan sesi:", summary)
        print("soal yang diberikan:", [s["id"] for s in session.responses])
