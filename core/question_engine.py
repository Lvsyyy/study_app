"""The question engine: it builds activities out of statements.

Nothing here stores or authors a question. Every activity is derived from the
statements of a unit, and every wrong option is another real statement or unit
from the same pool. Add a statement and all formats that can use it appear;
edit it and every activity changes at once.

The module is Qt-free and SQL-free, so the rules can be exercised directly.
"""
from __future__ import annotations

import heapq
import random
import re
import unicodedata
from collections.abc import Callable
from dataclasses import dataclass, field
from functools import lru_cache

from core.i18n import tr

# -- vocabulary -------------------------------------------------------------

ROLE_DEFINITION = "definition"
ROLE_TASK = "aufgabe"
ROLE_JUSTIFICATION = "justification"
ROLE_ADVANTAGE = "advantage"
ROLE_DISADVANTAGE = "disadvantage"
ROLE_EXAMPLE = "example"
ROLE_MERKMAL = "merkmal"
ROLE_PLAIN = "plain"

ROLES = (
    ROLE_DEFINITION,
    ROLE_TASK,
    ROLE_JUSTIFICATION,
    ROLE_ADVANTAGE,
    ROLE_DISADVANTAGE,
    ROLE_EXAMPLE,
    ROLE_MERKMAL,
    ROLE_PLAIN,
)

KIND_TYPED_RECALL = "typed_recall"
KIND_MARK_ALL = "mark_all"
KIND_SINGLE_BEST = "single_best"
KIND_ORDERING = "ordering"
KIND_COMPARISON = "comparison"
KIND_CONTRAST = "contrast"
KIND_ODD_ONE_OUT = "odd_one_out"
KIND_MATCHING = "matching"

# What a claim does for the unit it belongs to. A definition says what a thing
# is; a task claim says what it does. Every selection format asks about exactly
# one facet, so a learner can never tick an option by its shape alone.
FACET_DEFINITION = "definition"
FACET_TASK = "task"

ROLE_FACETS = {
    ROLE_DEFINITION: FACET_DEFINITION,
    ROLE_TASK: FACET_TASK,
    ROLE_MERKMAL: FACET_TASK,
    ROLE_PLAIN: FACET_TASK,
}

MIN_SEQUENCE = 3
MAX_SEQUENCE = 5
MIN_MATCHING_PAIRS = 3
MAX_MATCHING_PAIRS = 4

BLANK = "_____"

# The number of options a selection format may show. Wrong options are always
# other real units or statements, so these are upper bounds, never targets.
MAX_MARK_ALL_OPTIONS = 7
MAX_SINGLE_BEST_OPTIONS = 4
MAX_COMPARISON_CARDS = 8
MAX_TYPED_PER_UNIT = 3
MAX_SINGLE_BEST_PER_UNIT = 3


@lru_cache(maxsize=8192)
def normalize(text: str) -> str:
    """Case and whitespace insensitive form used for duplicate/lookup checks."""
    text = unicodedata.normalize("NFKC", text or "")
    return " ".join(text.split()).casefold()


def words(text: str) -> list[str]:
    return [part for part in (text or "").split() if part]


@lru_cache(maxsize=8192)
def _squash(text: str) -> str:
    """Punctuation-insensitive form, so "Power-On" matches "Power On".

    The bank writes abbreviations with hyphens ("Power-On Self-Test") and
    expansions without ("Power On Self Test"); only squashing both sides lets
    the leak check notice that one spells out the other.
    """
    return " ".join(re.sub(r"[^0-9a-zäöüß]+", " ", normalize(text)).split())


def mentions_text(text: str, name: str) -> bool:
    needle = _squash(name)
    return bool(needle) and needle in _squash(text)


@lru_cache(maxsize=4096)
def _aliases(
    name: str,
    abbreviation: str | None,
    spelled_out: str | None,
    accepted: tuple[str, ...],
) -> tuple[str, ...]:
    """Deduplicated names for one unit, cached by value, not by object."""
    seen: set[str] = set()
    aliases: list[str] = []
    for value in (name, abbreviation, spelled_out, *accepted):
        if not value:
            continue
        key = normalize(value)
        if key not in seen:
            seen.add(key)
            aliases.append(value)
    return tuple(aliases)


def unit_aliases(unit: Unit) -> tuple[str, ...]:
    """Every way the content names this unit, in one deduplicated tuple."""
    return _aliases(
        unit.name,
        unit.abbreviation,
        unit.spelled_out,
        tuple(unit.accepted_spellings),
    )


def reveals(statement: Statement, unit: Unit) -> bool:
    """True when a statement gives away which unit it belongs to.

    A gap counts as hidden text: asking for the term a gap stands for is the
    whole point of typed recall, so it is the blanked sentence that decides
    whether the answer is still readable. Such a statement may still be read,
    but it can never be an option that has to be identified.
    """
    visible = statement.blanked()
    return any(mentions_text(visible, alias) for alias in unit_aliases(unit))


def facet_of(statement: Statement) -> str | None:
    """Definition, task, or nothing askable (pros, cons, examples, support)."""
    return ROLE_FACETS.get(statement.role)


def facet_statements(unit: Unit, facet: str) -> tuple[Statement, ...]:
    return tuple(
        statement for statement in unit.askable() if facet_of(statement) == facet
    )


def gap_names_unit(statement: Statement, unit: Unit) -> bool:
    """True when the gap is a name of the unit, so the gap can be asked for."""
    if not statement.gap:
        return False
    return any(mentions_text(statement.gap, alias) for alias in unit_aliases(unit))


# -- model ------------------------------------------------------------------


@dataclass(frozen=True)
class Statement:
    """One claim about one unit; able to be right or wrong on its own."""

    id: int
    text: str
    role: str = ROLE_PLAIN
    gap: str | None = None
    sequence_position: int | None = None
    property_key: str | None = None

    @property
    def askable(self) -> bool:
        """Justifications are support material and are never asked."""
        return self.role != ROLE_JUSTIFICATION and bool(self.text.strip())

    def mentions(self, name: str) -> bool:
        """True when the term appears in the statement in any form.

        Deliberately a substring check: "FAT32" reveals the answer FAT and
        "Clustergröße" reveals Cluster. A false positive only hides an option,
        which is far cheaper than handing the answer away.
        """
        return mentions_text(self.text, name)

    def blanked(self) -> str:
        if not self.gap:
            return self.text
        return self.text.replace(self.gap, BLANK, 1)


@dataclass(frozen=True)
class Unit:
    """One thing a learner must be able to name and describe."""

    id: int
    name: str
    subtopic: str = ""
    topic: str = ""
    pool: int = 0
    abbreviation: str | None = None
    spelled_out: str | None = None
    accepted_spellings: tuple[str, ...] = ()
    statements: tuple[Statement, ...] = ()

    def askable(self) -> tuple[Statement, ...]:
        return tuple(statement for statement in self.statements if statement.askable)

    def labelled(self) -> str:
        return f"{self.subtopic} · {self.name}" if self.subtopic else self.name


@dataclass(frozen=True)
class Activity:
    """A generated item. Nothing here is stored; it is rebuilt from statements."""

    kind: str
    prompt: str
    body: str
    payload: dict
    unit: Unit
    statement_id: int | None = None
    answer: str = ""
    accepted: tuple[str, ...] = ()
    hints: tuple[str, ...] = ()
    support: tuple[str, ...] = field(default=())
    # Content whose answers need a comparison of its own (the word list folds
    # brackets, slashes and placeholders away) judges the typed text here. It
    # is never built from statements; the page calls it instead of `answer`.
    checker: Callable[[str], bool] | None = None

    @property
    def unit_id(self) -> int:
        return self.unit.id

    @property
    def unit_name(self) -> str:
        return self.unit.name

    def solution(self) -> str:
        """Everything valid, never only the part the learner missed."""
        if self.kind == KIND_TYPED_RECALL:
            lines = [self.answer]
            lines.extend(
                tr("Also accepted: {answer}", answer=value)
                for value in self.accepted
            )
        elif self.kind == KIND_ORDERING:
            lines = [
                f"{index + 1}. {item}"
                for index, item in enumerate(self.payload.get("items", []))
            ]
        elif self.kind in (KIND_COMPARISON, KIND_CONTRAST):
            grouped: dict[str, list[str]] = {}
            for card in self.payload.get("cards", []):
                grouped.setdefault(str(card.get("category", "")), []).append(
                    str(card.get("text", ""))
                )
            lines = []
            for category in self.payload.get("categories", []):
                lines.append(str(category))
                lines.extend(f"• {text}" for text in grouped.get(str(category), []))
        elif self.kind == KIND_MATCHING:
            lines = [
                f"{pair.get('left', '')} — {pair.get('right', '')}"
                for pair in self.payload.get("pairs", [])
            ]
        elif self.kind == KIND_SINGLE_BEST:
            lines = [str(option) for option in self.correct_texts()]
        else:
            lines = [f"✓ {text}" for text in self.correct_texts()]

        if self.support:
            lines.extend(("", tr("Supporting material:")))
            lines.extend(f"• {text}" for text in self.support)
        return "\n".join(lines)

    def correct_texts(self) -> list[str]:
        options = [str(option) for option in self.payload.get("options", [])]
        return [
            options[index]
            for index in self.payload.get("correct", [])
            if isinstance(index, int) and 0 <= index < len(options)
        ]


# -- single-unit formats ----------------------------------------------------


def typed_recall(unit: Unit) -> list[Activity]:
    """A gap to fill in, or an abbreviation to spell out."""
    activities = []
    for statement in unit.askable():
        if not statement.gap:
            continue
        answer = statement.gap
        aliases = unit_aliases(unit)
        accepted: tuple[str, ...] = ()
        # A gap on the unit ("des Arbeitsspeichers") must accept the base form
        # and the other names of the same thing — but never a form the sentence
        # itself still shows, because that would give the answer away.
        normalized_answer = normalize(answer)
        normalized_aliases = tuple((alias, normalize(alias)) for alias in aliases)
        if any(key in normalized_answer for _alias, key in normalized_aliases):
            visible = normalize(statement.blanked())
            accepted = tuple(
                alias
                for alias, key in normalized_aliases
                if key != normalized_answer and key not in visible
            )
        activities.append(
            Activity(
                kind=KIND_TYPED_RECALL,
                prompt=tr("Complete the sentence."),
                body=statement.blanked(),
                payload={
                    "sentence": statement.blanked(),
                    "answer": answer,
                    "accepted": list(accepted),
                },
                unit=unit,
                statement_id=statement.id,
                answer=answer,
                accepted=accepted,
                hints=_typed_hints(unit, statement, answer),
            )
        )
        if len(activities) >= MAX_TYPED_PER_UNIT:
            break

    if unit.abbreviation and unit.spelled_out:
        activities.append(
            Activity(
                kind=KIND_TYPED_RECALL,
                prompt=tr("What does {term} stand for?", term=unit.abbreviation),
                body="",
                payload={
                    "sentence": "",
                    "answer": unit.spelled_out,
                    "accepted": [],
                },
                unit=unit,
                answer=unit.spelled_out,
                hints=_typed_hints(unit, None, unit.spelled_out),
            )
        )
    return activities


def _typed_hints(unit: Unit, statement: Statement | None, answer: str) -> tuple[str, ...]:
    """Three hints on request: role, shape of the answer, related claim.

    A hint must never contain the answer or a name of the unit it belongs to,
    otherwise the first click of a ladder hands the item away.
    """
    role = statement.role if statement else ROLE_DEFINITION
    hints = [tr("This claim is a {role}.", role=tr(role))]

    terms = words(answer)
    first = terms[0][0] if terms else "?"
    hints.append(
        tr(
            "The answer has {count} word(s) and starts with “{letter}”.",
            count=len(terms),
            letter=first,
        )
    )

    blocked = [normalize(alias) for alias in (*unit_aliases(unit), answer)]
    support = next(
        (
            other.text
            for other in unit.askable()
            if other is not statement
            and other.text
            and not any(alias in normalize(other.text) for alias in blocked if alias)
        ),
        "",
    )
    if support:
        hints.append(tr("Related statement: {statement}", statement=support))
    else:
        # No names here: a subtopic called "Firmware" would spell out the answer.
        hints.append(
            tr(
                "The answer is {count} character(s) long.",
                count=len(answer.strip()),
            )
        )
    return tuple(hints)


class DecoyPicker:
    """Hands out wrong options, spread evenly over one round.

    Taking "the first three other units" made every item of a subject show the
    same fake answers. This remembers how often a unit or claim already served
    as a decoy and prefers the least used one, so a fake answer never follows
    the same fake answer into the next item.
    """

    def __init__(self, rng: random.Random | None = None):
        self.rng = rng or random.Random()
        self._used: dict[str, int] = {}

    def _rank(self, items, key, count):
        # Only the first `count` items are used, so a full sort is wasted work.
        return heapq.nsmallest(
            count,
            items,
            key=lambda item: (self._used.get(key(item), 0), self.rng.random()),
        )

    def _remember(self, items, key) -> None:
        for item in items:
            self._used[key(item)] = self._used.get(key(item), 0) + 1

    def units(self, candidates, count: int) -> list[Unit]:
        unique: dict[int, Unit] = {}
        for unit in candidates:
            unique.setdefault(unit.id, unit)
        picked = self._rank(
            list(unique.values()), lambda unit: f"u{unit.id}", count
        )
        self._remember(picked, lambda unit: f"u{unit.id}")
        return picked

    def spool(self, candidates, count: int) -> list[Statement]:
        """At most one claim per foreign unit, the least used ones first."""
        by_unit: dict[int, list[tuple[Unit, Statement]]] = {}
        for unit, statement in candidates:
            by_unit.setdefault(unit.id, []).append((unit, statement))
        options = [self.rng.choice(items) for items in by_unit.values()]
        picked = self._rank(options, lambda pair: f"s{pair[1].id}", count)
        self._remember(picked, lambda pair: f"s{pair[1].id}")
        return [statement for _unit, statement in picked]


def _task_claims(unit: Unit) -> list[Statement]:
    """Claims that say what the unit does; never what it is.

    A claim with a gap is left out: as an option it would show the blank
    instead of the word, and the word may be the very name being asked for.
    """
    return [
        statement
        for statement in facet_statements(unit, FACET_TASK)
        if not statement.gap and not reveals(statement, unit)
    ]


def _task_decoys(
    unit: Unit, pool: tuple[Unit, ...], picker: DecoyPicker, count: int
) -> list[Statement]:
    candidates = [
        (other, statement)
        for other in pool
        if other.id != unit.id
        for statement in facet_statements(other, FACET_TASK)
        if not statement.gap
        and not reveals(statement, other)
        and not reveals(statement, unit)
    ]
    return picker.spool(candidates, count)


def mark_all(
    unit: Unit, pool: tuple[Unit, ...], picker: DecoyPicker | None = None
) -> Activity | None:
    """'Which characteristics describe X?' — one facet, never a mixture.

    Definitions answer a different question (what is it?) and are asked on
    their own; mixing both in one item let a learner tick options by their
    shape instead of by the concept. The count is never stated and every
    option is another real claim about a real unit.
    """
    own = _task_claims(unit)[:4]
    if len(own) < 2:
        return None

    decoys = _task_decoys(unit, pool, picker or DecoyPicker(), 3)
    if len(decoys) < 2:
        return None

    options = [statement.text for statement in own]
    options.extend(statement.text for statement in decoys)
    return Activity(
        kind=KIND_MARK_ALL,
        prompt=tr("Which characteristics describe {unit}?", unit=unit.name),
        body="",
        payload={"options": options, "correct": list(range(len(own)))},
        unit=unit,
        statement_id=None,
        support=_justifications(unit),
    )


def _askable_claim(statement: Statement, unit: Unit) -> tuple[str, str] | None:
    """Prompt and body for one claim, or None when it cannot be asked."""
    if reveals(statement, unit):
        return None
    if statement.gap:
        # A gap is always shown blanked; a gap on anything but the unit itself
        # cannot be answered with a term, so it stays with typed recall.
        if not gap_names_unit(statement, unit):
            return None
        return tr("Which term fills the gap?"), statement.blanked()
    if facet_of(statement) == FACET_DEFINITION:
        return tr("Which term is described here?"), statement.text
    return tr("Which term does this task belong to?"), statement.text


def single_best(
    unit: Unit,
    pool: tuple[Unit, ...],
    picker: DecoyPicker | None = None,
    asked: set[tuple[int, int]] | None = None,
) -> list[Activity]:
    """'Which term is this?' — options are other real units.

    A definition and a task claim become two different questions, so the item
    itself says whether it asks what a thing is or what it does. Options are
    units the sentence does not already name. Claims already asked elsewhere
    in the round (`asked`) are skipped, so one sentence never becomes both a
    typed gap and the same gap with options.
    """
    picker = picker or DecoyPicker()
    others = [other for other in pool if other.id != unit.id and other.askable()]
    if len(others) < MAX_SINGLE_BEST_OPTIONS - 1:
        return []

    activities = []
    for statement in unit.askable():
        if asked is not None and (unit.id, statement.id) in asked:
            continue
        question = _askable_claim(statement, unit)
        if question is None:
            continue
        prompt, body = question
        blocked = {
            other.id
            for other in others
            if any(mentions_text(body, alias) for alias in unit_aliases(other))
            # A wrong option that contains the answer ("Half-Duplex" beside
            # "Duplex") points at the right one without any knowledge.
            or any(mentions_text(other.name, alias) for alias in unit_aliases(unit))
        }
        candidates = [other for other in others if other.id not in blocked]
        options = picker.units(candidates, MAX_SINGLE_BEST_OPTIONS - 1)
        if len(options) < MAX_SINGLE_BEST_OPTIONS - 1:
            continue
        options = [unit, *options]
        picker.rng.shuffle(options)
        names = [option.name for option in options]
        activities.append(
            Activity(
                kind=KIND_SINGLE_BEST,
                prompt=prompt,
                body=body,
                payload={"options": names, "correct": [names.index(unit.name)]},
                unit=unit,
                statement_id=statement.id,
                support=_justifications(unit),
            )
        )
        if len(activities) >= MAX_SINGLE_BEST_PER_UNIT:
            break
    return activities


def odd_one_out(
    unit: Unit, pool: tuple[Unit, ...], picker: DecoyPicker | None = None
) -> Activity | None:
    """'Which claim is not about X?' — real claims plus one impostor."""
    picker = picker or DecoyPicker()
    own = _task_claims(unit)[:3]
    if len(own) < 2:
        return None

    decoys = _task_decoys(unit, pool, picker, 1)
    if not decoys:
        return None

    options = [statement.text for statement in own] + [decoys[0].text]
    picker.rng.shuffle(options)
    return Activity(
        kind=KIND_ODD_ONE_OUT,
        prompt=tr("Which statement does not describe {unit}?", unit=unit.name),
        body="",
        payload={"options": options, "correct": [options.index(decoys[0].text)]},
        unit=unit,
        statement_id=None,
        support=_justifications(unit),
    )


def ordering(unit: Unit) -> Activity | None:
    """Only a real order produces an ordering item."""
    sequenced = [
        statement
        for statement in unit.askable()
        if statement.sequence_position is not None
    ]
    positions = sorted(
        statement.sequence_position for statement in sequenced
    )
    if len(sequenced) < MIN_SEQUENCE or len(sequenced) > MAX_SEQUENCE:
        return None
    if positions != list(range(1, len(sequenced) + 1)):
        return None

    ordered = sorted(sequenced, key=lambda statement: statement.sequence_position)
    return Activity(
        kind=KIND_ORDERING,
        prompt=tr("Put these statements in the correct order."),
        body="",
        payload={"items": [statement.text for statement in ordered]},
        unit=unit,
        support=_justifications(unit),
    )


# -- pool formats -----------------------------------------------------------


def _shared_property_keys(units: tuple[Unit, ...]) -> list[str]:
    keys: dict[str, set[int]] = {}
    for unit in units:
        for statement in unit.askable():
            if statement.property_key:
                keys.setdefault(statement.property_key, set()).add(unit.id)
    return sorted(key for key, owners in keys.items() if len(owners) >= 2)


def comparison(units: tuple[Unit, ...]) -> Activity | None:
    """Two or more units sharing two property keys make one table."""
    shared = _shared_property_keys(units)
    if len(shared) < 2:
        return None

    cards = []
    for unit in units:
        for statement in unit.askable():
            # A card that names its own concept would assign itself.
            if statement.property_key in shared and not reveals(statement, unit):
                cards.append({"text": statement.text, "category": unit.name})
            if len(cards) >= MAX_COMPARISON_CARDS:
                break
        if len(cards) >= MAX_COMPARISON_CARDS:
            break

    categories = []
    for card in cards:
        if card["category"] not in categories:
            categories.append(card["category"])
    if len(categories) < 2 or len(cards) < 3:
        return None

    return Activity(
        kind=KIND_COMPARISON,
        prompt=tr("Assign each statement to the right concept."),
        body="",
        payload={"categories": categories, "cards": cards},
        unit=units[0],
        support=tuple(
            text for unit in units for text in _justifications(unit)
        ),
    )


def contrast(first: Unit, second: Unit) -> Activity | None:
    """'How do A and B differ?' for two units the learner actually confuses."""
    cards = []
    for unit in (first, second):
        own_cards = [
            statement.text
            for statement in unit.askable()
            if not reveals(statement, unit)
        ]
        if not own_cards:
            return None
        for text in own_cards[:3]:
            cards.append({"text": text, "category": unit.name})
    if len(cards) < 4:
        return None

    return Activity(
        kind=KIND_CONTRAST,
        prompt=tr(
            "How do {first} and {second} differ?",
            first=first.name,
            second=second.name,
        ),
        body="",
        payload={
            "categories": [first.name, second.name],
            "cards": cards,
        },
        unit=first,
        support=tuple(_justifications(first) + _justifications(second)),
    )


def _justifications(unit: Unit) -> list[str]:
    return [
        statement.text
        for statement in unit.statements
        if statement.role == ROLE_JUSTIFICATION and statement.text
    ]


def comparisons_for(pool: tuple[Unit, ...]) -> list[Activity]:
    """One comparison per group of units that really shares property keys."""
    units = [unit for unit in pool if unit.askable()]
    if len(units) < 2:
        return []

    # The property keys of a unit never change during a round, so compute them
    # once instead of rebuilding both sets for every pair.
    key_sets = [
        frozenset(
            statement.property_key
            for statement in unit.askable()
            if statement.property_key
        )
        for unit in units
    ]

    groups: list[tuple[Unit, ...]] = []
    group_ids: list[set[int]] = []
    for index, unit in enumerate(units):
        for other_index in range(index + 1, len(units)):
            other = units[other_index]
            if len(key_sets[index] & key_sets[other_index]) < 2:
                continue
            for group_index, ids in enumerate(group_ids):
                if unit.id in ids or other.id in ids:
                    groups[group_index] = tuple(
                        dict.fromkeys((*groups[group_index], unit, other))
                    )
                    ids.update((unit.id, other.id))
                    break
            else:
                groups.append((unit, other))
                group_ids.append({unit.id, other.id})

    activities = []
    for group in groups:
        activity = comparison(group[:4])
        if activity is not None:
            activities.append(activity)
    return activities


def matching_for(
    units: list[Unit], rng: random.Random | None = None
) -> list[Activity]:
    """One matching board per topic: terms on the left, claims on the right."""
    rng = rng or random.Random()
    groups: dict[str, list[Unit]] = {}
    for unit in units:
        groups.setdefault(unit.topic or unit.subtopic, []).append(unit)

    activities = []
    for group in groups.values():
        if len(group) < MIN_MATCHING_PAIRS:
            continue
        for facet, prompt in (
            (FACET_DEFINITION, tr("Match each term with its definition.")),
            (FACET_TASK, tr("Match each term with what it does.")),
        ):
            pairs = [
                (unit, _pair_text(unit, facet), unit_aliases(unit))
                for unit in group
            ]
            pairs = [item for item in pairs if item[1]]
            if len(pairs) < MIN_MATCHING_PAIRS:
                continue
            rng.shuffle(pairs)
            chosen = pairs[:MAX_MATCHING_PAIRS]
            usable = []
            for unit, text, _aliases in chosen:
                # A card that names another term on the board answers its own
                # pair by reading, so it is dropped instead of shown.
                if any(
                    other.id != unit.id
                    and mentions_text(text, alias)
                    for other, _text, aliases in chosen
                    for alias in aliases
                ):
                    continue
                usable.append((unit, text))
            # Two terms with the same claim make a card with two right answers:
            # identical texts keep only the first one.
            unique: list[tuple[Unit, str]] = []
            seen_texts: set[str] = set()
            for unit, text in usable:
                key = normalize(text)
                if key in seen_texts:
                    continue
                seen_texts.add(key)
                unique.append((unit, text))
            usable = unique
            if len(usable) < MIN_MATCHING_PAIRS:
                continue
            activities.append(
                Activity(
                    kind=KIND_MATCHING,
                    prompt=prompt,
                    body="",
                    payload={
                        "pairs": [
                            {"left": unit.name, "right": text}
                            for unit, text in usable
                        ]
                    },
                    unit=usable[0][0],
                    support=tuple(
                        line
                        for unit, _text in usable
                        for line in _justifications(unit)
                    ),
                )
            )
            break
    return activities


def _pair_text(unit: Unit, facet: str) -> str:
    """A claim that can be paired with its term without naming it."""
    for statement in facet_statements(unit, facet):
        # A gap is asked as typed recall; as a card it would be the same
        # sentence with a blank and turn matching into a second gap item.
        if statement.gap:
            continue
        text = statement.text
        if any(mentions_text(text, alias) for alias in unit_aliases(unit)):
            continue
        return text
    return ""


# -- round building ---------------------------------------------------------


def build_round(
    targets: list[Unit],
    pool: list[Unit],
    confusions: list[tuple[int, int]] | None = None,
    rng: random.Random | None = None,
) -> list[Activity]:
    """Turn the chosen units into one practice round.

    `targets` are the units the learner selected; `pool` must contain them and
    every unit whose statements or names may be used as options. Mixing is the
    caller's job (through pool numbers) — this function never widens it.
    """
    rng = rng or random.Random()
    pool = tuple(pool)
    picker = DecoyPicker(rng)
    by_id = {unit.id: unit for unit in pool}
    buckets: dict[int, list[Activity]] = {}

    asked: set[tuple[int, int]] = set()
    for unit in targets:
        activities = typed_recall(unit)
        # Typed gaps are the harder form of the same sentence; whatever they
        # asked is not asked again with options in the same round.
        asked.update(
            (unit.id, activity.statement_id)
            for activity in activities
            if activity.statement_id is not None
        )
        activities.extend(single_best(unit, pool, picker, asked))
        multiple = mark_all(unit, pool, picker)
        if multiple is not None:
            activities.append(multiple)
        odd = odd_one_out(unit, pool, picker)
        if odd is not None:
            activities.append(odd)
        order = ordering(unit)
        if order is not None:
            activities.append(order)
        rng.shuffle(activities)
        buckets[unit.id] = activities

    # A table only compares units of this round: the whole subject pool would
    # repeat the same unrelated comparisons in every subtopic practice.
    extras = comparisons_for(tuple(targets)) + matching_for(targets, rng)
    target_ids = {unit.id for unit in targets}
    for first_id, second_id in confusions or ():
        if first_id not in target_ids or second_id not in target_ids:
            continue
        first, second = by_id.get(first_id), by_id.get(second_id)
        if first is None or second is None:
            continue
        activity = contrast(first, second)
        if activity is not None:
            extras.append(activity)
    rng.shuffle(extras)

    # Deal one activity per unit in turn, so two items about the same unit are
    # never adjacent. The pool-level formats are dealt in between.
    order = list(buckets)
    rng.shuffle(order)
    round_items: list[Activity] = []
    while order:
        remaining = []
        for unit_id in order:
            if buckets[unit_id]:
                round_items.append(buckets[unit_id].pop())
                remaining.append(unit_id)
        order = remaining

    for activity in extras:
        position = rng.randint(0, len(round_items)) if round_items else 0
        round_items.insert(min(position, len(round_items)), activity)

    return round_items

