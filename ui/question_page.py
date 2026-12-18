import random
import time

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPlainTextEdit,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from core.answer_checker import is_correct
from core.i18n import subject_name, tr
from core.paths import resolve_question_image_path
from ui.interactive_questions import InteractiveQuestion
from ui.pap_editor import PapEditor
from ui.question_content import (
    INTERACTIVE,
    PAP,
    TABLE,
    TEXT,
    format_solution_text,
    has_tables,
    parse_answer,
    question_mode,
)
from ui.question_forms import SolutionPanel, TableAnswer
from ui.widgets import action_button, card, muted_label, set_state, title_label


class QuestionPage(QWidget):
    back_requested = Signal()
    answered = Signal(bool)
    # Emitted whenever the visible question changes, so a "Continue"
    # affordance elsewhere can tell whether a round is still open.
    state_changed = Signal()

    def __init__(self, question_repository, attempt_repository):
        super().__init__()
        self.questions = question_repository
        self.attempts = attempt_repository
        self.heading = "Practice"
        self.queue = []
        self.index = 0
        self.current = None
        self.mode = TEXT
        self._started = time.monotonic()
        self._attempted = False
        self._solved = False
        self._revealed = False
        self._finished = False
        self._rebuild = None
        self._generator = None
        self._round_correct = 0
        self._round_answered = 0

        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QScrollArea.Shape.NoFrame)
        outer.addWidget(self.scroll_area)
        content = QWidget()
        self.root = QVBoxLayout(content)
        self.root.setContentsMargins(34, 30, 34, 30)
        self.root.setSpacing(18)
        self.scroll_area.setWidget(content)
        self._build()

    # -- construction ------------------------------------------------------

    def _build(self):
        header = QHBoxLayout()
        back = action_button("←  Back")
        back.clicked.connect(self.back_requested)
        header.addWidget(back)
        header.addStretch()
        self.subject_label = muted_label("")
        header.addWidget(self.subject_label)
        self.root.addLayout(header)

        self.title = title_label("Practice")
        self.root.addWidget(self.title)
        self.topic = muted_label("")
        self.root.addWidget(self.topic)

        frame, box = card(padding=24)
        prompt_row = QHBoxLayout()
        prompt_row.setSpacing(20)
        self.question_text = QLabel()
        self.question_text.setProperty("role", "question")
        self.question_text.setWordWrap(True)
        prompt_row.addWidget(self.question_text, 1)
        self.equation_label = QLabel()
        self.equation_label.setObjectName("EquationChip")
        self.equation_label.setTextFormat(Qt.TextFormat.RichText)
        self.equation_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.equation_label.hide()
        prompt_row.addWidget(self.equation_label, 0)
        box.addLayout(prompt_row)

        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image_label.setMaximumHeight(300)
        box.addWidget(self.image_label)
        self.feedback = QLabel()
        self.feedback.setWordWrap(True)
        box.addWidget(self.feedback)
        self.root.addWidget(frame)

        self.answer = QLineEdit()
        self.answer.setPlaceholderText(tr("Type your answer…"))
        self.answer.returnPressed.connect(self._primary_action)
        self.root.addWidget(self.answer)

        self.calculation_answer = QPlainTextEdit()
        self.calculation_answer.setPlaceholderText(tr("Complete the calculation…"))
        self.calculation_answer.setMinimumHeight(150)
        self.calculation_answer.setMaximumHeight(230)
        self.calculation_answer.hide()
        self.root.addWidget(self.calculation_answer)

        self.table_answer = TableAnswer()
        self.table_answer.changed.connect(self._answer_changed)
        self.root.addWidget(self.table_answer)

        self.interactive_question = InteractiveQuestion()
        self.interactive_question.hide()
        self.root.addWidget(self.interactive_question)

        self.pap_editor = PapEditor()
        self.pap_editor.hide()
        self.root.addWidget(self.pap_editor)

        self.solution_panel = SolutionPanel()
        self.root.addWidget(self.solution_panel)

        meta = QHBoxLayout()
        self.number_label = muted_label("")
        meta.addWidget(self.number_label)
        meta.addStretch()
        self.accuracy_label = muted_label("")
        meta.addWidget(self.accuracy_label)
        self.root.addLayout(meta)

        buttons = QHBoxLayout()
        self.skip_button = action_button("Skip")
        self.reset_button = action_button("Reset")
        self.reveal_button = action_button("Show answer")
        self.save_button = action_button("☆  Save")
        self.primary_button = action_button("Check answer", primary=True)
        self.reset_button.hide()
        self.skip_button.clicked.connect(self.next_question)
        self.reset_button.clicked.connect(self.reset_answer)
        self.reveal_button.clicked.connect(self.reveal_answer)
        self.save_button.clicked.connect(self.toggle_saved)
        self.primary_button.clicked.connect(self._primary_action)
        for button in (
            self.skip_button,
            self.save_button,
            self.reset_button,
            self.reveal_button,
        ):
            buttons.addWidget(button)
        buttons.addStretch()
        buttons.addWidget(self.primary_button)
        self.root.addLayout(buttons)
        self.root.addStretch()
        self._show_empty(tr("Choose a subject from the sidebar to start practising."))

    def apply_theme(self, theme):
        self.interactive_question.apply_theme(theme)

    def has_live_item(self) -> bool:
        """True while a round is open and has a question on screen."""
        return self.current is not None and not self._finished

    def resume_detail(self) -> str:
        """Where the round stands, for the resume button."""
        if not self.has_live_item():
            return ""
        if self._generator is not None:
            return tr("Question {number}", number=self.index + 1)
        return tr(
            "Question {number} of {total}",
            number=self.index + 1,
            total=len(self.queue),
        )

    # -- rounds ------------------------------------------------------------

    def set_generator(self, heading, generator):
        self.heading = heading
        self._rebuild = None
        self._generator = generator
        self.subject_label.setText(heading)
        self.queue = []
        self.index = 0
        self._round_correct = 0
        self._round_answered = 0
        self._load_current()

    def set_queue(self, heading, ids, rebuild=None):
        self._generator = None
        self.heading = heading
        self._rebuild = rebuild
        self.subject_label.setText(heading)
        # Queues rebuilt from SQL already come back in a random order; only the
        # fixed id lists (saved questions, practice again) need shuffling here.
        self.queue = list(dict.fromkeys(ids))
        if rebuild is None:
            random.shuffle(self.queue)
        self.index = 0
        self._round_correct = 0
        self._round_answered = 0
        if self.queue:
            self._load_current()
        else:
            self._show_empty(tr("No questions for {heading} yet.", heading=heading))

    def _load_current(self):
        if self._generator is not None and self.index >= len(self.queue):
            self.queue.append(self._generator())

        question = None
        while self.index < len(self.queue) and question is None:
            question = self.questions.get_question(self.queue[self.index])
            if question is None:
                self.index += 1
        if question is None:
            self._show_finished()
            return

        self.current = question
        self._finished = False
        self._attempted = False
        self._solved = False
        self._revealed = False
        self._started = time.monotonic()
        self._controls_enabled(True)
        self.skip_button.show()
        self.reveal_button.show()
        self.save_button.show()
        self.primary_button.setEnabled(True)
        self.primary_button.setText(tr("Check answer"))
        self.feedback.clear()
        set_state(self.feedback, None)
        self._reset_answer_views()

        template = question["answer_template"] if "answer_template" in question.keys() else None
        data = parse_answer(question["answer"])
        question_type = question["question_type"] if "question_type" in question.keys() else "text"
        self.mode = question_mode(
            question_type,
            parse_answer(template) if template else None,
        )
        self._apply_view(question, question_type, template, data)
        self._update_progress(question)
        self._update_saved(question)
        self._load_image(question["question_image"])
        self.state_changed.emit()

    def _update_progress(self, question):
        difficulty = question["difficulty"]
        self.topic.setText(
            f"{subject_name(question['subject_name'])} / {question['topic_name']} · "
            f"{tr('difficulty')} {'●' * difficulty}{'○' * (5 - difficulty)}"
        )
        self.number_label.setText(
            tr("Question {number}", number=self.index + 1)
            if self._generator is not None
            else tr(
                "Question {number} of {total}",
                number=self.index + 1,
                total=len(self.queue),
            )
        )
        attempts = question["topic_attempts"]
        if attempts:
            key = (
                "Topic accuracy: {accuracy}% over {attempts} attempt"
                if attempts == 1
                else "Topic accuracy: {accuracy}% over {attempts} attempts"
            )
            self.accuracy_label.setText(
                tr(
                    key,
                    accuracy=question["topic_accuracy"],
                    attempts=attempts,
                )
            )
        else:
            self.accuracy_label.setText(tr("No attempts in this topic yet"))

    def _update_saved(self, question):
        self._set_saved_button(bool(question["is_saved"]))

    def _apply_view(self, question, question_type, template, data):
        """Show only the answer view that belongs to this question type."""
        self.question_text.setText(question["question_text"])
        self.question_text.show()
        self.equation_label.clear()
        self.equation_label.hide()
        self.reset_button.hide()
        self._hide_answer_views()

        if self.mode == PAP:
            try:
                self.pap_editor.load_config(data or {})
            except (AttributeError, TypeError, ValueError):
                self.pap_editor.reset()
            self.pap_editor.show()
            return

        if self.mode == INTERACTIVE:
            self.interactive_question.load(question_type, question["answer"])
            self.interactive_question.show()
            self.interactive_question.setEnabled(True)
            return

        if self.mode == TABLE:
            template_data = parse_answer(template)
            self.table_answer.show_data(template_data, data)
            self.table_answer.show()
            is_math = self.table_answer.is_math_workspace()
            self.reset_button.setVisible(is_math)
            if is_math and isinstance(template_data, dict):
                if template_data.get("prompt"):
                    self.question_text.setText(str(template_data["prompt"]))
                equation = template_data.get("equation")
                if equation:
                    self.equation_label.setText(str(equation))
                    self.equation_label.show()
            self.table_answer.focus_first()
            return

        if template:
            self.calculation_answer.setPlainText(template)
            self.calculation_answer.show()
            self.calculation_answer.setFocus()
        else:
            self.answer.clear()
            self.answer.show()
            self.answer.setFocus()

    def _hide_answer_views(self):
        self.answer.hide()
        self.calculation_answer.hide()
        self.table_answer.hide()
        self.interactive_question.hide()
        self.pap_editor.hide()

    def _reset_answer_views(self):
        self.solution_panel.reset()
        self.answer.clear()
        self.answer.hide()
        self.calculation_answer.clear()
        self.calculation_answer.hide()
        self.table_answer.clear()
        self.table_answer.hide()
        self.interactive_question.hide()
        self.interactive_question.set_answer_locked(False)
        self.pap_editor.hide()
        self.pap_editor.reset()
        self.equation_label.clear()
        self.equation_label.hide()
        self.reset_button.hide()

    def _controls_enabled(self, enabled):
        for widget in (
            self.answer,
            self.calculation_answer,
            self.table_answer,
            self.interactive_question,
            self.pap_editor,
            self.skip_button,
            self.reset_button,
            self.reveal_button,
            self.save_button,
        ):
            widget.setEnabled(enabled)

    def _lock_controls(self):
        """Freeze the answer controls after a correct answer or a reveal."""
        for widget in (
            self.answer,
            self.calculation_answer,
            self.table_answer,
        ):
            widget.setEnabled(False)
        self.interactive_question.set_answer_locked(True)
        self.pap_editor.set_editing_enabled(False)
        self.primary_button.setText(tr("Next  →"))

    def _show_empty(self, message, emit=True):
        self.current = None
        self._finished = False
        self.mode = TEXT
        self.topic.setText("")
        self.question_text.setText(message)
        self.question_text.show()
        self.image_label.clear()
        self.image_label.hide()
        self.feedback.clear()
        self.number_label.clear()
        self.accuracy_label.clear()
        self._reset_answer_views()
        self.answer.show()
        self._controls_enabled(False)
        self.skip_button.hide()
        self.reset_button.hide()
        self.reveal_button.hide()
        self.save_button.hide()
        self.primary_button.setEnabled(False)
        self.primary_button.setText(tr("Check answer"))
        if emit:
            self.state_changed.emit()

    def _show_finished(self):
        self._show_empty(tr("Round complete"), emit=False)
        self.topic.setText(self.heading)
        self.feedback.setText(
            tr(
                "You answered {answered} question(s): {correct} correct.",
                answered=self._round_answered,
                correct=self._round_correct,
            )
        )
        set_state(self.feedback, None)
        self.primary_button.setEnabled(True)
        self.primary_button.setText(tr("Practice again"))
        self._finished = True
        self.state_changed.emit()

    # -- answers -----------------------------------------------------------

    def _load_image(self, path):
        self.image_label.clear()
        image_path = resolve_question_image_path(path)
        if image_path is not None and image_path.is_file():
            pixmap = QPixmap(str(image_path))
            if not pixmap.isNull():
                self.image_label.setPixmap(
                    pixmap.scaled(
                        640, 280, Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation,
                    )
                )
                self.image_label.show()
                return
        if path:
            self.feedback.setText(tr("The question image could not be loaded."))
        self.image_label.hide()

    def _answer_data(self):
        return parse_answer(self.current["answer"]) if self.current is not None else None

    def _input_text(self):
        if self.mode == PAP:
            return self.pap_editor.get_answer()
        if self.mode == INTERACTIVE:
            return self.interactive_question.get_answer()
        if self.mode == TABLE:
            return self.table_answer.value()
        if not self.calculation_answer.isHidden():
            return self.calculation_answer.toPlainText()
        return self.answer.text()

    def _answer_is_correct(self, entered, alternatives):
        if self.mode == PAP:
            return self.pap_editor.is_correct(self.current["answer"])
        if self.mode == INTERACTIVE:
            return self.interactive_question.is_correct()
        return is_correct(entered, self.current["answer"], alternatives)

    def _primary_action(self):
        if self.current is None:
            if self._finished:
                if self._generator is not None:
                    self._restart_generator()
                else:
                    ids = self._rebuild() if self._rebuild else self.queue
                    self.set_queue(self.heading, ids, self._rebuild)
            return
        if self._solved:
            self.next_question()
        else:
            self.check_answer()

    def _restart_generator(self):
        self.queue = []
        self.index = 0
        self._round_correct = 0
        self._round_answered = 0
        self._load_current()

    def _record_first_attempt(self, text, correct):
        if self._attempted or self.current is None:
            return None
        self._attempted = True
        elapsed = time.monotonic() - self._started
        self.attempts.record(self.current["id"], text, correct, elapsed)
        self._round_answered += 1
        self._round_correct += int(correct)
        fresh = self.questions.get_question(self.current["id"])
        if fresh is not None:
            self._update_progress(fresh)
        self.answered.emit(bool(correct))
        return elapsed

    def _check_math_workspace(self):
        if not self.table_answer.has_input():
            self.feedback.setText(tr("Enter an answer first."))
            set_state(self.feedback, None)
            return
        entered = self._input_text().strip()
        correct, correct_count, total, empty = self.table_answer.grade()
        self._record_first_attempt(entered, correct)
        if correct:
            self._solved = True
            self._revealed = False
            self.feedback.setText(
                tr("All {count} cells are correct.", count=total)
            )
            set_state(self.feedback, "good")
            self.table_answer.lock()
            self.primary_button.setText(tr("Next  →"))
        else:
            message = tr(
                "{correct} of {total} cells are correct.",
                correct=correct_count,
                total=total,
            )
            if empty:
                message = (
                    f"{message} "
                    f"{tr('{count} cell(s) are still empty.', count=empty)}"
                )
            self.feedback.setText(message)
            set_state(self.feedback, "bad")

    def _answer_changed(self):
        if self.current is not None and not self._solved:
            self.feedback.clear()
            set_state(self.feedback, None)

    def check_answer(self):
        if self.current is None or self._solved:
            return
        if self.mode == TABLE and self.table_answer.is_math_workspace():
            self._check_math_workspace()
            return
        if self.mode == INTERACTIVE and not self.interactive_question.has_answer():
            self.feedback.setText(tr("Choose an answer first."))
            set_state(self.feedback, None)
            return
        entered = self._input_text().strip()
        if not entered:
            self.feedback.setText(tr("Enter an answer first."))
            set_state(self.feedback, None)
            return

        alternatives = self.questions.alternatives(self.current)
        correct = self._answer_is_correct(entered, alternatives)
        first = not self._attempted
        self._record_first_attempt(entered, correct)
        if correct:
            self._solved = True
            if self.mode == TEXT and self.answer.isVisible():
                canonical = str(self.current["answer"] or "")
                if canonical and not canonical.lstrip().startswith(("{", "[")):
                    self.answer.setText(canonical)
            self.feedback.setText(
                tr("Correct ✓ (first try counted)") if first
                else tr("Correct ✓ (retry — not counted)")
            )
            set_state(self.feedback, "good")
            self._lock_controls()
        else:
            note = tr("Only your first attempt counts. ") if first else ""
            self.feedback.setText(
                tr("Incorrect. {note}Try again or show the answer.", note=note)
            )
            set_state(self.feedback, "bad")
            if not self.calculation_answer.isHidden():
                self.calculation_answer.selectAll()
            else:
                self.answer.selectAll()

    def reveal_answer(self):
        if self.current is None or self._solved:
            return
        if self.mode == TABLE and self.table_answer.is_math_workspace():
            self._record_first_attempt(self._input_text(), False)
            self._solved = True
            self._revealed = True
            self.table_answer.reveal()
            self.table_answer.lock()
            self.primary_button.setText(tr("Next  →"))
            self.feedback.setText(
                tr("Solution filled in. Press Reset to try again.")
            )
            set_state(self.feedback, "info")
            return
        self._record_first_attempt(self._input_text(), False)
        self._solved = True
        data = self._answer_data()

        if self.mode == PAP:
            self.solution_panel.show_diagram(data or {})
        elif has_tables(data):
            # Calculation answers are shown as real tables instead of ASCII text.
            self.solution_panel.show_tables(data)
        else:
            kind = self.interactive_question.kind if self.mode == INTERACTIVE else None
            self.solution_panel.show_text(
                format_solution_text(self.current, data, self.mode, kind)
            )

        self.feedback.setText(tr("Correct solution shown below your answer."))
        set_state(self.feedback, "bad")
        self._lock_controls()

    def next_question(self):
        if self.current is None:
            return
        self.index += 1
        self._load_current()

    def reset_answer(self):
        if self.current is None:
            return
        if self.mode == TABLE and self.table_answer.is_math_workspace():
            self.table_answer.reset()
            self.table_answer.unlock()
            self._solved = False
            self._revealed = False
            self._controls_enabled(True)
            self.primary_button.setEnabled(True)
            self.primary_button.setText(tr("Check answer"))
            self.feedback.clear()
            set_state(self.feedback, None)

    def toggle_saved(self):
        if self.current is None:
            return
        saved = not self.questions.is_saved(self.current["id"])
        self.questions.set_saved(self.current["id"], saved)
        self._set_saved_button(saved)

    def _set_saved_button(self, saved):
        self.save_button.setText(tr("★  Saved") if saved else tr("☆  Save"))
