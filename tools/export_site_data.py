"""Export the Information page of the desktop app for the static website.

The export runs the same queries the Qt page uses against a fresh in-memory
database, so the website always shows the bank that ships with the app instead
of a hand-maintained copy.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.practice_batches import exam_covers  # noqa: E402
from core.tutor_prompt import EXAM_TEMPLATE, TUTOR_TEMPLATE  # noqa: E402
from database.database import Database  # noqa: E402
from database.info_repository import InfoRepository  # noqa: E402
from database.vocab_repository import VocabRepository  # noqa: E402

OUTPUT = ROOT / "site" / "data" / "info.json"

# A word-list section is headed after the book page it came from, so its table
# can be filled from the stored pairs instead of parsing the bullet text.
PAGE_HEADING = re.compile(r"^Buchseite (\d+)$")


def vocab_by_section(infos) -> dict[tuple[str, int], list[dict]]:
    entries: dict[tuple[str, int], list[dict]] = {}
    for row in VocabRepository(infos.db).entries():
        key = (row["unit"], row["book_page"])
        entries.setdefault(key, []).append(
            {"english": row["english"], "german": row["german"]}
        )
    return entries


def build() -> dict:
    db = Database(":memory:")
    try:
        infos = InfoRepository(db)
        subjects = [dict(row) for row in infos.list_subjects()]
        sections = [dict(row) for row in infos.all_sections()]
        vocab = vocab_by_section(infos)
    finally:
        db.close()

    topics: dict[str, list[dict]] = {}
    for row in sections:
        bucket = topics.setdefault(row["subject"], [])
        if not bucket or bucket[-1]["name"] != row["topic"]:
            bucket.append({"name": row["topic"], "sections": []})
        section = {
            "heading": row["heading"],
            "body": row["body"],
            "exam": exam_covers(
                row["subject"], row["topic"], row["heading"]
            ),
        }
        page = PAGE_HEADING.match(row["heading"])
        if page:
            words = vocab.get((row["topic"], int(page.group(1))))
            if words:
                section["vocab"] = words
        bucket[-1]["sections"].append(section)

    return {
        # The website offers the same two prompts as the app. Only the templates
        # ship with the data: the site fills in the subject and its material.
        "prompts": {"tutor": TUTOR_TEMPLATE, "exam": EXAM_TEMPLATE},
        "subjects": [
            {
                "name": subject["name"],
                "topics": topics.get(subject["name"], []),
            }
            for subject in subjects
        ]
    }


def main() -> int:
    data = build()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    subjects = data["subjects"]
    topic_count = sum(len(subject["topics"]) for subject in subjects)
    section_count = sum(
        len(topic["sections"])
        for subject in subjects
        for topic in subject["topics"]
    )
    print(
        f"Exported {section_count} sections in {topic_count} topics "
        f"across {len(subjects)} subjects to {OUTPUT.relative_to(ROOT)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
