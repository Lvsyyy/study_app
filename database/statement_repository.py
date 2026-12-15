"""Reads and writes the statement architecture.

The repository is the only place that knows the SQL shape of subjects,
topics, subtopics, units and statements. Everything else works on the plain
`Unit` and `Statement` objects from `core.question_engine`.
"""
from __future__ import annotations

import json

from core.question_engine import Statement, Unit
from core.statement_rules import coverage, pool_errors, statement_errors, unit_errors

_UNIT_SELECT = """
    SELECT u.id AS id,
           u.name AS name,
           u.abbreviation AS abbreviation,
           u.spelled_out AS spelled_out,
           u.accepted_spellings AS accepted_spellings,
           u.retired AS retired,
           st.name AS subtopic,
           st.id AS subtopic_id,
           t.name AS topic,
           s.name AS subject,
           COALESCE(st.pool, t.pool, s.pool, st.id) AS pool
    FROM units u
    JOIN subtopics st ON st.id = u.subtopic_id
    JOIN topics t ON t.id = st.topic_id
    JOIN subjects s ON s.id = t.subject_id
"""


def _placeholders(count: int) -> str:
    """Comma-separated `?` list for an IN clause."""
    return ",".join("?" for _ in range(count))


def _chunked(values, size: int = 400):
    """Yield a list in slices, so one IN clause never grows without bound."""
    values = list(values)
    for start in range(0, len(values), size):
        yield values[start:start + size]


class StatementRepository:
    def __init__(self, db):
        self.db = db

    # -- structure -----------------------------------------------------------

    def list_subjects(self):
        """Every subject with its unit and statement counts.

        The counts are grouped once per table instead of running a correlated
        subquery for every subject, which keeps the sidebar cheap to refresh.
        """
        return self.db.fetch_all(
            """WITH unit_counts AS (
                   SELECT t.subject_id AS subject_id, COUNT(*) AS units
                   FROM units u
                   JOIN subtopics st ON st.id = u.subtopic_id
                   JOIN topics t ON t.id = st.topic_id
                   WHERE u.retired = 0
                   GROUP BY t.subject_id
               ),
               statement_counts AS (
                   SELECT t.subject_id AS subject_id, COUNT(*) AS statements
                   FROM statements stm
                   JOIN units u ON u.id = stm.unit_id
                   JOIN subtopics st ON st.id = u.subtopic_id
                   JOIN topics t ON t.id = st.topic_id
                   WHERE stm.retired = 0
                   GROUP BY t.subject_id
               )
               SELECT s.name AS name,
                      COALESCE(uc.units, 0) AS units,
                      COALESCE(sc.statements, 0) AS statements
               FROM subjects s
               LEFT JOIN unit_counts uc ON uc.subject_id = s.id
               LEFT JOIN statement_counts sc ON sc.subject_id = s.id
               ORDER BY s.name"""
        )

    def subject_tree(self, subject):
        """Topics with their subtopics and how much each subtopic carries."""
        rows = self.db.fetch_all(
            """SELECT t.name AS topic,
                      t.id AS topic_id,
                      st.name AS subtopic,
                      st.id AS subtopic_id,
                      COUNT(DISTINCT u.id) AS units,
                      COUNT(stm.id) AS statements
               FROM topics t
               JOIN subjects s ON s.id = t.subject_id
               LEFT JOIN subtopics st ON st.topic_id = t.id
               LEFT JOIN units u ON u.subtopic_id = st.id AND u.retired = 0
               LEFT JOIN statements stm ON stm.unit_id = u.id AND stm.retired = 0
               WHERE s.name = ?
               GROUP BY t.id, st.id
               ORDER BY t.name, st.position, st.name""",
            (subject,),
        )

        tree: dict[str, dict] = {}
        for row in rows:
            topic = tree.setdefault(
                row["topic"], {"topic": row["topic"], "subtopics": []}
            )
            # A subtopic whose units all left the bank is not offered any more.
            if row["subtopic"] is None or row["units"] == 0:
                continue
            topic["subtopics"].append(
                {
                    "name": row["subtopic"],
                    "units": row["units"],
                    "statements": row["statements"],
                }
            )
        return [topic for topic in tree.values() if topic["subtopics"]]

    def list_units(
        self,
        subject=None,
        topic=None,
        subtopic=None,
        *,
        subtopic_names=(),
        unit_ids=(),
    ):
        """Live units, optionally narrowed to a set of subtopics or unit ids.

        The filters run in SQL so an exam batch or a saved-unit list does not
        load a whole subject first and discard most of it in Python.
        """
        conditions, params = ["u.retired = 0"], []
        if subject:
            conditions.append("s.name = ?")
            params.append(subject)
        if topic:
            conditions.append("t.name = ?")
            params.append(topic)
        if subtopic:
            conditions.append("st.name = ?")
            params.append(subtopic)
        if subtopic_names:
            names = tuple(dict.fromkeys(str(name) for name in subtopic_names))
            conditions.append(f"st.name IN ({_placeholders(len(names))})")
            params.extend(names)
        if unit_ids:
            ids = tuple(dict.fromkeys(int(unit_id) for unit_id in unit_ids))
            conditions.append(f"u.id IN ({_placeholders(len(ids))})")
            params.extend(ids)
        where = f"WHERE {' AND '.join(conditions)}" if conditions else ""
        rows = self.db.fetch_all(
            f"{_UNIT_SELECT} {where} ORDER BY t.name, st.position, u.position",
            tuple(params),
        )
        return self._units_with_statements(rows)

    # -- practice ------------------------------------------------------------

    def practice_set(
        self, subject=None, topic=None, subtopic=None, units=(), subtopics=()
    ):
        """Targets the learner selected plus every unit they may mix with.

        Mixing is decided by pool numbers only: a unit is available as an
        option exactly when it shares a pool number with a selected unit.
        `subtopics` selects several subtopics at once, which is what an exam
        batch needs.
        """
        targets = self.list_units(
            subject,
            topic,
            subtopic,
            subtopic_names=subtopics,
            unit_ids=units,
        )
        if not targets:
            return [], []

        # Pool numbers are written per subject, so the same number in two
        # subjects means two unrelated pools. Mixing therefore stops at the
        # subjects the learner actually selected.
        pools = {unit.pool for unit in targets}
        target_ids = tuple(unit.id for unit in targets)
        rows = self.db.fetch_all(
            f"""{_UNIT_SELECT}
                WHERE COALESCE(st.pool, t.pool, s.pool, st.id) IN
                      ({_placeholders(len(pools))})
                  AND t.subject_id IN (
                      SELECT t2.subject_id
                      FROM units u2
                      JOIN subtopics st2 ON st2.id = u2.subtopic_id
                      JOIN topics t2 ON t2.id = st2.topic_id
                      WHERE u2.id IN ({_placeholders(len(target_ids))})
                  )
                  AND u.retired = 0
                ORDER BY t.name, st.position, u.position""",
            (*pools, *target_ids),
        )
        return targets, self._units_with_statements(rows)

    def _units_with_statements(self, rows):
        if not rows:
            return []
        units = {}
        for row in rows:
            units[row["id"]] = {
                "id": row["id"],
                "name": row["name"],
                "subtopic": row["subtopic"],
                "topic": row["topic"],
                "pool": row["pool"],
                "abbreviation": row["abbreviation"],
                "spelled_out": row["spelled_out"],
                "accepted": _decode_list(row["accepted_spellings"]),
                "statements": [],
            }

        for chunk in _chunked(units):
            placeholders = _placeholders(len(chunk))
            for row in self.db.fetch_all(
                f"""SELECT id, unit_id, text, role, gap, sequence_position, property_key
                    FROM statements
                    WHERE unit_id IN ({placeholders}) AND retired = 0
                    ORDER BY unit_id, id""",
                tuple(chunk),
            ):
                units[row["unit_id"]]["statements"].append(
                    Statement(
                        id=row["id"],
                        text=row["text"],
                        role=row["role"],
                        gap=row["gap"],
                        sequence_position=row["sequence_position"],
                        property_key=row["property_key"],
                    )
                )

        return [
            Unit(
                id=data["id"],
                name=data["name"],
                subtopic=data["subtopic"],
                topic=data["topic"],
                pool=data["pool"],
                abbreviation=data["abbreviation"],
                spelled_out=data["spelled_out"],
                accepted_spellings=data["accepted"],
                statements=tuple(data["statements"]),
            )
            for data in units.values()
        ]

    # -- attempts ------------------------------------------------------------

    def record(self, unit_id, statement_id, user_answer, is_correct, time_taken=None):
        elapsed = None if time_taken is None else max(0.0, float(time_taken))
        with self.db.connection:
            cursor = self.db.execute(
                """INSERT INTO attempts
                       (question_id, statement_id, unit_id, user_answer,
                        is_correct, time_taken)
                   VALUES (NULL, ?, ?, ?, ?, ?)""",
                (statement_id, unit_id, user_answer, int(bool(is_correct)), elapsed),
            )
        return cursor.lastrowid

    def confusion_pairs(self, subject=None, limit=3):
        """Two units of one subtopic that the learner actually confuses.

        A subtopic is the bundle of things that get confused, so two weak
        units inside the same subtopic are the honest candidates for the
        error-triggered comparison.
        """
        conditions = ["u.retired = 0"]
        params: list = []
        if subject:
            conditions.append("s.name = ?")
            params.append(subject)
        rows = self.db.fetch_all(
            f"""SELECT u.id AS unit_id, st.id AS subtopic_id
                FROM attempts a
                JOIN units u ON u.id = a.unit_id
                JOIN subtopics st ON st.id = u.subtopic_id
                JOIN topics t ON t.id = st.topic_id
                JOIN subjects s ON s.id = t.subject_id
                WHERE {" AND ".join(conditions)}
                GROUP BY u.id
                HAVING COUNT(a.id) >= 2 AND AVG(a.is_correct) < 0.7
                ORDER BY st.id, AVG(a.is_correct) ASC""",
            tuple(params),
        )
        by_subtopic: dict[int, list[int]] = {}
        for row in rows:
            by_subtopic.setdefault(row["subtopic_id"], []).append(row["unit_id"])
        pairs = [
            (ids[0], ids[1])
            for ids in by_subtopic.values()
            if len(ids) >= 2
        ]
        return pairs[:limit]

    # -- saved units ---------------------------------------------------------

    def set_saved_unit(self, unit_id, saved=True):
        with self.db.connection:
            if saved:
                self.db.execute(
                    "INSERT OR IGNORE INTO saved_units(unit_id) VALUES (?)",
                    (unit_id,),
                )
            else:
                self.db.execute(
                    "DELETE FROM saved_units WHERE unit_id = ?", (unit_id,)
                )

    def is_unit_saved(self, unit_id):
        return self.db.fetch_one(
            "SELECT 1 FROM saved_units WHERE unit_id = ?", (unit_id,)
        ) is not None

    def list_saved_units(self):
        rows = self.db.fetch_all(
            f"""{_UNIT_SELECT}
                JOIN saved_units su ON su.unit_id = u.id
                WHERE u.retired = 0
                ORDER BY su.saved_at DESC, u.id DESC"""
        )
        return self._units_with_statements(rows)

    # -- authoring -----------------------------------------------------------

    def add_unit(
        self,
        subtopic_id,
        name,
        abbreviation=None,
        spelled_out=None,
        accepted_spellings=(),
    ):
        name = (name or "").strip()
        if not name:
            raise ValueError("A unit needs a name.")
        with self.db.connection:
            cursor = self.db.execute(
                """INSERT INTO units
                       (subtopic_id, name, abbreviation, spelled_out, accepted_spellings)
                   VALUES (?, ?, ?, ?, ?)""",
                (
                    subtopic_id,
                    name,
                    abbreviation,
                    spelled_out,
                    json.dumps(list(accepted_spellings), ensure_ascii=False)
                    if accepted_spellings else None,
                ),
            )
        return cursor.lastrowid

    def add_statement(
        self,
        unit_id,
        text,
        role="plain",
        gap=None,
        sequence_position=None,
        property_key=None,
    ):
        row = self.db.fetch_one(
            """SELECT u.name AS name FROM units u WHERE u.id = ?""", (unit_id,)
        )
        if row is None:
            raise ValueError(f"Unknown unit: {unit_id}")
        errors = statement_errors(text, gap, role, row["name"])
        if errors:
            raise ValueError("\n".join(errors))
        with self.db.connection:
            cursor = self.db.execute(
                """INSERT INTO statements
                       (unit_id, text, role, gap, sequence_position, property_key)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (unit_id, text, role, gap, sequence_position, property_key),
            )
        return cursor.lastrowid

    def retire_statement(self, statement_id):
        with self.db.connection:
            self.db.execute(
                "UPDATE statements SET retired = 1 WHERE id = ?", (statement_id,)
            )

    def retire_unit(self, unit_id):
        with self.db.connection:
            self.db.execute("UPDATE units SET retired = 1 WHERE id = ?", (unit_id,))

    # -- coverage ------------------------------------------------------------

    def coverage_report(self, subject=None):
        """The coverage checklist, answered per subtopic."""
        units = self.list_units(subject)
        grouped: dict[tuple[str, str, str], list[Unit]] = {}
        for unit in units:
            grouped.setdefault((unit.topic, unit.subtopic, str(unit.pool)), []).append(unit)

        report = []
        for (topic, subtopic, pool), group in grouped.items():
            result = coverage(group)
            report.append(
                {
                    "subject": subject,
                    "topic": topic,
                    "subtopic": subtopic,
                    "pool": pool,
                    "checklist": result["checklist"],
                    "notes": result["notes"],
                    "problems": [
                        message for unit in group for message in unit_errors(unit)
                    ] + pool_errors(group),
                }
            )
        return report


def _decode_list(raw):
    if not raw:
        return ()
    try:
        value = json.loads(raw)
    except (TypeError, json.JSONDecodeError):
        return ()
    if not isinstance(value, list):
        return ()
    return tuple(str(item) for item in value)
