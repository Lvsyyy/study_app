"""Stores the word list and turns it into translation cards.

A card is one headword with its direction fixed, so the practice page never has
to know where a word came from. Answer matching lives here too: a card is
correct when the learner types any of the stored glosses, which is what the
comma-separated translations in the book already are.
"""
from __future__ import annotations

import random
import re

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
        sql = """SELECT v.unit AS unit,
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
        """A shuffled round with the direction decided per card."""
        rng = rng or random.Random()
        rows = [dict(row) for row in self.entries(unit)]
        rng.shuffle(rows)
        cards = []
        for row in rows:
            cards.append(
                {
                    "unit": row["unit"],
                    "page": row["book_page"],
                    "english": row["english"],
                    "german": row["german"],
                    "direction": TO_GERMAN if rng.random() < 0.5 else TO_ENGLISH,
                }
            )
        return cards
