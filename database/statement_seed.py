"""Writes the statement bank into the database and retires the old catalogue."""
from __future__ import annotations

import json

from core.question_engine import Statement, Unit
from core.statement_rules import pool_errors, unit_errors

from .statement_bank import SUBJECTS

# Exercise types that are generated or edited as their own activity
# (flowcharts, calculations) stay in the questions table. Everything that was a
# hand-written question and answer is superseded by statements.
KEPT_QUESTION_TYPES = (
    "pap",
    "math_generated",
    "table",
)


def validate_bank() -> None:
    """Refuse to seed a bank that breaks the rules of the architecture."""
    errors: list[str] = []
    for subject, topics in SUBJECTS.items():
        for topic in topics:
            for subtopic in topic["subtopics"]:
                units = []
                for index, raw in enumerate(subtopic["units"]):
                    unit = Unit(
                        id=index + 1,
                        name=raw["name"],
                        subtopic=subtopic["name"],
                        topic=topic["name"],
                        statements=tuple(
                            Statement(
                                id=position + 1,
                                text=statement["text"],
                                role=statement["role"],
                                gap=statement["gap"],
                                sequence_position=statement["sequence_position"],
                                property_key=statement["property_key"],
                            )
                            for position, statement in enumerate(raw["statements"])
                        ),
                    )
                    units.append(unit)
                    errors.extend(
                        f"{subject}/{topic['name']}/{subtopic['name']}: {message}"
                        for message in unit_errors(unit)
                    )
                errors.extend(
                    f"{subject}/{topic['name']}/{subtopic['name']}: {message}"
                    for message in pool_errors(units)
                )
    if errors:
        raise RuntimeError(
            "The statement bank breaks the rules:\n" + "\n".join(errors)
        )


def seed_statements(connection):
    """Insert or update every unit and statement; re-running is a no-op."""
    validate_bank()

    for subject_name, topics in SUBJECTS.items():
        subject_id = connection.execute(
            "SELECT id FROM subjects WHERE name = ?", (subject_name,)
        ).fetchone()[0]

        for topic in topics:
            connection.execute(
                """INSERT INTO topics(subject_id, name, pool) VALUES (?, ?, ?)
                   ON CONFLICT(subject_id, name) DO UPDATE SET pool = excluded.pool""",
                (subject_id, topic["name"], topic.get("pool")),
            )
            topic_id = connection.execute(
                "SELECT id FROM topics WHERE subject_id = ? AND name = ?",
                (subject_id, topic["name"]),
            ).fetchone()[0]

            for subtopic_position, subtopic in enumerate(topic["subtopics"]):
                connection.execute(
                    """INSERT INTO subtopics(topic_id, name, pool, position)
                       VALUES (?, ?, ?, ?)
                       ON CONFLICT(topic_id, name) DO UPDATE SET
                           pool = excluded.pool,
                           position = excluded.position""",
                    (
                        topic_id,
                        subtopic["name"],
                        subtopic.get("pool"),
                        subtopic_position,
                    ),
                )
                subtopic_id = connection.execute(
                    "SELECT id FROM subtopics WHERE topic_id = ? AND name = ?",
                    (topic_id, subtopic["name"]),
                ).fetchone()[0]

                unit_names = [raw["name"] for raw in subtopic["units"]]
                for unit_position, raw in enumerate(subtopic["units"]):
                    connection.execute(
                        """INSERT INTO units
                               (subtopic_id, name, abbreviation, spelled_out,
                                accepted_spellings, position)
                           VALUES (?, ?, ?, ?, ?, ?)
                           ON CONFLICT(subtopic_id, name) DO UPDATE SET
                               abbreviation = excluded.abbreviation,
                               spelled_out = excluded.spelled_out,
                               accepted_spellings = excluded.accepted_spellings,
                               position = excluded.position,
                               retired = 0""",
                        (
                            subtopic_id,
                            raw["name"],
                            raw.get("abbreviation"),
                            raw.get("spelled_out"),
                            _json_list(raw.get("accepted_spellings")),
                            unit_position,
                        ),
                    )
                    unit_id = connection.execute(
                        "SELECT id FROM units WHERE subtopic_id = ? AND name = ?",
                        (subtopic_id, raw["name"]),
                    ).fetchone()[0]

                    statement_texts = [
                        statement["text"] for statement in raw["statements"]
                    ]
                    if statement_texts:
                        placeholders = ",".join("?" for _ in statement_texts)
                        connection.execute(
                            f"""UPDATE statements SET retired = 1
                                WHERE unit_id = ? AND text NOT IN ({placeholders})""",
                            (unit_id, *statement_texts),
                        )
                    else:
                        connection.execute(
                            "UPDATE statements SET retired = 1 WHERE unit_id = ?",
                            (unit_id,),
                        )

                    for statement in raw["statements"]:
                        connection.execute(
                            """INSERT INTO statements
                                   (unit_id, text, role, gap, sequence_position,
                                    property_key)
                               VALUES (?, ?, ?, ?, ?, ?)
                               ON CONFLICT(unit_id, text) DO UPDATE SET
                                   role = excluded.role,
                                   gap = excluded.gap,
                                   sequence_position = excluded.sequence_position,
                                   property_key = excluded.property_key,
                                   retired = 0""",
                            (
                                unit_id,
                                statement["text"],
                                statement["role"],
                                statement["gap"],
                                statement["sequence_position"],
                                statement["property_key"],
                            ),
                        )

                # A unit that left the bank is retired, never deleted: ids are
                # never reused and the attempts stay attached to it.
                if unit_names:
                    subtopic_placeholders = ",".join("?" for _ in unit_names)
                    connection.execute(
                        f"""UPDATE units SET retired = 1
                            WHERE subtopic_id = ? AND name NOT IN ({subtopic_placeholders})""",
                        (subtopic_id, *unit_names),
                    )
                else:
                    connection.execute(
                        "UPDATE units SET retired = 1 WHERE subtopic_id = ?",
                        (subtopic_id,),
                    )

        # A unit that is no longer in the bank must stop being practised.
        # Replacing a subject wholesale leaves its old units behind otherwise.
        keep = {
            (topic["name"], subtopic["name"], raw["name"])
            for topic in topics
            for subtopic in topic["subtopics"]
            for raw in subtopic["units"]
        }
        rows = connection.execute(
            """SELECT u.id AS id, u.name AS unit,
                      st.name AS subtopic, t.name AS topic
               FROM units u
               JOIN subtopics st ON st.id = u.subtopic_id
               JOIN topics t ON t.id = st.topic_id
               WHERE t.subject_id = ?""",
            (subject_id,),
        ).fetchall()
        stale = [
            row["id"]
            for row in rows
            if (row["topic"], row["subtopic"], row["unit"]) not in keep
        ]
        if stale:
            connection.execute(
                f"UPDATE units SET retired = 1 WHERE id IN "
                f"({','.join('?' for _ in stale)})",
                tuple(stale),
            )

    _retire_superseded_questions(connection)


def _json_list(values) -> str | None:
    values = list(values or ())
    return json.dumps(values, ensure_ascii=False) if values else None


def _retire_superseded_questions(connection) -> None:
    """Drop hand-written questions whose subject now has statements.

    Attempts and bookmarks keep their question, so no history is lost; only
    rows nobody referred to disappear.
    """
    placeholders = ",".join("?" for _ in SUBJECTS)
    kept = ",".join("?" for _ in KEPT_QUESTION_TYPES)
    connection.execute(
        f"""DELETE FROM questions
            WHERE question_type NOT IN ({kept})
              AND topic_id IN (
                  SELECT t.id FROM topics t
                  JOIN subjects s ON s.id = t.subject_id
                  WHERE s.name IN ({placeholders})
              )
              AND NOT EXISTS (SELECT 1 FROM attempts a WHERE a.question_id = questions.id)
              AND NOT EXISTS (
                  SELECT 1 FROM saved_questions sq WHERE sq.question_id = questions.id
              )""",
        (*KEPT_QUESTION_TYPES, *SUBJECTS.keys()),
    )
