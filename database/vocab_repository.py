"""Stores the word list and turns it into practice items.

A word is asked as one typed-recall activity, so the statement practice page
runs it unchanged: the same header, hint ladder, counter, solution panel and
resume pill as every other subject. Only the format differs, because a
translation has no options to choose from.

Answer matching lives here too: an item is correct when the learner types any
of the stored glosses, which is what the comma-separated translations in the
book already are.
"""
from __future__ import annotations

import random
import re

from core.i18n import tr
from core.question_engine import KIND_TYPED_RECALL, Activity, Unit

from .vocab_bank import VOCAB_UNITS

SUBJECT = "English"
TO_GERMAN = "to-german"
TO_ENGLISH = "to-english"

_PLACEHOLDERS = re.compile(r"\b(?:sb|sth)\b")
_BRACKETS = re.compile(r"\([^)]*\)")
_BRACKET_CONTENT = re.compile(r"\(([^)]*)\)")


def seed_vocab(connection):
    """Insert every shipped headword once; re-running only fills gaps."""
    rows = [
        (unit, page, english, german, position, SUBJECT)
        for unit, entries in VOCAB_UNITS.items()
        for position, (page, english, german) in enumerate(entries)
    ]
    if not rows:
        return
    connection.executemany(
        """INSERT OR IGNORE INTO vocab
               (subject_id, unit, book_page, english, german, position)
           SELECT s.id, ?, ?, ?, ?, ?
           FROM subjects s WHERE s.name = ?""",
        rows,
    )


def glosses(german):
    """The comma-separated translations of one headword."""
    return tuple(
        part.strip() for part in str(german or "").split(",") if part.strip()
    )


def _normalize(text):
    """Fold a phrase down to letters, digits and German umlauts.

    Hyphens, brackets, slashes and spaces are how the book writes the same
    word differently from a learner, so they never decide an answer.
    """
    text = " ".join(str(text or "").split()).casefold()
    text = _PLACEHOLDERS.sub(" ", text)
    text = re.sub(r"^to\s+", "", text)
    text = text.replace("(", "").replace(")", "")
    return re.sub(r"[^0-9a-zäöüßàâçéèêëîïôûùÿœæ]+", "", text)


def _variants(text):
    """Every form a stored phrase may be typed as.

    The book writes optional parts in brackets, so "CEO (Chief Executive
    Officer)" must accept "CEO" as well as the full phrase.
    """
    text = str(text or "")
    forms = {_normalize(text), _normalize(_BRACKETS.sub(" ", text))}
    forms.update(
        _normalize(content) for content in _BRACKET_CONTENT.findall(text)
    )
    return {form for form in forms if form}


def accepted_answers(value):
    """All accepted spellings of one side of a card."""
    answers = set()
    for part in glosses(value) or (str(value or ""),):
        answers.update(_variants(part))
        if "/" in part:
            answers.update(
                variant
                for piece in part.split("/")
                for variant in _variants(piece)
            )
    return answers


def accepts(value, typed):
    """True when the typed translation matches one stored gloss."""
    normalized = _normalize(typed)
    return bool(normalized) and normalized in accepted_answers(value)


class VocabRepository:
    """Reads the stored word list; the practice page renders what it returns."""

    def __init__(self, db):
        self.db = db

    def units(self):
        return self.db.fetch_all(
            """SELECT v.unit AS unit,
                      COUNT(*) AS entries,
                      MIN(v.book_page) AS first_page,
                      MAX(v.book_page) AS last_page
               FROM vocab v
               JOIN subjects s ON s.id = v.subject_id
               WHERE s.name = ?
               GROUP BY v.unit
               ORDER BY v.unit""",
            (SUBJECT,),
        )

    def entries(self, unit=None):
        params: list = [SUBJECT]
        sql = """SELECT v.id AS id,
                        v.unit AS unit,
                        v.book_page AS book_page,
                        v.english AS english,
                        v.german AS german
                 FROM vocab v
                 JOIN subjects s ON s.id = v.subject_id
                 WHERE s.name = ?"""
        if unit:
            sql += " AND v.unit = ?"
            params.append(unit)
        sql += " ORDER BY v.position, v.id"
        return self.db.fetch_all(sql, tuple(params))

    def build_round(self, unit=None, rng=None):
        """A shuffled round of typed items, one direction per word."""
        rng = rng or random.Random()
        rows = [dict(row) for row in self.entries(unit)]
        rng.shuffle(rows)
        activities = []
        for row in rows:
            to_german = rng.random() < 0.5
            side = row["german"] if to_german else row["english"]
            asked = row["english"] if to_german else glosses(row["german"])[0]
            forms = _answer_parts(side)
            answer = forms[0] if forms else str(side)
            activities.append(
                Activity(
                    kind=KIND_TYPED_RECALL,
                    prompt=(
                        tr("Translate into German")
                        if to_german
                        else tr("Translate into English")
                    ),
                    body=asked,
                    payload={"sentence": "", "answer": answer, "accepted": []},
                    unit=Unit(id=row["id"], name=row["english"]),
                    answer=answer,
                    accepted=tuple(forms[1:]),
                    hints=_hints(answer),
                    checker=lambda typed, value=side: accepts(value, typed),
                )
            )
        return activities


def _answer_parts(value):
    """The readable forms of one side, the main one first.

    The book writes alternatives with commas, optional parts in brackets and
either/or with a slash. The list is only for display — the solution panel
and the accepted answers — because the comparison itself lives in `accepts`.
    """
    parts: list[str] = []

    def add(form):
        form = " ".join(str(form or "").split())
        if form and form not in parts:
            parts.append(form)

    for gloss in glosses(value) or (str(value or ""),):
        # The book's notation folds away: "CEO (Chief Executive Officer)" is
        # asked and solved as "CEO", and "to employ sb" as "to employ".
        add(_PLACEHOLDERS.sub(" ", _BRACKETS.sub(" ", gloss)))
        add(gloss)
        for content in _BRACKET_CONTENT.findall(gloss):
            add(content)
    return parts


def _hints(answer):
    """Two hints that describe the answer without ever spelling it out."""
    terms = [part for part in str(answer).split() if part]
    first = terms[0][0] if terms else "?"
    return (
        tr(
            "The answer has {count} word(s) and starts with “{letter}”.",
            count=len(terms),
            letter=first,
        ),
        tr("The answer is {count} character(s) long.", count=len(answer.strip())),
    )


class VocabPractice:
    """The word list behind the statement practice page.

    The page asks this object for a round and reports every first attempt back
to it, exactly as it does with the statement repository. A word is not a
unit, so it is never starred and leaves no attempt row: the round only feeds
the session counters, like every other practice round.
    """

    # A word has no unit row, so the page hides its save button.
    saves_units = False

    def __init__(self, repository):
        self.repository = repository

    def build_round(self, unit=None, rng=None):
        return self.repository.build_round(unit, rng)

    def record(self, unit_id, statement_id, user_answer, is_correct, time_taken=None):
        return None

    def is_unit_saved(self, unit_id):
        return False

    def set_saved_unit(self, unit_id, saved=True):
        return None
