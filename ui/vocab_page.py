"""Vocabulary practice: one translation card at a time, both directions.

A card carries its direction, so the page only renders what the repository
built. Only the first attempt counts, exactly like the statement practice.
"""
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QHBoxLayout, QLabel, QLineEdit, QVBoxLayout, QWidget

from core.i18n import tr
from database.vocab_repository import TO_GERMAN, accepts, glosses
from ui.widgets import action_button, card, muted_label, set_state, title_label


class VocabPage(QWidget):
    back_requested = Signal()
    answered = Signal(bool)
    state_changed = Signal()

    def __init__(self, repository):
        super().__init__()
        self.repository = repository
        self.heading = ""
        self.cards = []
        self.index = 0
        self.card = None
        self._rebuild = None
        self._attempted = False
        self._solved = False
        self._finished = False
        self._round_correct = 0
        self._round_answered = 0

        root = QVBoxLayout(self)
        root.setContentsMargins(34, 30, 34, 30)
        root.setSpacing(18)

        header = QHBoxLayout()
        back = action_button("←  Back")
        back.clicked.connect(self.back_requested)
        header.addWidget(back)
        header.addStretch()
        self.subject_label = muted_label("")
        header.addWidget(self.subject_label)
        root.addLayout(header)

        root.addWidget(title_label("Vocabulary"))

        frame, box = card(padding=24)
        self.direction_label = muted_label("")
        box.addWidget(self.direction_label)
        self.prompt = QLabel()
        self.prompt.setProperty("role", "question")
        self.prompt.setWordWrap(True)
        self.prompt.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        box.addWidget(self.prompt)
        self.feedback = QLabel()
        self.feedback.setWordWrap(True)
        box.addWidget(self.feedback)
        self.solution = muted_label("")
        self.solution.setWordWrap(True)
        box.addWidget(self.solution)
        root.addWidget(frame)

        self.answer = QLineEdit()
        self.answer.setPlaceholderText(tr("Type the translation…"))
        self.answer.returnPressed.connect(self._primary_action)
        root.addWidget(self.answer)

        meta = QHBoxLayout()
        self.number_label = muted_label("")
        meta.addWidget(self.number_label)
        meta.addStretch()
        self.score_label = muted_label("")
        meta.addWidget(self.score_label)
        root.addLayout(meta)

        buttons = QHBoxLayout()
        self.reveal_button = action_button("Show answer")
        self.reveal_button.clicked.connect(self.reveal)
        self.primary_button = action_button("Check answer", primary=True)
        self.primary_button.clicked.connect(self._primary_action)
        buttons.addWidget(self.reveal_button)
        buttons.addStretch()
        buttons.addWidget(self.primary_button)
        root.addLayout(buttons)
        root.addStretch()

        self._show_empty(tr("Choose English to practise vocabulary."))

    # -- round ---------------------------------------------------------------

    def set_round(self, heading, cards, rebuild=None):
        self.heading = heading
        self._rebuild = rebuild
        self.cards = list(cards)
        self.index = 0
        self._round_correct = 0
        self._round_answered = 0
        self.subject_label.setText(heading)
        if self.cards:
            self._load_current()
        else:
            self._show_empty(tr("No vocabulary for {heading} yet.", heading=heading))

    def has_live_item(self) -> bool:
        return self.card is not None and not self._finished

    def resume_detail(self) -> str:
        if not self.has_live_item():
            return ""
        return tr("Card {number} of {total}", number=self.index + 1, total=len(self.cards))

    def _load_current(self):
        if self.index >= len(self.cards):
            self._show_finished()
            return
        self.card = self.cards[self.index]
        self._finished = False
        self._attempted = False
        self._solved = False
        self.answer.clear()
        self.answer.setEnabled(True)
        self.answer.setFocus()
        self.feedback.clear()
        set_state(self.feedback, None)
        self.solution.clear()
        self.reveal_button.setEnabled(True)
        self.primary_button.setText(tr("Check answer"))
        self._render_prompt()
        self.number_label.setText(
            tr("Card {number} of {total}", number=self.index + 1, total=len(self.cards))
        )
        self._render_score()
        self.state_changed.emit()

    def _render_prompt(self):
        card = self.card
        if card["direction"] == TO_GERMAN:
            self.direction_label.setText(tr("Translate into German"))
            self.prompt.setText(card["english"])
        else:
            self.direction_label.setText(tr("Translate into English"))
            self.prompt.setText(glosses(card["german"])[0])

    def _render_score(self):
        self.score_label.setText(
            tr(
                "{correct} of {answered} correct",
                correct=self._round_correct,
                answered=self._round_answered,
            )
        )

    def _pair(self):
        return f"{self.card['english']} – {self.card['german']}"

    def _show_empty(self, message):
        self.card = None
        self._finished = False
        self.subject_label.setText(self.heading)
        self.direction_label.clear()
        self.prompt.setText(message)
        self.feedback.clear()
        self.solution.clear()
        self.number_label.clear()
        self.score_label.clear()
        self.answer.clear()
        self.answer.setEnabled(False)
        self.reveal_button.setEnabled(False)
        self.primary_button.setText(tr("Check answer"))
        self.primary_button.setEnabled(False)
        self.state_changed.emit()

    def _show_finished(self):
        self._show_empty(tr("Round complete"))
        self.direction_label.setText(self.heading)
        self.feedback.setText(
            tr(
                "You answered {answered} card(s): {correct} correct.",
                answered=self._round_answered,
                correct=self._round_correct,
            )
        )
        self.primary_button.setEnabled(True)
        self.primary_button.setText(tr("Practice again"))
        self._finished = True
        self.state_changed.emit()

    # -- answers -------------------------------------------------------------

    def _is_correct(self, typed):
        card = self.card
        side = card["german"] if card["direction"] == TO_GERMAN else card["english"]
        return accepts(side, typed)

    def _primary_action(self):
        if self.card is None:
            if self._finished:
                cards = self._rebuild() if self._rebuild else self.cards
                self.set_round(self.heading, cards, self._rebuild)
            return
        if self._solved:
            self.next_card()
        else:
            self.check_answer()

    def _record_first_attempt(self, typed, correct):
        if self._attempted:
            return
        self._attempted = True
        self._round_answered += 1
        self._round_correct += int(correct)
        self.answered.emit(bool(correct))
        self._render_score()

    def check_answer(self):
        if self.card is None or self._solved:
            return
        typed = self.answer.text().strip()
        if not typed:
            self.feedback.setText(tr("Enter an answer first."))
            set_state(self.feedback, None)
            return

        correct = self._is_correct(typed)
        first = not self._attempted
        self._record_first_attempt(typed, correct)
        if correct:
            self._solved = True
            self.feedback.setText(tr("Correct ✓") if first else tr("Correct ✓ (first try counted)"))
            set_state(self.feedback, "good")
            self.solution.setText(self._pair())
            self.answer.setEnabled(False)
            self.primary_button.setText(tr("Next  →"))
        else:
            note = tr("Only your first attempt counts. ") if first else ""
            self.feedback.setText(
                tr("Incorrect. {note}Try again or show the answer.", note=note)
            )
            set_state(self.feedback, "bad")
            self.answer.selectAll()

    def reveal(self):
        if self.card is None or self._solved:
            return
        self._record_first_attempt(self.answer.text().strip(), False)
        self._solved = True
        self.solution.setText(self._pair())
        self.feedback.setText(tr("Correct solution shown below your answer."))
        set_state(self.feedback, "bad")
        self.answer.setEnabled(False)
        self.reveal_button.setEnabled(False)
        self.primary_button.setText(tr("Next  →"))

    def next_card(self):
        if self.card is None:
            return
        self.index += 1
        self._load_current()
