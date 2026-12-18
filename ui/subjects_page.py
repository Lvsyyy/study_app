from PySide6.QtCore import Signal
from PySide6.QtWidgets import QGridLayout, QVBoxLayout, QWidget

from core.formatting import format_percent
from core.i18n import subject_name, tr
from ui.widgets import (
    action_button,
    card,
    clear_layout,
    muted_label,
    progress_bar,
    section_title,
    title_label,
)

COLUMNS = 3


class SubjectsPage(QWidget):
    subject_requested = Signal(str)

    def __init__(self, statistics):
        super().__init__()
        self.statistics = statistics
        self._signature = None
        root = QVBoxLayout(self)
        root.setContentsMargins(34, 30, 34, 30)
        root.setSpacing(18)
        root.addWidget(title_label("Subjects"))
        root.addWidget(muted_label("Pick a subject to practise"))
        self.grid = QGridLayout()
        self.grid.setSpacing(14)
        root.addLayout(self.grid)
        root.addStretch()
        self.refresh()

    def showEvent(self, event):
        super().showEvent(event)
        self.refresh()

    def refresh(self):
        subjects = [
            subject
            for subject in self.statistics.subject_stats()
            if subject["name"] == "Math"
            or subject["units"]
            or subject["vocab"]
            or subject["infos"]
            or subject["questions"]
        ]
        signature = tuple(
            (
                subject["name"],
                subject["units"],
                subject["attempts"],
                subject["correct"],
                subject["vocab"] if "vocab" in subject.keys() else 0,
                subject["infos"] if "infos" in subject.keys() else 0,
            )
            for subject in subjects
        )
        if signature == self._signature:
            return
        self._signature = signature

        clear_layout(self.grid)
        for index, subject in enumerate(subjects):
            self.grid.addWidget(
                self._subject_card(subject), index // COLUMNS, index % COLUMNS
            )

    def _subject_card(self, subject):
        """One subject card; the grid decides where it sits."""
        frame, box = card()
        box.addWidget(section_title(subject_name(subject["name"])))
        attempts, correct = subject["attempts"], subject["correct"]
        accuracy = 100.0 * correct / attempts if attempts else None
        words = subject["vocab"] if "vocab" in subject.keys() else 0
        sections = subject["infos"] if "infos" in subject.keys() else 0
        reference_only = (
            sections > 0
            and not subject["units"]
            and not words
            and subject["name"] != "Math"
        )
        if subject["name"] == "Math":
            summary = tr("Random questions generated as you practise")
        elif words and not subject["units"]:
            summary = tr(
                "{words} word(s)  ·  {attempts} attempt(s)",
                words=words,
                attempts=attempts,
            )
        elif reference_only:
            summary = tr(
                "{count} section(s)  ·  {attempts} attempt(s)",
                count=sections,
                attempts=attempts,
            )
        else:
            summary = tr(
                "{units} unit(s)  ·  {attempts} attempt(s)",
                units=subject["units"],
                attempts=attempts,
            )
        box.addWidget(muted_label(summary))
        box.addWidget(
            muted_label(
                tr("Accuracy: {percent}", percent=format_percent(accuracy))
            )
        )
        box.addWidget(progress_bar(accuracy or 0))
        button = action_button("Open" if reference_only else "Practice", primary=True)
        button.setEnabled(
            subject["units"] > 0 or words > 0 or sections > 0 or subject["name"] == "Math"
        )
        button.clicked.connect(
            lambda _=False, n=subject["name"]: self.subject_requested.emit(n)
        )
        box.addWidget(button)
        return frame
