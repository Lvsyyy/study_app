"""Saved units (and the remaining exercise questions) as one review page."""
from PySide6.QtCore import Signal
from PySide6.QtWidgets import QHBoxLayout, QLabel, QScrollArea, QVBoxLayout, QWidget

from core.i18n import subject_name, tr
from ui.widgets import (
    action_button,
    card,
    clear_layout,
    muted_label,
    section_title,
    title_label,
)


class SavedPage(QWidget):
    unit_practice_requested = Signal(list)  # unit ids
    question_practice_requested = Signal(list)  # exercise question ids

    def __init__(self, statement_repository, question_repository):
        super().__init__()
        self.units = statement_repository
        self.questions = question_repository
        self._signature = None
        outer = QVBoxLayout(self)
        outer.setContentsMargins(34, 30, 34, 0)
        outer.setSpacing(14)
        header = QHBoxLayout()
        titles = QVBoxLayout()
        titles.addWidget(title_label("Saved units"))
        titles.addWidget(muted_label("Units you starred while practising"))
        header.addLayout(titles)
        header.addStretch()
        self.practice_all = action_button("Practice all saved", primary=True)
        self.practice_all.clicked.connect(self._practice_all)
        header.addWidget(self.practice_all)
        outer.addLayout(header)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        outer.addWidget(scroll, 1)
        content = QWidget()
        scroll.setWidget(content)
        self.list_layout = QVBoxLayout(content)
        self.list_layout.setContentsMargins(0, 0, 0, 20)
        self.list_layout.setSpacing(10)
        self.unit_ids = []
        self.question_ids = []
        self.refresh()

    def showEvent(self, event):
        super().showEvent(event)
        self.refresh()

    def refresh(self):
        units = self.units.list_saved_units()
        questions = self.questions.list_saved()
        self.unit_ids = [unit.id for unit in units]
        self.question_ids = [row["id"] for row in questions]
        self.practice_all.setEnabled(bool(units))
        self.practice_all.setVisible(bool(units))

        signature = (
            tuple(
                (
                    unit.id,
                    unit.topic,
                    unit.subtopic,
                    unit.name,
                    len(unit.statements),
                    tuple(statement.text for statement in unit.statements[:4]),
                )
                for unit in units
            ),
            tuple(
                (
                    row["id"],
                    row["subject_name"],
                    row["topic_name"],
                    row["question_text"],
                )
                for row in questions
            ),
        )
        if signature == self._signature:
            return
        self._signature = signature

        clear_layout(self.list_layout)
        if not units:
            frame, box = card()
            box.addWidget(
                muted_label(
                    "Nothing saved yet. Press “☆ Save” on an item to keep its unit here."
                )
            )
            self.list_layout.addWidget(frame)

        for unit in units:
            self.list_layout.addWidget(self._unit_card(unit))

        if questions:
            self.list_layout.addWidget(self._questions_card(questions))

        self.list_layout.addStretch()

    def _unit_card(self, unit):
        frame, box = card()
        box.addWidget(
            section_title(f"{unit.topic} · {unit.subtopic} · {unit.name}")
        )
        for statement in unit.statements[:4]:
            text = QLabel(statement.text)
            text.setWordWrap(True)
            box.addWidget(text)
        buttons = QHBoxLayout()
        practice = action_button("Practice")
        practice.clicked.connect(
            lambda _=False, ids=[unit.id]: self.unit_practice_requested.emit(ids)
        )
        remove = action_button("Remove")
        remove.clicked.connect(
            lambda _=False, unit_id=unit.id: self._remove_unit(unit_id)
        )
        buttons.addStretch()
        buttons.addWidget(practice)
        buttons.addWidget(remove)
        box.addLayout(buttons)
        return frame

    def _questions_card(self, questions):
        frame, box = card()
        box.addWidget(section_title(tr("Saved exercises")))
        box.addWidget(
            muted_label(tr("Code, flowcharts and calculations keep their own storage."))
        )
        practice = action_button("Practice all exercises")
        practice.clicked.connect(
            lambda _=False: self.question_practice_requested.emit(
                list(self.question_ids)
            )
        )
        box.addWidget(practice)
        for row in questions:
            text = QLabel(
                f"{subject_name(row['subject_name'])} · {row['topic_name']}\n{row['question_text']}"
            )
            text.setWordWrap(True)
            box.addWidget(text)
        return frame

    def _remove_unit(self, unit_id):
        self.units.set_saved_unit(unit_id, False)
        self.refresh()

    def _practice_all(self):
        if self.unit_ids:
            self.unit_practice_requested.emit(list(self.unit_ids))
