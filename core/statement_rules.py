"""What the statement architecture refuses, and what a subtopic covers.

The rules live here, not in the editor, so the same check runs while seeding,
in the coverage report and in any future authoring screen.
"""
from __future__ import annotations

import re

from core.question_engine import (
    FACET_TASK,
    MAX_SEQUENCE,
    MIN_SEQUENCE,
    ROLES,
    Unit,
    facet_statements,
    normalize,
    reveals,
    words,
)

MIN_STATEMENT_WORDS = 8
MAX_GAP_WORDS = 3

# A statement that carries its own position in the text makes every ordering
# item trivial: the learner reads the order instead of knowing it.
SEQUENCE_MARKERS = (
    "zuerst",
    "zunächst",
    "anschließend",
    "danach",
    "schließlich",
    "zum schluss",
    "als nächstes",
    "erste",
    "zweite",
    "dritte",
    "vierte",
    "fünfte",
)


_SEQUENCE_PATTERNS = tuple(
    (marker, re.compile(rf"(?<![\w-]){re.escape(marker)}(?![\w-])"))
    for marker in SEQUENCE_MARKERS
)


def sequence_marks(text: str) -> list[str]:
    haystack = normalize(text)
    return [
        marker for marker, pattern in _SEQUENCE_PATTERNS if pattern.search(haystack)
    ]


def gap_occurrences(text: str, gap: str | None) -> int:
    if not gap:
        return 0
    return normalize(text).count(normalize(gap))


def statement_errors(
    text: str,
    gap: str | None = None,
    role: str = "plain",
    unit_name: str = "",
) -> list[str]:
    """Every reason this statement would be refused, in plain words."""
    errors: list[str] = []
    text = text or ""
    word_count = len(words(text))

    if word_count < MIN_STATEMENT_WORDS:
        errors.append(
            f"Statement has {word_count} words, "
            f"at least {MIN_STATEMENT_WORDS} are required: {text!r}"
        )
    if role not in ROLES:
        errors.append(f"Unknown role {role!r} for statement {text!r}")

    # The 8-word rule also caps the number of gaps: 8 words -> 2, 12 -> 3.
    if gap:
        if gap not in text:
            errors.append(f"Gap {gap!r} is not part of the statement {text!r}")
        if len(words(gap)) > MAX_GAP_WORDS:
            errors.append(
                f"Gap {gap!r} is longer than {MAX_GAP_WORDS} words in {text!r}"
            )
        if gap_occurrences(text, gap) > 1:
            errors.append(
                f"Gap {gap!r} appears more than once in {text!r}"
            )
        # A gap on the unit's own name is legal when the sentence names it once:
        # the worked example of the guide does exactly that. A second mention
        # gives the answer away, so the statement is refused instead.
        if unit_name:
            normalized_text = normalize(text)
            normalized_name = normalize(unit_name)
            if (
                normalized_name in normalized_text
                and normalized_text.count(normalized_name) > 1
            ):
                errors.append(
                    f"Statement names its unit {unit_name!r} more than once "
                    f"and has a gap: {text!r}"
                )

    # No more gaps than words // 4 is only reachable through repeated gaps,
    # which are already refused; the rule is kept explicit for clarity.
    if text.count("%%") % 2:
        errors.append(f"Unpaired gap marker in {text!r}")
    return errors


def unit_errors(unit: Unit) -> list[str]:
    errors: list[str] = []
    if not unit.statements:
        errors.append(f"Unit {unit.name!r} has no statements")

    seen: set[str] = set()
    for statement in unit.statements:
        key = normalize(statement.text)
        if key in seen:
            errors.append(f"Duplicate statement in unit {unit.name!r}: {statement.text!r}")
        seen.add(key)

    for statement in unit.statements:
        if statement.sequence_position is None:
            continue
        marks = sequence_marks(statement.text)
        if marks:
            errors.append(
                f"Sequenced statement reveals its position with {marks[0]!r} "
                f"in unit {unit.name!r}: {statement.text!r}"
            )

    positions = [
        statement.sequence_position
        for statement in unit.statements
        if statement.sequence_position is not None
    ]
    if len(positions) != len(set(positions)):
        errors.append(f"Duplicate sequence position in unit {unit.name!r}")
    if positions:
        expected = list(range(1, len(positions) + 1))
        if sorted(positions) != expected:
            errors.append(
                f"Sequence positions of unit {unit.name!r} must run from 1 to "
                f"{len(positions)} without gaps"
            )
        if not MIN_SEQUENCE <= len(positions) <= MAX_SEQUENCE:
            errors.append(
                f"Unit {unit.name!r} has {len(positions)} sequenced statements; "
                f"ordering needs {MIN_SEQUENCE} to {MAX_SEQUENCE}"
            )

    for statement in unit.statements:
        errors.extend(
            statement_errors(
                statement.text,
                statement.gap,
                statement.role,
                unit.name,
            )
        )
    return errors


def pool_errors(units: list[Unit]) -> list[str]:
    """Two units with the same name in one pool make every option ambiguous."""
    errors: list[str] = []
    seen: dict[str, str] = {}
    for unit in units:
        key = normalize(unit.name)
        if key in seen:
            errors.append(
                f"Units {seen[key]!r} and {unit.name!r} share a pool and a name"
            )
        else:
            seen[key] = unit.name

    # The same claim in two units of one pool would be a correct option for
    # both of them, so an item could never have a single answer.
    texts: dict[str, str] = {}
    for unit in units:
        for statement in unit.statements:
            key = normalize(statement.text)
            if key in texts and texts[key] != unit.name:
                errors.append(
                    f"Statement {statement.text!r} belongs to units "
                    f"{texts[key]!r} and {unit.name!r} of one pool"
                )
            else:
                texts.setdefault(key, unit.name)
    return errors


def coverage(units: list[Unit]) -> dict:
    """The coverage checklist of the guide, answered for one subtopic."""
    active = [unit for unit in units if unit.statements]
    askable = [unit for unit in active if unit.askable()]
    askable_statements = [unit.askable() for unit in askable]

    has_gap = any(
        statement.gap
        for statements in askable_statements
        for statement in statements
    )
    has_abbreviation = any(
        unit.abbreviation and unit.spelled_out for unit in active
    )
    key_sets = [
        frozenset(
            statement.property_key
            for statement in statements
            if statement.property_key
        )
        for statements in askable_statements
    ]
    shared_keys = max(
        (
            len(key_sets[index] & key_sets[other])
            for index in range(len(key_sets))
            for other in range(index + 1, len(key_sets))
        ),
        default=0,
    )
    ordering_ready = any(
        sum(
            1
            for statement in unit.askable()
            if statement.sequence_position is not None
        )
        >= MIN_SEQUENCE
        for unit in active
    )
    names_unique = len({normalize(unit.name) for unit in active}) == len(active)
    leakage = any(
        sum(1 for statement in unit.statements if statement.mentions(unit.name))
        > len(unit.statements) / 2
        for unit in active
    )
    # Statements that name their own unit cannot be options of a task item,
    # because they would tick themselves. Two others are needed for the format.
    mark_all_ready = all(
        len(
            [
                statement
                for statement in facet_statements(unit, FACET_TASK)
                if not reveals(statement, unit)
            ]
        )
        >= 2
        for unit in active
    )

    checklist = {
        "units": len(active),
        "three_units": len(active) >= 3,
        "two_statements_each": all(len(unit.statements) >= 2 for unit in active),
        "mark_all_ready": mark_all_ready,
        "typed_recall": has_gap or has_abbreviation,
        "abbreviation": has_abbreviation,
        "comparison": shared_keys >= 2,
        "ordering": ordering_ready,
        "unique_names": names_unique,
        "name_leakage": not leakage,
    }

    notes: list[str] = []
    if not checklist["abbreviation"]:
        notes.append("No abbreviation pair: abbreviation recall is skipped.")
    if not checklist["comparison"]:
        notes.append("No two units share two property keys: no table.")
    if not checklist["ordering"]:
        notes.append("No unit has three sequenced statements: no ordering.")
    if not checklist["typed_recall"]:
        notes.append("No gap or abbreviation pair: typed recall is impossible.")
    if not mark_all_ready:
        notes.append(
            "Some units have fewer than two task statements that avoid their "
            "own name: mark-all is skipped for them."
        )
    return {"checklist": checklist, "notes": notes}

