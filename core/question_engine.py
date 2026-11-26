"""The question engine: it builds activities out of statements.

Nothing here stores or authors a question. Every activity is derived from the
statements of a unit, and every wrong option is another real statement or unit
from the same pool. Add a statement and all formats that can use it appear;
edit it and every activity changes at once.

The module is Qt-free and SQL-free, so the rules can be exercised directly.
"""
from __future__ import annotations

import random
import unicodedata
from dataclasses import dataclass, field

from core.i18n import tr

# -- vocabulary -------------------------------------------------------------

ROLE_DEFINITION = "definition"
ROLE_JUSTIFICATION = "justification"
ROLE_ADVANTAGE = "advantage"
ROLE_DISADVANTAGE = "disadvantage"
ROLE_EXAMPLE = "example"
ROLE_MERKMAL = "merkmal"
ROLE_PLAIN = "plain"

ROLES = (
    ROLE_DEFINITION,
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

MIN_SEQUENCE = 3
MAX_SEQUENCE = 5

BLANK = "_____"

# The number of options a selection format may show. Wrong options are always
# other real units or statements, so these are upper bounds, never targets.
MAX_MARK_ALL_OPTIONS = 7
MAX_SINGLE_BEST_OPTIONS = 4
MAX_COMPARISON_CARDS = 8
MAX_TYPED_PER_UNIT = 3
MAX_SINGLE_BEST_PER_UNIT = 2


def normalize(text: str) -> str:
    """Case and whitespace insensitive form used for duplicate/lookup checks."""
    text = unicodedata.normalize("NFKC", text or "")
    return " ".join(text.split()).casefold()


def words(text: str) -> list[str]:
    return [part for part in (text or "").split() if part]


def unit_aliases(unit: Unit) -> tuple[str, ...]:
    """Every way the content names this unit, in one deduplicated tuple."""
    values = (
        unit.name,
        unit.abbreviation,
        unit.spelled_out,
        *unit.accepted_spellings,
    )
    seen: list[str] = []
    for value in values:
        if value and normalize(value) not in {normalize(item) for item in seen}:
            seen.append(value)
    return tuple(seen)


def reveals(statement: Statement, unit: Unit) -> bool:
    """True when a statement gives away which unit it belongs to.

    Such a statement may still be read, but it can never be an option that
    has to be identified, nor a hint that is supposed to leave work to do.
    """
    return any(statement.mentions(alias) for alias in unit_aliases(unit))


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
        needle = normalize(name)
        return bool(needle) and needle in normalize(self.text)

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
        if any(normalize(alias) in normalize(answer) for alias in aliases):
            visible = normalize(statement.blanked())
            accepted = tuple(
                alias
                for alias in aliases
                if normalize(alias) != normalize(answer)
                and normalize(alias) not in visible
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


def mark_all(unit: Unit, pool: tuple[Unit, ...]) -> Activity | None:
    """'Which statements describe X?' — the count is never stated.

    Every option has to earn its place by content alone. A claim that names
    the asked unit ticks itself, and a claim that names the unit it belongs to
    marks itself wrong; either way the learner reads the label instead of
    knowing the concept, so both stay out. That is why each unit carries at
    least two claims that avoid its own name — `unit_errors` refuses a bank
    where it does not.
    """
    own = [statement for statement in unit.askable() if not reveals(statement, unit)][:4]
    if len(own) < 2:
        return None

    others = [other for other in pool if other.id != unit.id and other.askable()]
    if len(others) < 2:
        return None

    decoys: list[Statement] = []
    seen = {normalize(statement.text) for statement in own}
    for other in others:
        for statement in other.askable():
            if reveals(statement, unit) or reveals(statement, other):
                continue
            key = normalize(statement.text)
            if key in seen:
                continue
            decoys.append(statement)
            seen.add(key)
        if len(decoys) >= 3:
            break
    if len(decoys) < 2:
        return None

    options = [statement.text for statement in own] + [
        statement.text for statement in decoys[:3]
    ]
    correct = list(range(len(own)))
    return Activity(
        kind=KIND_MARK_ALL,
        prompt=tr("Which statements describe {unit}?", unit=unit.name),
        body="",
        payload={"options": options, "correct": correct},
        unit=unit,
        statement_id=None,
        support=_justifications(unit),
    )


def single_best(
    unit: Unit, pool: tuple[Unit, ...], rng: random.Random
) -> list[Activity]:
    """'Which term fits this statement?' — options are other real units."""
    others = [other for other in pool if other.id != unit.id and other.askable()]
    if len(others) < 3:
        return []

    activities = []
    for statement in unit.askable():
        # A statement that names its own unit would give the answer away, and a
        # statement that names another option would make two answers correct.
        if reveals(statement, unit):
            continue
        blocked = {
            other.id
            for other in others
            if any(statement.mentions(alias) for alias in unit_aliases(other))
        }
        candidates = [other for other in others if other.id not in blocked]
        if len(candidates) < 3:
            continue

        options = [unit, *rng.sample(candidates, MAX_SINGLE_BEST_OPTIONS - 1)]
        rng.shuffle(options)
        names = [option.name for option in options]
        activities.append(
            Activity(
                kind=KIND_SINGLE_BEST,
                prompt=tr("Which term fits this statement?"),
                body=statement.text,
                payload={"options": names, "correct": [names.index(unit.name)]},
                unit=unit,
                statement_id=statement.id,
                support=_justifications(unit),
            )
        )
        if len(activities) >= MAX_SINGLE_BEST_PER_UNIT:
            break
    return activities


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

    groups: list[tuple[Unit, ...]] = []
    for index, unit in enumerate(units):
        for other in units[index + 1:]:
            if len(_shared_property_keys((unit, other))) >= 2:
                for group in groups:
                    if unit in group or other in group:
                        merged = tuple(dict.fromkeys((*group, unit, other)))
                        groups[groups.index(group)] = merged
                        break
                else:
                    groups.append((unit, other))

    activities = []
    for group in groups:
        activity = comparison(group[:4])
        if activity is not None:
            activities.append(activity)
    return activities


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
    by_id = {unit.id: unit for unit in pool}
    buckets: dict[int, list[Activity]] = {}

    for unit in targets:
        activities = typed_recall(unit)
        best = single_best(unit, pool, rng)
        activities.extend(best)
        multiple = mark_all(unit, pool)
        if multiple is not None:
            activities.append(multiple)
        order = ordering(unit)
        if order is not None:
            activities.append(order)
        rng.shuffle(activities)
        buckets[unit.id] = activities

    extras = comparisons_for(pool)
    for first_id, second_id in confusions or ():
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
    while any(buckets[unit_id] for unit_id in order):
        for unit_id in list(order):
            if buckets[unit_id]:
                round_items.append(buckets[unit_id].pop())

    for activity in extras:
        position = rng.randint(0, len(round_items)) if round_items else 0
        round_items.insert(min(position, len(round_items)), activity)

    return round_items

