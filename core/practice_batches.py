"""The parts of a subject that one exam covers.

A batch only names topics and subtopics of the bank; the round it starts is
still built from statements, so nothing is stored per batch. Names that no
longer exist are skipped, which shrinks the batch after a rename instead of
breaking the exam button.
"""
from __future__ import annotations

EXAM_BATCHES: dict[str, dict] = {
    # Every topic of CS_P is exam material, so the whole subject is covered
    # instead of a hand-picked list that goes stale when a topic is added.
    "CS_P": {"all_topics": True},
    # The English word list is always exam material, and the units are simply
    # replaced with whatever words the next test needs. Naming units here
    # would go stale on every swap, so the whole subject stays highlighted.
    "English": {"all_topics": True},
}


def exam_batch(subject: str) -> dict | None:
    return EXAM_BATCHES.get(subject)


def exam_covers(subject: str, topic: str, heading: str = "") -> bool:
    """True when a reference section falls inside the subject's exam batch.

    A batch names whole topics and, occasionally, single subtopics. Info
    headings use the same names as the bank, so a heading can stand in for a
    named subtopic. A batch marked `all_topics` (the English word list) covers
    every topic of its subject.
    """
    batch = exam_batch(subject)
    if not batch:
        return False
    if batch.get("all_topics"):
        return True
    if topic in batch.get("topics", ()):
        return True
    return heading in batch.get("subtopics", ())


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
