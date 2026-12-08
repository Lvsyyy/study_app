"""Export the Information page of the desktop app for the static website.

The export runs the same queries the Qt page uses against a fresh in-memory
database, so the website always shows the bank that ships with the app instead
of a hand-maintained copy.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.practice_batches import exam_covers  # noqa: E402
from core.tutor_prompt import EXAM_TEMPLATE, TUTOR_TEMPLATE  # noqa: E402
from database.database import Database  # noqa: E402
from database.info_repository import InfoRepository  # noqa: E402

OUTPUT = ROOT / "site" / "data" / "info.json"


def build() -> dict:
    db = Database(":memory:")
    try:
        infos = InfoRepository(db)
        subjects = [dict(row) for row in infos.list_subjects()]
        sections = [dict(row) for row in infos.all_sections()]
    finally:
        db.close()

    topics: dict[str, list[dict]] = {}
    for row in sections:
        bucket = topics.setdefault(row["subject"], [])
        if not bucket or bucket[-1]["name"] != row["topic"]:
            bucket.append({"name": row["topic"], "sections": []})
        bucket[-1]["sections"].append(
            {
                "heading": row["heading"],
                "body": row["body"],
                "exam": exam_covers(
                    row["subject"], row["topic"], row["heading"]
                ),
            }
        )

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
