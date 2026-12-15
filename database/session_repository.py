from .database import utc_now


def _clamp(value) -> int:
    """A session counter is never negative."""
    return max(0, int(value))


class SessionRepository:
    def __init__(self, db):
        self.db = db

    def start(self):
        with self.db.connection:
            cursor = self.db.execute(
                "INSERT INTO study_sessions(started_at) VALUES (?)",
                (utc_now(),),
            )
        return cursor.lastrowid

    def update(self, session_id, duration_seconds, questions_completed):
        with self.db.connection:
            self.db.execute(
                """UPDATE study_sessions
                   SET duration = ?, questions_completed = ?
                   WHERE id = ?""",
                (_clamp(duration_seconds), _clamp(questions_completed), session_id),
            )

    def finish(self, session_id, duration_seconds, questions_completed):
        with self.db.connection:
            self.db.execute(
                """UPDATE study_sessions
                   SET ended_at = ?, duration = ?, questions_completed = ?
                   WHERE id = ?""",
                (
                    utc_now(),
                    _clamp(duration_seconds),
                    _clamp(questions_completed),
                    session_id,
                ),
            )
