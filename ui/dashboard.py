import calendar
from datetime import date, datetime

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtWidgets import (
    QDialog,
    QDialogButtonBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from core.formatting import format_duration, format_percent
from core.i18n import month_name, subject_name, tr, weekday_long, weekday_short
from core.practice_batches import exam_subject_code
from core.theme_manager import ThemeManager
from ui.widgets import card, clear_layout, muted_label, section_title, stat_card, title_label


def _parse_time(value):
    return datetime.fromisoformat(value).astimezone()


def _time_range(entry):
    """Start and optional end of a WebUntis entry in local time."""
    start = _parse_time(entry["start"])
    end = _parse_time(entry["end"]) if entry.get("end") else None
    return start, end


def _day_title(day):
    return tr(
        "{weekday}, {day} {month} {year}",
        weekday=weekday_long(day.weekday()),
        day=day.day,
        month=month_name(day.month),
        year=day.year,
    )


class Dashboard(QWidget):
    study_exam_requested = Signal(str)

    def __init__(self, statistics, attempts, theme_name="Rose Pine"):
        super().__init__()
        self.statistics = statistics
        self.attempts = attempts
        self.theme_name = theme_name
        self.month_offset = 0
        self.exams = []
        self.exam_error = ""
        self.timetable = []
        self.timetable_error = ""
        # Each section remembers what it last drew, so a refresh only rebuilds
        # the cards whose data or colors really changed.
        self._signatures = {}
        self._exam_cards = []
        self._exam_labels = []
        self._exam_label_widths = ()
        self._subject_heights = {}
        outer_layout = QVBoxLayout(self)
        outer_layout.setContentsMargins(0, 0, 0, 0)
        self.page_scroll = QScrollArea()
        self.page_scroll.setWidgetResizable(True)
        self.page_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.page_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.page_scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.page_content = QWidget()
        self.root = QVBoxLayout(self.page_content)
        self.root.setContentsMargins(30, 26, 30, 26)
        self.root.setSpacing(18)
        self.root.setSizeConstraint(QVBoxLayout.SizeConstraint.SetMinimumSize)
        self.page_scroll.setWidget(self.page_content)
        outer_layout.addWidget(self.page_scroll)
        self._build()
        self.refresh()

    def _build(self):
        titles = QVBoxLayout()
        titles.addWidget(title_label("Dashboard"))
        titles.addWidget(muted_label("Your learning overview"))
        self.root.addLayout(titles)

        self.stat_numbers = {}
        self.stat_details = {}
        stats = QHBoxLayout()
        definitions = (
            ("streak", "Day streak", "Consecutive study days"),
            ("correct", "Correct", "Correct answers"),
            ("wrong", "Wrong", "Incorrect answers"),
            ("total", "Total questions", "All recorded attempts"),
            ("time", "Study time", "Active time in the app"),
        )
        for key, name, detail in definitions:
            frame, number, detail_label = stat_card(name, detail)
            self.stat_numbers[key] = number
            self.stat_details[key] = detail_label
            stats.addWidget(frame)
        self.root.addLayout(stats)
        self._build_exams()

        row = QHBoxLayout()
        row.setSpacing(18)
        weak_frame, weak_layout = card()
        weak_layout.addWidget(section_title("Weak points"))
        weak_layout.addWidget(muted_label("Topics with the lowest recorded accuracy"))
        self.weak_rows = QVBoxLayout()
        weak_layout.addLayout(self.weak_rows)
        weak_layout.addStretch()
        weak_frame.setMinimumHeight(300)
        weak_frame.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum
        )
        row.addWidget(weak_frame, 1)

        activity_frame, activity_layout = card()
        top = QHBoxLayout()
        top.addWidget(section_title("Study activity"))
        top.addStretch()
        self.month_label = QLabel()
        self.month_label.setMinimumWidth(110)
        self.month_label.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        top.addWidget(self.month_label)
        previous = QPushButton("‹")
        next_button = QPushButton("›")
        previous.setFixedWidth(32)
        next_button.setFixedWidth(32)
        previous.clicked.connect(lambda: self.shift_month(-1))
        next_button.clicked.connect(lambda: self.shift_month(1))
        top.addWidget(previous)
        top.addWidget(next_button)
        activity_layout.addLayout(top)
        activity_layout.addWidget(muted_label("Each cell is one day. Brighter means more study."))
        self.heat_grid = QVBoxLayout()
        self.heat_grid.setContentsMargins(0, 2, 0, 2)
        self.heat_grid.setSpacing(8)
        activity_layout.addLayout(self.heat_grid)
        self.legend = QHBoxLayout()
        activity_layout.addLayout(self.legend)
        activity_frame.setMinimumHeight(360)
        activity_frame.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum
        )
        row.addWidget(activity_frame, 1)
        row.setSizeConstraint(QHBoxLayout.SizeConstraint.SetMinimumSize)
        self.root.addLayout(row)
        self._build_timetable()

    def _build_exams(self):
        heading = QHBoxLayout()
        heading.addWidget(section_title("Upcoming Exams"))
        heading.addStretch()
        self.exam_count = muted_label("Loading…")
        heading.addWidget(self.exam_count)
        self.root.addLayout(heading)

        self.exam_scroll = QScrollArea()
        self.exam_scroll.setWidgetResizable(True)
        self.exam_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.exam_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.exam_scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.exam_container = QWidget()
        self.exam_container.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding
        )
        self.exam_row = QHBoxLayout(self.exam_container)
        self.exam_row.setContentsMargins(0, 0, 8, 0)
        self.exam_row.setSpacing(10)
        self.exam_row.setSizeConstraint(QHBoxLayout.SizeConstraint.SetMinimumSize)
        self.exam_scroll.setWidget(self.exam_container)
        self.exam_scroll.setFixedHeight(132)
        self.root.addWidget(self.exam_scroll)

    def _build_timetable(self):
        heading = QHBoxLayout()
        heading.addWidget(section_title("School schedule"))
        heading.addStretch()
        self.timetable_count = muted_label("Loading…")
        heading.addWidget(self.timetable_count)
        self.root.addLayout(heading)
        self.timetable_scroll = QScrollArea()
        self.timetable_scroll.setWidgetResizable(True)
        self.timetable_scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.timetable_container = QWidget()
        self.timetable_layout = QVBoxLayout(self.timetable_container)
        self.timetable_layout.setContentsMargins(0, 0, 8, 0)
        self.timetable_layout.setSpacing(8)
        self.timetable_scroll.setWidget(self.timetable_container)
        self.timetable_scroll.setMinimumHeight(180)
        self.timetable_scroll.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding
        )
        self.root.addWidget(self.timetable_scroll, 1)

    def set_timetable(self, entries, error=""):
        self.timetable = entries
        self.timetable_error = error
        self._signatures.pop("timetable", None)
        self._render_timetable()

    def set_exams(self, exams, error=""):
        self.exams = exams
        self.exam_error = error
        self._signatures.pop("exams", None)
        self._render_exams()

    def _render_exams(self):
        signature = (
            self.theme_name,
            self.exam_error,
            tuple(
                (
                    exam["id"],
                    exam.get("is_new"),
                    exam.get("subject", ""),
                    exam.get("subject_short", ""),
                    exam.get("start", ""),
                    exam.get("end", ""),
                    exam.get("description", ""),
                )
                for exam in self.exams
            ),
        )
        if self._signatures.get("exams") == signature:
            return
        self._signatures["exams"] = signature

        clear_layout(self.exam_row)
        self._exam_cards = []
        self._exam_labels = []
        self._exam_label_widths = ()
        if self.exam_error:
            self.exam_count.setText(tr("Unavailable"))
            self.exam_row.addWidget(
                muted_label(tr("Could not load exams: {error}", error=self.exam_error))
            )
            return
        self.exam_count.setText(str(len(self.exams)))
        if not self.exams:
            self.exam_row.addWidget(muted_label("No upcoming exams found."))
            return

        today = date.today()
        palette = ThemeManager.palette(self.theme_name)
        exam_cards = [self._exam_card(exam, today, palette) for exam in self.exams]
        for exam_card, _subject_label in exam_cards:
            self.exam_row.addWidget(exam_card, 1)
        self._exam_cards = [exam_card for exam_card, _ in exam_cards]
        self._exam_labels = [label for _, label in exam_cards]
        self._fit_exam_cards()
        # The first pass runs before the row has widths; measure once more
        # after Qt has laid the cards out.
        QTimer.singleShot(0, self._refit_exams)

    def _fit_exam_cards(self):
        """Give every exam card the height its wrapped subject needs.

        The subject label is measured at the width the card really gets, not
        at a guessed width. Cards share the tallest height so their bottoms
        stay aligned, and the strip grows only as far as that height needs.
        """
        cards = self._exam_cards
        if not cards:
            return
        width = self.exam_scroll.viewport().width()
        if width <= 0:
            width = max(self.width() - 60, 0)
        if width <= 0:
            return

        margins = self.exam_row.contentsMargins()
        spacing = self.exam_row.spacing()
        available = width - margins.left() - margins.right()
        available -= spacing * (len(cards) - 1)
        card_width = max(230, available // len(cards))
        labels = []
        for card, label in zip(cards, self._exam_labels):
            # Prefer the width Qt really gave the label; the computed width is
            # only a fallback for the first pass, before layout has run.
            label_width = label.width() if label.width() > 0 else max(40, card_width - 24)
            label.setFixedHeight(self._subject_height(label, label_width))
            labels.append(label)
        self._exam_label_widths = tuple(label.width() for label in labels)

        tallest = max(
            max(card.layout().sizeHint().height(), card.layout().minimumSize().height())
            for card in cards
        ) + 6
        for card in cards:
            card.setFixedHeight(tallest)
        scrollbar = self.exam_scroll.horizontalScrollBar().sizeHint().height()
        self.exam_scroll.setFixedHeight(tallest + scrollbar + 8)

    def _subject_height(self, label, width):
        """Height of one wrapped subject label, cached by text, width and font."""
        key = (label.text(), width, label.font().toString())
        cached = self._subject_heights.get(key)
        if cached is not None:
            return cached
        height = label.heightForWidth(width)
        if height <= 0:
            height = label.sizeHint().height()
        self._subject_heights[key] = height
        return height

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if self._exam_cards:
            QTimer.singleShot(0, self._refit_exams)

    def _refit_exams(self):
        """Re-measure after layout or a resize, but only when widths changed."""
        if not self._exam_cards:
            return
        # A changed strip height can show or hide the scrollbar, which changes
        # the label width again; settle in a couple of passes, never forever.
        for _ in range(3):
            widths = tuple(label.width() for label in self._exam_labels)
            if widths == self._exam_label_widths:
                return
            self._fit_exam_cards()

    def _exam_card(self, exam, today, palette):
        """One clickable exam card; the caller aligns the heights."""
        start, end = _time_range(exam)
        days_left = (start.date() - today).days
        date_label = QLabel(start.strftime("%d.%m"))
        date_label.setStyleSheet(
            f"font-size: 19px; font-weight: 700; color: {palette['text']};"
        )
        weekday_label = muted_label(weekday_long(start.weekday()))
        countdown_text = (
            tr("Today") if days_left == 0
            else tr("In {days} days", days=days_left) if days_left > 0
            else tr("{days} days ago", days=abs(days_left))
        )
        countdown = QLabel(countdown_text)
        countdown.setStyleSheet(f"color: {palette['muted']};")
        subject = QLabel(subject_name(exam["subject"]))
        subject.setStyleSheet(f"color: {palette['text']}; font-weight: 600;")
        subject.setTextFormat(Qt.TextFormat.PlainText)
        subject.setWordWrap(True)
        subject.setMinimumWidth(0)
        subject.setSizePolicy(
            QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred
        )
        subject.ensurePolished()
        time_text = start.strftime("%H:%M")
        if end is not None:
            time_text += f"–{end:%H:%M}"
        time_label = muted_label(time_text)
        card_button = QPushButton()
        card_button.setCursor(Qt.CursorShape.PointingHandCursor)
        card_button.setMinimumWidth(230)
        card_button.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed
        )
        card_button.setStyleSheet(
            f"QPushButton {{ text-align: left; padding: 3px; color: {palette['text']}; "
            f"background: {palette['panel']}; border: 1px solid {palette['border']}; "
            "border-radius: 10px; } "
            f"QPushButton:hover {{ border: 1px solid {palette['accent']}; }}"
        )
        card_layout = QVBoxLayout(card_button)
        card_layout.setContentsMargins(12, 9, 12, 9)
        card_layout.setSpacing(4)
        card_layout.setSizeConstraint(QVBoxLayout.SizeConstraint.SetMinimumSize)
        top = QHBoxLayout()
        top.addWidget(date_label)
        top.addStretch()
        if exam.get("is_new"):
            new_label = QLabel(tr("NEW"))
            new_label.setStyleSheet(
                f"font-size: 10px; font-weight: 700; padding: 3px 6px; "
                f"border-radius: 5px; background: {palette['accent']}; color: {palette['bg']};"
            )
            top.addWidget(new_label)
        card_layout.addLayout(top)
        card_layout.addWidget(weekday_label)
        card_layout.addWidget(countdown)
        card_layout.addWidget(subject)
        card_layout.addWidget(time_label)
        card_button.clicked.connect(
            lambda _checked=False, item=exam: self._show_exam(item)
        )
        return card_button, subject


    def _render_timetable(self):
        signature = (
            self.theme_name,
            self.timetable_error,
            tuple(
                (
                    entry["id"],
                    entry.get("start", ""),
                    entry.get("end", ""),
                    entry.get("subject", ""),
                    entry.get("room", ""),
                    entry.get("teacher", ""),
                    entry.get("description", ""),
                    entry.get("type", ""),
                )
                for entry in self.timetable
            ),
        )
        if self._signatures.get("timetable") == signature:
            return
        self._signatures["timetable"] = signature

        clear_layout(self.timetable_layout)
        if self.timetable_error:
            self.timetable_count.setText(tr("Unavailable"))
            self.timetable_layout.addWidget(
                muted_label(
                    tr(
                        "Could not load school schedule: {error}",
                        error=self.timetable_error,
                    )
                )
            )
            return
        entries = sorted(self.timetable, key=lambda item: item["start"])
        self.timetable_count.setText(tr("{entries} entries", entries=len(entries)))
        if not entries:
            self.timetable_layout.addWidget(muted_label("No schedule entries found."))
            return
        palette = ThemeManager.palette(self.theme_name)
        grouped = {}
        for entry in entries:
            start = _parse_time(entry["start"])
            grouped.setdefault(start.date(), []).append((entry, start))
        for day, day_entries in grouped.items():
            day_title = QLabel(_day_title(day))
            day_title.setStyleSheet(
                f"font-weight: 700; color: {palette['text']}; padding: 8px 2px 2px;"
            )
            self.timetable_layout.addWidget(day_title)
            for entry, start in day_entries:
                self.timetable_layout.addWidget(
                    self._timetable_row(entry, start, palette)
                )
        self.timetable_layout.addStretch()

    def _timetable_row(self, entry, start, palette):
        """One lesson row: time on the left, subject and details on the right."""
        end_text = ""
        if entry.get("end"):
            end_text = _parse_time(entry["end"]).strftime("–%H:%M")
        time_label = QLabel(start.strftime("%H:%M") + end_text)
        time_label.setFixedWidth(112)
        time_label.setStyleSheet(f"color: {palette['accent']}; font-weight: 700;")
        raw_subject = entry.get("subject")
        subject_label = QLabel(
            subject_name(raw_subject) if raw_subject else tr("Unspecified")
        )
        subject_label.setStyleSheet(f"color: {palette['text']}; font-weight: 600;")
        details = [
            value
            for value in (entry.get("room"), entry.get("teacher"), entry.get("description"))
            if value
        ]
        detail_label = QLabel(" · ".join(details) if details else entry.get("type", ""))
        detail_label.setWordWrap(True)
        detail_label.setStyleSheet(f"color: {palette['muted']}; font-size: 11px;")
        text_layout = QVBoxLayout()
        text_layout.setSpacing(2)
        text_layout.addWidget(subject_label)
        text_layout.addWidget(detail_label)
        line = QHBoxLayout()
        line.setContentsMargins(10, 7, 10, 7)
        line.addWidget(time_label)
        line.addLayout(text_layout, 1)
        frame = QFrame()
        frame.setStyleSheet(
            f"QFrame {{ background: {palette['panel']}; "
            f"border: 1px solid {palette['border']}; border-radius: 8px; }}"
        )
        frame.setLayout(line)
        return frame

    def _show_exam(self, exam):
        start, end = _time_range(exam)
        details = [
            subject_name(exam["subject"]),
            _day_title(start.date()),
            start.strftime("%H:%M") + (f"–{end:%H:%M}" if end else ""),
        ]
        if exam.get("description"):
            details.append(exam["description"])
        dialog = QDialog(self)
        dialog.setWindowTitle(tr("Exam details"))
        layout = QVBoxLayout(dialog)
        layout.addWidget(QLabel("\n".join(details)))
        buttons = QDialogButtonBox()
        study_button = buttons.addButton(
            tr("Study for exam"), QDialogButtonBox.ButtonRole.ActionRole
        )
        close_button = buttons.addButton(QDialogButtonBox.StandardButton.Close)
        close_button.setText(tr("Close"))
        if exam_subject_code(exam.get("subject_short"), exam.get("subject")):
            study_button.clicked.connect(
                lambda: (dialog.accept(), self.study_exam_requested.emit(
                    exam["subject"]
                ))
            )
        else:
            study_button.setEnabled(False)
            study_button.setToolTip(tr("No statements for this subject yet."))
        close_button.clicked.connect(dialog.reject)
        layout.addWidget(buttons)
        dialog.exec()

    def showEvent(self, event):
        super().showEvent(event)
        self.refresh()

    def _render_all(self):
        self._render_legend()
        self._render_heatmap()
        self._render_exams()
        self._render_timetable()

    def apply_theme(self, name):
        self.theme_name = name
        self._signatures.clear()
        self._subject_heights.clear()
        self._render_all()

    def refresh(self):
        totals = self.attempts.totals()
        study = self.statistics.study_totals()
        streak = self.statistics.current_streak()
        self.stat_numbers["streak"].setText(
            tr("{streak} day", streak=streak) if streak == 1
            else tr("{streak} days", streak=streak)
        )
        for key in ("correct", "wrong", "total"):
            self.stat_numbers[key].setText(str(totals[key]))
        self.stat_numbers["time"].setText(format_duration(study["seconds"]))
        self.stat_details["correct"].setText(
            tr("{percent} accuracy", percent=format_percent(totals["accuracy"]))
            if totals["total"] else tr("No attempts yet")
        )
        average = totals["avg_time"]
        self.stat_details["total"].setText(
            tr("Avg {seconds:.1f}s per question", seconds=average)
            if average is not None else tr("All recorded attempts")
        )
        weak_points = self.attempts.weak_points()
        weak_signature = tuple(
            (item["subject_name"], item["topic_name"], item["accuracy"])
            for item in weak_points
        )
        if self._signatures.get("weak") != weak_signature:
            self._signatures["weak"] = weak_signature
            clear_layout(self.weak_rows)
            if not weak_points:
                self.weak_rows.addWidget(muted_label("Not enough attempt data yet."))
            else:
                for item in weak_points:
                    line = QHBoxLayout()
                    line.addWidget(
                        QLabel(
                            f"{subject_name(item['subject_name'])} · {item['topic_name']}"
                        )
                    )
                    line.addStretch()
                    line.addWidget(
                        muted_label(
                            tr("{accuracy}% accuracy", accuracy=item["accuracy"])
                        )
                    )
                    self.weak_rows.addLayout(line)

        # Each render method skips its own widgets when its data is unchanged.
        self._render_all()

    def shift_month(self, amount):
        self.month_offset += amount
        self._render_heatmap()

    def _render_legend(self):
        if self._signatures.get("legend") == self.theme_name:
            return
        self._signatures["legend"] = self.theme_name
        clear_layout(self.legend)
        self.legend.addWidget(muted_label("Less"))
        self.legend.addStretch()
        for color in ThemeManager.palette(self.theme_name)["heat"]:
            swatch = QLabel()
            swatch.setFixedSize(13, 13)
            swatch.setStyleSheet(f"background: {color}; border-radius: 3px;")
            self.legend.addWidget(swatch)
        self.legend.addWidget(muted_label("More"))

    def _render_heatmap(self):
        today = date.today()
        month_index = today.month - 1 + self.month_offset
        year = today.year + month_index // 12
        month = month_index % 12 + 1
        self.month_label.setText(f"{month_name(month)} {year}")
        rows = self.statistics.monthly_activity(year, month)
        signature = (
            self.theme_name,
            today,
            year,
            month,
            tuple((row["day"], row["duration"], row["questions"]) for row in rows),
        )
        if self._signatures.get("heatmap") == signature:
            return
        self._signatures["heatmap"] = signature
        clear_layout(self.heat_grid)
        palette = ThemeManager.palette(self.theme_name)
        activity = {date.fromisoformat(row["day"]): row for row in rows}

        def score(record):
            return max(record["duration"] or 0, (record["questions"] or 0) * 20)

        peak = max((score(record) for record in activity.values()), default=0)

        header = QHBoxLayout()
        header.setSpacing(5)
        for index in range(7):
            label = muted_label(weekday_short(index))
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            header.addWidget(label, 1)
        self.heat_grid.addLayout(header)

        weeks = calendar.Calendar(firstweekday=0).monthdatescalendar(year, month)
        for week in weeks:
            week_widget = QWidget()
            week_widget.setFixedHeight(22)
            week_layout = QHBoxLayout(week_widget)
            week_layout.setContentsMargins(0, 0, 0, 0)
            week_layout.setSpacing(5)
            for day in week:
                cell = QLabel()
                cell.setMinimumWidth(0)
                cell.setFixedHeight(22)
                cell.setSizePolicy(
                    QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed
                )
                if day.month == month:
                    record = activity.get(day)
                    value = score(record) if record else 0
                    level = (
                        0 if value == 0 or peak == 0
                        else min(4, max(1, round(value / peak * 4)))
                    )
                    edge = palette["accent"] if day == today else palette["border"]
                    cell.setStyleSheet(
                        f"background: {palette['heat'][level]}; "
                        f"border: 1px solid {edge}; border-radius: 4px;"
                    )
                    minutes = int((record["duration"] or 0) // 60) if record else 0
                    questions = int(record["questions"] or 0) if record else 0
                    cell.setToolTip(
                        tr(
                            "{weekday}, {day} {month} {year}",
                            weekday=weekday_long(day.weekday()),
                            day=day.day,
                            month=month_name(day.month),
                            year=day.year,
                        )
                        + "\n"
                        + tr("Study time: {minutes} min", minutes=minutes)
                        + "\n"
                        + tr("Questions: {questions}", questions=questions)
                    )
                else:
                    cell.setStyleSheet("background: transparent; border: none;")
                week_layout.addWidget(cell, 1)
            self.heat_grid.addWidget(week_widget)
