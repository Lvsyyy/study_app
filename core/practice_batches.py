"""Fixed exam batches: the parts of one subject that a single exam covers.

A batch only names topics and subtopics of the bank; the round it starts is
still built from statements, so nothing is stored per batch. Names that no
longer exist are skipped, which shrinks a batch after a rename instead of
breaking the button.
"""
from __future__ import annotations

EXAM_BATCHES: dict[str, tuple[dict, ...]] = {
    "BS": (
        {
            "id": "bs-exam",
            "label": "Boot, file systems, VMs and accounts",
            "topics": ("Bootvorgang", "Dateisysteme", "Virtualisierung"),
            "subtopics": ("Konten und Gruppen",),
        },
    ),
}


def batches_for(subject: str) -> tuple[dict, ...]:
    return EXAM_BATCHES.get(subject, ())


def find_batch(subject: str, batch_id: str) -> dict | None:
    return next(
        (batch for batch in batches_for(subject) if batch["id"] == batch_id),
        None,
    )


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
