class AttemptRepository:
    def __init__(self, db):
        self.db = db

    def record(self, question_id, user_answer, is_correct, time_taken=None):
        elapsed = None if time_taken is None else max(0.0, float(time_taken))
        with self.db.connection:
            cursor = self.db.execute(
                """INSERT INTO attempts
                   (question_id, user_answer, is_correct, time_taken)
                   VALUES (?, ?, ?, ?)""",
                (question_id, user_answer, int(bool(is_correct)), elapsed),
            )
        return cursor.lastrowid

    def totals(self):
        row = self.db.fetch_one(
            """SELECT COUNT(*) AS total,
                      COALESCE(SUM(is_correct), 0) AS correct,
                      AVG(time_taken) AS avg_time
               FROM attempts"""
        )
        total, correct = row["total"], row["correct"]
        return {
            "total": total,
            "correct": correct,
            "wrong": total - correct,
            "accuracy": 100.0 * correct / total if total else None,
            "avg_time": row["avg_time"],
        }

    def weak_points(self, limit=5):
        """Weak topics, counting statement units and exercises together."""
        return self.db.fetch_all(
            """WITH attempt_rows AS (
                   SELECT s.name AS subject_name, t.name AS topic_name,
                          a.id AS id, a.is_correct AS is_correct
                   FROM attempts a
                   JOIN questions q ON q.id = a.question_id
                   JOIN topics t ON t.id = q.topic_id
                   JOIN subjects s ON s.id = t.subject_id
                   UNION ALL
                   SELECT s.name, t.name, a.id, a.is_correct
                   FROM attempts a
                   JOIN units u ON u.id = a.unit_id
                   JOIN subtopics st ON st.id = u.subtopic_id
                   JOIN topics t ON t.id = st.topic_id
                   JOIN subjects s ON s.id = t.subject_id
               )
               SELECT subject_name, topic_name,
                      COUNT(id) AS attempts,
                      CAST(ROUND(100.0 * SUM(is_correct) / COUNT(id)) AS INTEGER)
                          AS accuracy
               FROM attempt_rows
               GROUP BY subject_name, topic_name
               HAVING COUNT(id) >= 2
               ORDER BY accuracy ASC, attempts DESC
               LIMIT ?""",
            (limit,),
        )
