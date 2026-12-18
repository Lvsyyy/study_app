from PySide6.QtWidgets import QHBoxLayout, QLabel, QScrollArea, QVBoxLayout, QWidget

from core.formatting import format_duration, format_percent
from core.i18n import subject_name, tr
from ui.widgets import (
    card,
    clear_layout,
    muted_label,
    progress_bar,
    section_title,
    stat_card,
    title_label,
)


class StatisticsPage(QWidget):
    def __init__(self, statistics, attempts):
        super().__init__()
        self.statistics = statistics
        self.attempts = attempts
        self._rows_signature = None
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        outer.addWidget(scroll)
        content = QWidget()
        scroll.setWidget(content)
        root = QVBoxLayout(content)
        root.setContentsMargins(34, 30, 34, 30)
        root.setSpacing(18)

        root.addWidget(title_label("Statistics"))
        root.addWidget(muted_label("Calculated from your answers and study sessions"))

        self.numbers = {}
        row = QHBoxLayout()
        for key, name, detail in (
            ("accuracy", "Accuracy", "Correct / all attempts"),
            ("time", "Study time", "Total active time"),
            ("avg", "Avg. per question", "Time to answer"),
            ("sessions", "Sessions", "Times you studied"),
            ("longest", "Longest streak", "Consecutive days"),
        ):
            frame, number, _ = stat_card(name, detail)
            self.numbers[key] = number
            row.addWidget(frame)
        root.addLayout(row)

        subjects, subjects_box = card()
        subjects_box.addWidget(section_title("Accuracy by subject"))
        self.subject_rows = QVBoxLayout()
        subjects_box.addLayout(self.subject_rows)
        root.addWidget(subjects)

        weak, weak_box = card()
        weak_box.addWidget(section_title("Weakest topics"))
        self.weak_rows = QVBoxLayout()
        weak_box.addLayout(self.weak_rows)
        root.addWidget(weak)
        root.addStretch()
        self.refresh()

    def showEvent(self, event):
        super().showEvent(event)
        self.refresh()

    def refresh(self):
        totals = self.attempts.totals()
        study = self.statistics.study_totals()
        self.numbers["accuracy"].setText(format_percent(totals["accuracy"]))
        self.numbers["time"].setText(format_duration(study["seconds"]))
        avg = totals["avg_time"]
        self.numbers["avg"].setText(f"{avg:.1f}s" if avg is not None else "–")
        self.numbers["sessions"].setText(str(study["sessions"]))
        self.numbers["longest"].setText(
            tr("{days} d", days=self.statistics.longest_streak())
        )

        rows = [s for s in self.statistics.subject_stats() if s["attempts"] > 0]
        weak = self.attempts.weak_points(limit=8)
        signature = (
            tuple((s["name"], s["attempts"], s["correct"]) for s in rows),
            tuple(
                (w["subject_name"], w["topic_name"], w["accuracy"], w["attempts"])
                for w in weak
            ),
        )
        if signature == self._rows_signature:
            return
        self._rows_signature = signature

        clear_layout(self.subject_rows)
        if not rows:
            self.subject_rows.addWidget(muted_label("No attempts recorded yet."))
        for subject in rows:
            self.subject_rows.addLayout(self._subject_row(subject))

        clear_layout(self.weak_rows)
        if not weak:
            self.weak_rows.addWidget(
                muted_label("Not enough attempt data yet (needs 2+ per topic).")
            )
        for item in weak:
            self.weak_rows.addLayout(self._weak_row(item))

    @staticmethod
    def _subject_row(subject):
        accuracy = 100.0 * subject["correct"] / subject["attempts"]
        line = QHBoxLayout()
        name = QLabel(subject_name(subject["name"]))
        name.setMinimumWidth(80)
        line.addWidget(name)
        line.addWidget(progress_bar(accuracy), 1)
        attempts = subject["attempts"]
        key = (
            "{percent}  ({attempts} attempt)"
            if attempts == 1
            else "{percent}  ({attempts} attempts)"
        )
        detail = muted_label(
            tr(
                key,
                percent=format_percent(accuracy),
                attempts=attempts,
            )
        )
        detail.setMinimumWidth(130)
        line.addWidget(detail)
        return line

    @staticmethod
    def _weak_row(item):
        line = QHBoxLayout()
        line.addWidget(
            QLabel(
                f"{subject_name(item['subject_name'])} · {item['topic_name']}"
            )
        )
        line.addStretch()
        attempts = item["attempts"]
        key = (
            "{accuracy}%  ({attempts} attempt)"
            if attempts == 1
            else "{accuracy}%  ({attempts} attempts)"
        )
        line.addWidget(
            muted_label(
                tr(
                    key,
                    accuracy=item["accuracy"],
                    attempts=attempts,
                )
            )
        )
        return line
