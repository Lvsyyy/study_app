"""The small helpers that make a bank entry readable.

Kept apart from the content so a subject can live in its own module without
importing the whole bank back into itself.
"""
from __future__ import annotations

from core.question_engine import ROLE_PLAIN


def _split_gap(raw: str) -> tuple[str, str | None]:
    parts = raw.split("%%")
    if len(parts) == 1:
        return raw, None
    if len(parts) != 3 or not parts[1].strip():
        raise ValueError(f"Statement has an unpaired or empty gap marker: {raw!r}")
    return parts[0] + parts[1] + parts[2], parts[1]


def S(
    raw: str,
    role: str = ROLE_PLAIN,
    position: int | None = None,
    key: str | None = None,
) -> dict:
    """One statement. `key` is the property key used to compare units."""
    text, gap = _split_gap(raw)
    return {
        "text": text,
        "gap": gap,
        "role": role,
        "sequence_position": position,
        "property_key": key,
    }


def U(
    name: str,
    statements,
    abbreviation: str | None = None,
    spelled_out: str | None = None,
    accepted=(),
) -> dict:
    """One unit: a single thing, plus the claims that describe it."""
    return {
        "name": name,
        "statements": [
            S(item) if isinstance(item, str) else item for item in statements
        ],
        "abbreviation": abbreviation,
        "spelled_out": spelled_out,
        "accepted_spellings": tuple(accepted),
    }


def T(name: str, subtopics, pool: int | None = None) -> dict:
    return {"name": name, "subtopics": list(subtopics), "pool": pool}


def ST(name: str, units, pool: int | None = None, number: int | None = None) -> dict:
    """One subtopic. `number` is the pool it shares, `None` means its own."""
    return {"name": name, "units": list(units), "pool": number}
