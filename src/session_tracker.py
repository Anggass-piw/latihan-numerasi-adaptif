"""Pencatat sesi latihan adaptif: riwayat jawaban, kemampuan, dan ringkasan."""
from next_question import load_questions, select_next, current_ability
from irt_model import estimate_theta


class AdaptiveSession:
    def __init__(self, student_id, questions=None):
        self.student_id = student_id
        self.questions = questions or load_questions()
        self.by_id = {q["id"]: q for q in self.questions}
        self.responses = []
        self.asked = []

    def next_question(self):
        theta = current_ability(self.responses)
        q = select_next(theta, set(self.asked), self.questions)
        if q is not None:
            self.asked.append(q["id"])
        return q

    def submit(self, question_id, answer_index):
        q = self.by_id[question_id]
        correct = int(answer_index) == int(q["answer"])
        self.responses.append({"id": question_id, "b": q["b"], "a": q.get("a", 1.0), "correct": correct})
        return {"correct": correct, "jawaban_benar": q["answer"]}

    def summary(self):
        theta, se = estimate_theta([(r["b"], r["a"], r["correct"]) for r in self.responses], None) if self.responses else (0.0, 1.0)
        n = len(self.responses); correct = sum(r["correct"] for r in self.responses)
        return {"student_id": self.student_id, "jumlah_soal": n, "benar": correct,
                "akurasi": round(correct / n, 3) if n else 0.0, "theta": round(theta, 3), "se": round(se, 3),
                "level": "Mahir" if theta > 1 else "Cakap" if theta > 0 else "Berkembang" if theta > -1 else "Perlu Bimbingan"}
