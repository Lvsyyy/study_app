"""The parts of a subject that one exam covers.

A batch only names topics and subtopics of the bank; the round it starts is
still built from statements, so nothing is stored per batch. Names that no
longer exist are skipped, which shrinks the batch after a rename instead of
breaking the exam button.
"""
from __future__ import annotations

EXAM_BATCHES: dict[str, dict] = {
    "BS": {
        "topics": (
            "Bootvorgang",
            "Dateisysteme",
            "Virtualisierung",
            "Benutzerkonten und Benutzergruppen",
        ),
    },
}


def exam_batch(subject: str) -> dict | None:
    return EXAM_BATCHES.get(subject)


def batch_subtopics(tree, batch: dict) -> tuple[str, ...]:
    """The subtopics a batch covers, in the order the subject tree lists them.

    Topics cover all their subtopics, named subtopics are added on top, and
    duplicates disappear, so overlapping entries are harmless.
    """
    topics = set(batch.get("topics", ()))
    subtopics = set(batch.get("subtopics", ()))
    names: list[str] = []
    for topic in tree:
        for subtopic in topic["subtopics"]:
            name = subtopic["name"]
            if (topic["topic"] in topics or name in subtopics) and name not in names:
                names.append(name)
    return tuple(names)
