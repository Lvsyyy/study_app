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

# WebUntis reports school subjects by their long or short name. The app keeps
# one language subject, English, whose word list is practised in both
# directions, so a Deutsch or Englisch exam uses that word list.
EXAM_SUBJECT_ALIASES: dict[str, str] = {
    "nt": "NT",
    "netzwerktechnik": "NT",
    "bs": "BS",
    "betriebssysteme": "BS",
    "betriebssysteme/netzwerktechnik": "BS",
    "cs": "CS",
    "computersystem": "CS",
    "computersysteme": "CS",
    "computersysteme gruppe 1": "CS",
    "computersysteme gruppe 2": "CS",
    "cs 1": "CS",
    "cs 2": "CS",
    "cs_p": "CS_P",
    "computersystem praxis": "CS_P",
    "computersysteme praxis": "CS_P",
    "pug": "PuG",
    "politik und gesellschaft": "PuG",
    "math": "Math",
    "mathematik": "Math",
    "m": "Math",
    "english": "English",
    "englisch": "English",
    "e": "English",
    "deutsch": "English",
    "german": "English",
    "d": "English",
}


def exam_batch(subject: str) -> dict | None:
    return EXAM_BATCHES.get(subject)


def exam_subject_code(*names: str) -> str | None:
    """Map a school subject name or short name to an app subject code.

    Both names from WebUntis are passed in, so a short name such as ``D`` or
    ``CS 2`` resolves even when the long name uses a different spelling.
    """
    for value in names:
        normalized = " ".join(str(value or "").strip().casefold().split())
        if not normalized:
            continue
        code = EXAM_SUBJECT_ALIASES.get(normalized)
        if code:
            return code
    return None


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
    duplicates disappear, so overlapping entries are harmless. An `all_topics`
    batch covers every subtopic the tree carries.
    """
    if batch.get("all_topics"):
        return tuple(
            subtopic["name"]
            for topic in tree
            for subtopic in topic["subtopics"]
        )
    topics = set(batch.get("topics", ()))
    subtopics = set(batch.get("subtopics", ()))
    names: list[str] = []
    for topic in tree:
        for subtopic in topic["subtopics"]:
            name = subtopic["name"]
            if (topic["topic"] in topics or name in subtopics) and name not in names:
                names.append(name)
    return tuple(names)
