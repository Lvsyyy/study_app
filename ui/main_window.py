from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QHBoxLayout,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from core.i18n import subject_name, tr
from core.math_question_generator import (
    ELECTRO_MIX,
    ELECTRO_QUESTION_TYPES,
    ELECTRO_SUBJECT,
    ELECTRO_TOPIC,
    MathQuestionGenerator,
)
from core.practice_batches import batch_subtopics, exam_batch, exam_subject_code
from core.question_engine import build_round
from core.relaunch import relaunch
from core.session_tracker import SessionTracker
from core.settings_store import SettingsStore
from core.theme_manager import ThemeManager
from core.updater import UpdateChecker, prompt_install
from core.webuntis import WebUntisExamManager
from database.attempt_repository import AttemptRepository
from database.database import Database
from database.info_repository import InfoRepository
from database.question_repository import QuestionRepository
from database.session_repository import SessionRepository
from database.statement_repository import StatementRepository
from database.statistics_repository import StatisticsRepository
from database.vocab_repository import VocabPractice, VocabRepository
from ui.dashboard import Dashboard
from ui.info_page import InfoPage
from ui.math_menu_page import MathMenuPage
from ui.question_page import QuestionPage
from ui.saved_page import SavedPage
from ui.settings_dialog import SettingsDialog
from ui.sidebar import NAV_ITEMS, Sidebar
from ui.statement_page import StatementPage
from ui.statistics_page import StatisticsPage
from ui.subject_menu_page import SubjectMenuPage
from ui.subjects_page import SubjectsPage
from ui.subnetting_page import SubnettingPage

class MainWindow(QMainWindow):
    theme_changed = Signal(str)

    def __init__(self, app, settings: SettingsStore, db: Database | None = None):
        super().__init__()
        self.app = app
        self.settings = settings
        self.db = db or Database()
        self._owns_db = db is None

        self.question_repository = QuestionRepository(self.db)
        self.statement_repository = StatementRepository(self.db)
        self.vocab_repository = VocabRepository(self.db)
        self.vocab_practice = VocabPractice(self.vocab_repository)
        self.math_question_generator = MathQuestionGenerator(self.question_repository)
        self.attempt_repository = AttemptRepository(self.db)
        self.statistics_repository = StatisticsRepository(self.db)
        self.info_repository = InfoRepository(self.db)
        self.session = SessionTracker(SessionRepository(self.db), self)
        self._return_page = "Home"
        self._practice_return_page = "SubjectMenu"
        self._practice_return_subject = None
        self._active_subject = None
        self._update_prompted = set()
        self.update_worker = None
        self.updater = UpdateChecker(self)
        self.updater.update_available.connect(self._offer_update)

        self.setWindowTitle("Study App")
        self.resize(1380, 860)
        self.setMinimumSize(1050, 680)
        if settings.window_geometry:
            self.restoreGeometry(settings.window_geometry)

        central = QWidget()
        layout = QHBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        self.setCentralWidget(central)

        stats = {row["name"]: row for row in self.statistics_repository.subject_stats()}
        self.subject_names = [
            row["name"]
            for row in self.question_repository.list_subjects()
            if row["name"] == "Math"
            or any(
                stats.get(row["name"], {})[key]
                for key in ("units", "vocab", "infos", "questions")
                if key in stats.get(row["name"], {})
            )
        ]
        self.sidebar = Sidebar(
            self.subject_names, settings.icon_pack, self.show_page, self.open_settings
        )
        # The resume pill sits in its own top strip, above the page stack, so
        # it can never cover a Back button or toolbar control on any page.
        right = QWidget()
        right_layout = QVBoxLayout(right)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(0)
        self.continue_bar = QWidget()
        self.continue_bar.setFixedHeight(48)
        bar_layout = QHBoxLayout(self.continue_bar)
        bar_layout.setContentsMargins(26, 7, 26, 0)
        bar_layout.addStretch()
        self._practice_page = None
        self._practice_subject = None
        self.continue_button = QPushButton()
        self.continue_button.setProperty("primary", True)
        self.continue_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.continue_button.clicked.connect(self.resume_practice)
        bar_layout.addWidget(self.continue_button)
        self.continue_button.hide()
        self.continue_bar.hide()
        self.stack = QStackedWidget()
        right_layout.addWidget(self.continue_bar)
        right_layout.addWidget(self.stack, 1)
        layout.addWidget(self.sidebar)
        layout.addWidget(right, 1)

        self.dashboard = Dashboard(
            self.statistics_repository, self.attempt_repository, settings.theme
        )
        self.webuntis = WebUntisExamManager(self)
        self.webuntis.exams_updated.connect(self._set_exams)
        self.dashboard.study_exam_requested.connect(self.start_exam_practice)
        self.webuntis.timetable_updated.connect(self.dashboard.set_timetable)
        self.subjects_page = SubjectsPage(self.statistics_repository)
        self.statistics_page = StatisticsPage(
            self.statistics_repository, self.attempt_repository
        )
        self.saved_page = SavedPage(self.statement_repository, self.question_repository)
        self.info_page = InfoPage(self.info_repository, self.settings)
        self.question_page = QuestionPage(
            self.question_repository, self.attempt_repository
        )
        self.statement_page = StatementPage(self.statement_repository)
        self.math_menu_page = MathMenuPage()
        self.subject_menu_page = SubjectMenuPage()
        self.subnetting_page = SubnettingPage()
        self.pages = {
            "Home": self.dashboard,
            "Subjects": self.subjects_page,
            "Statistics": self.statistics_page,
            "Information": self.info_page,
            "Saved": self.saved_page,
            "Question": self.question_page,
            "StatementPractice": self.statement_page,
            "MathMenu": self.math_menu_page,
            "SubjectMenu": self.subject_menu_page,
            "Subnetting": self.subnetting_page,
        }
        for page in self.pages.values():
            self.stack.addWidget(page)

        self.subjects_page.subject_requested.connect(self.show_page)
        self.math_menu_page.back_requested.connect(lambda: self.show_page("Subjects"))
        self.math_menu_page.question_type_requested.connect(self.start_math_practice)
        self.subject_menu_page.generator_requested.connect(self.start_generator_practice)
        self.subject_menu_page.back_requested.connect(lambda: self.show_page("Subjects"))
        self.subject_menu_page.subtopic_requested.connect(self.start_subtopic_practice)
        self.subject_menu_page.topic_requested.connect(self.start_topic_practice)
        self.subject_menu_page.exercise_requested.connect(self.start_subject_practice)
        self.subject_menu_page.exam_practice_requested.connect(self.start_exam_practice)
        self.subject_menu_page.vocab_requested.connect(self.start_vocab_practice)
        self.subnetting_page.back_requested.connect(self._back_from_practice)
        self.saved_page.unit_practice_requested.connect(self.practice_saved_units)
        self.saved_page.question_practice_requested.connect(self.practice_saved_questions)
        self.question_page.back_requested.connect(self._back_from_practice)
        self.statement_page.back_requested.connect(self._back_from_practice)
        self.question_page.answered.connect(lambda _correct: self.session.record_question())
        self.statement_page.answered.connect(lambda _correct: self.session.record_question())
        self.question_page.state_changed.connect(self._update_continue)
        self.statement_page.state_changed.connect(self._update_continue)
        self.theme_changed.connect(self.dashboard.apply_theme)
        self.theme_changed.connect(self.question_page.apply_theme)
        self.theme_changed.connect(self.statement_page.apply_theme)
        self.theme_changed.connect(self.info_page.apply_theme)
        self.question_page.apply_theme(settings.theme)
        self.statement_page.apply_theme(settings.theme)

        self.session.start()
        self.show_page("Home")
        self.webuntis.check()
        self.updater.start()

    def show_page(self, name):
        if name in ("Math", "MathMenu"):
            self.show_math_menu()
        elif name == "SubjectMenu":
            self.stack.setCurrentWidget(self.subject_menu_page)
            self.sidebar.set_active(self._active_subject)
            self._update_continue()
        elif name in NAV_ITEMS:
            self._return_page = name
            self.stack.setCurrentWidget(self.pages[name])
            self.sidebar.set_active(name)
            self._refresh_page(name)
            self._update_continue()
        elif name in self.subject_names:
            self.show_subject_menu(name)
        else:
            self.show_page("Home")

    def resizeEvent(self, event):
        super().resizeEvent(event)

    def resume_practice(self):
        """Return to the practice page the user left, at the same item."""
        page = self._practice_page
        if page is None or not page.has_live_item():
            self._update_continue()
            return
        self.stack.setCurrentWidget(page)
        self.sidebar.set_active(self._practice_subject)
        self._update_continue()

    def _back_from_practice(self):
        """Return to the page the round started from, not the last sidebar tab."""
        target = self._practice_return_page
        if target == "SubjectMenu" and self._practice_return_subject:
            self.show_subject_menu(self._practice_return_subject)
        elif target == "MathMenu":
            self.show_math_menu()
        else:
            self.show_page(target)

    def _update_continue(self):
        """Show the resume pill on every page except the one it resumes."""
        page = self._practice_page
        if (
            page is None
            or not page.has_live_item()
            or self.stack.currentWidget() is page
        ):
            self.continue_button.hide()
            self.continue_bar.hide()
            return
        detail = page.resume_detail()
        self.continue_button.setText(
            tr("Continue · {detail}", detail=detail) if detail else tr("Continue")
        )
        self.continue_button.setToolTip(tr("Back to the question you were on"))
        self.continue_bar.show()
        self.continue_button.show()

    def _offer_update(self, commit):
        """Prompt once per new commit; "Later" silences that commit."""
        if commit in self._update_prompted:
            return
        if not prompt_install(self, commit):
            self._update_prompted.add(commit)

    def _refresh_page(self, name):
        if name == "Statistics":
            self.statistics_page.refresh()
        elif name == "Saved":
            self.saved_page.refresh()
        elif name == "Subjects":
            self.subjects_page.refresh()
        elif name == "Information":
            self.info_page.show_subjects()

    def show_math_menu(self):
        self._return_page = "Subjects"
        self.stack.setCurrentWidget(self.math_menu_page)
        self.sidebar.set_active("Math")
        self._update_continue()

    def _open_info_subject(self, subject):
        """Open one subject's reference chapter and keep it selected."""
        self.info_page.show_subjects()
        self.info_page.show_subject(subject)
        self.stack.setCurrentWidget(self.info_page)
        self.sidebar.set_active(subject)
        self._return_page = "Information"
        self._update_continue()

    def show_subject_menu(self, subject):
        self._return_page = "Subjects"
        tree = self.statement_repository.subject_tree(subject)
        exercises = self._exercises_for(subject)
        vocab_units = self._vocab_units_for(subject)
        generator = self._generator_for(subject)
        # A reference-only subject has no practice items, so its material
        # lives in the Information chapter instead of an empty menu.
        if (
            not (tree or exercises or vocab_units or generator)
            and self.info_repository.list_topics(subject)
        ):
            self._open_info_subject(subject)
            return
        self._active_subject = subject
        self.subject_menu_page.set_subject(
            subject,
            tree,
            exercises=exercises,
            # A static batch is exam material on its own, like the exam marker
            # on the website; other subjects only show the button for an
            # upcoming WebUntis exam.
            exam_available=(
                bool(exam_batch(subject))
                or subject in self._subjects_with_upcoming_exams()
            ),
            vocab_units=vocab_units,
            generator=generator,
        )
        self.stack.setCurrentWidget(self.subject_menu_page)
        self.sidebar.set_active(subject)
        self._update_continue()

    def _exercises_for(self, subject):
        """Exercises that are not statements (code, flowcharts, subnetting)."""
        entries = []
        if subject == "NT":
            entries.append({"label": tr("Subnetting"), "topic": "Subnetting"})
        known = {entry["topic"] for entry in entries}
        if subject == ELECTRO_SUBJECT:
            # The generated calculations are stored in this topic; their own card
            # starts them, so a frozen queue of past questions stays hidden.
            known.add(ELECTRO_TOPIC)
        entries.extend(
            {"label": row["name"], "topic": row["name"]}
            for row in self.question_repository.list_practice_topics(subject)
            if row["name"] not in known
        )
        return entries

    def _generator_for(self, subject):
        """Generated calculations that sit beside the topics like a topic card."""
        if subject != ELECTRO_SUBJECT:
            return None
        return {
            "title": tr("Berechnungen"),
            "types": ELECTRO_QUESTION_TYPES,
            "mix_key": ELECTRO_MIX,
            "mix_label": tr("Start electrical practice"),
        }

    def _vocab_units_for(self, subject):
        """Language subjects practise their word list beside the statements."""
        return self.vocab_repository.units() if subject == "English" else ()

    def start_vocab_practice(self, subject, unit="", label=None):
        """Run the word list on the page every other subject practises on.

        A word becomes a typed-recall item, so the round has the same header,
        counter and resume pill; only the format differs.
        """

        def rebuild():
            return self.vocab_practice.build_round(unit or None)

        activities = rebuild()
        if not activities:
            return
        display_subject = subject_name(subject)
        heading = label or (
            f"{display_subject} · {unit}"
            if unit
            else f"{display_subject} · {tr('Vocabulary')}"
        )
        self.statement_page.set_round(
            heading, activities, rebuild=rebuild, source=self.vocab_practice
        )
        self._enter_practice(subject, page=self.statement_page)

    def _set_exams(self, exams, error=""):
        self.dashboard.set_exams(exams, error)
        if hasattr(self, "_active_subject") and self.stack.currentWidget() is self.subject_menu_page:
            self.show_subject_menu(self._active_subject)

    def _subjects_with_upcoming_exams(self):
        return {
            code for exam in self.dashboard.exams
            if (code := exam_subject_code(
                exam.get("subject_short"), exam.get("subject")
            )) is not None
        }

    def _enter_practice(self, subject, return_page="SubjectMenu", page=None):
        """Show the practice page (or a dedicated exercise page) for a subject."""
        self._return_page = return_page
        self._practice_return_page = return_page
        self._practice_return_subject = subject if return_page == "SubjectMenu" else None
        target = page or self.question_page
        self.stack.setCurrentWidget(target)
        self.sidebar.set_active(subject)
        # Only statement rounds and question queues can be resumed; other
        # exercises (subnetting) hold no comparable position.
        if target in (self.statement_page, self.question_page):
            self._practice_page = target
            self._practice_subject = subject
        else:
            self._practice_page = None
            self._practice_subject = None
        self._update_continue()

    def _statement_round(
        self, subject, topic=None, subtopic=None, units=(), subtopics=()
    ):
        targets, pool = self.statement_repository.practice_set(
            subject, topic, subtopic, units, subtopics
        )
        return build_round(
            targets,
            pool,
            confusions=self.statement_repository.confusion_pairs(subject),
        )

    def start_statement_practice(
        self,
        subject,
        topic=None,
        subtopic=None,
        units=(),
        label=None,
        subtopics=(),
    ):
        activities = self._statement_round(
            subject, topic, subtopic, units, subtopics
        )
        if label:
            heading = label
        elif subtopic and subject:
            heading = f"{subject_name(subject)} · {subtopic}"
        elif topic and subject:
            heading = f"{subject_name(subject)} · {topic}"
        elif subject:
            heading = f"{subject_name(subject)} · {tr('Mixed practice')}"
        else:
            heading = tr("Practice")
        self.statement_page.set_round(
            heading,
            activities,
            rebuild=lambda: self._statement_round(
                subject, topic, subtopic, units, subtopics
            ),
        )
        self._enter_practice(subject, page=self.statement_page)

    def start_subtopic_practice(self, subject, subtopic):
        self.start_statement_practice(subject, subtopic=subtopic)

    def start_topic_practice(self, subject, topic):
        self.start_statement_practice(subject, topic=topic)

    def start_exam_practice(self, subject_or_code):
        code = exam_subject_code(subject_or_code)
        if code is None:
            return
        if code == "Math":
            self.show_math_menu()
            return

        # The language subject has no statements; its exam batch is the whole
        # word list, so the exam round is a vocabulary round.
        exam_label = f"{subject_name(subject_or_code)} · {tr('Exam practice')}"
        if code == "English" and self.vocab_repository.units():
            self.start_vocab_practice(code, label=exam_label)
            return

        # An exam covers the parts of the batch, not the whole subject.
        batch = exam_batch(code)
        if batch:
            subtopics = batch_subtopics(
                self.statement_repository.subject_tree(code), batch
            )
            if subtopics:
                self.start_statement_practice(
                    code, subtopics=subtopics, label=exam_label
                )
                return

        has_units = any(
            row["name"] == code and row["units"]
            for row in self.statement_repository.list_subjects()
        )
        if has_units:
            self.start_statement_practice(code, label=exam_label)
            return

        # Subjects without statements fall back to their remaining exercises.
        def rebuild():
            return self.question_repository.get_study_queue(code)

        queue = rebuild()
        if queue:
            self.question_page.set_queue(exam_label, queue, rebuild=rebuild)
            self._enter_practice(code)
            return

        # Reference-only subjects keep their exam material in the
        # Information chapter, so the exam button opens that chapter.
        if self.info_repository.list_topics(code):
            self._open_info_subject(code)

    def start_subject_practice(self, subject, topic):
        """Start an editable exercise, not a statement round."""
        if subject == "NT" and topic == "Subnetting":
            self.subnetting_page.new_exercise()
            self._enter_practice(subject, page=self.subnetting_page)
            return

        def rebuild():
            return self.question_repository.get_topic_study_queue(subject, topic)

        self.question_page.set_queue(
            f"{subject} · {topic}", rebuild(), rebuild=rebuild
        )
        self._enter_practice(subject)

    def start_math_practice(self, question_type):
        self.question_page.set_generator(
            subject_name("Math"),
            lambda: self.math_question_generator.generate_question_id(question_type),
        )
        self._enter_practice("Math", return_page="MathMenu")

    def start_generator_practice(self, subject, question_type):
        """Run one generated question type straight from the subject menu."""
        self.question_page.set_generator(
            f"{subject_name(subject)} · {tr('Berechnungen')}",
            lambda: self.math_question_generator.generate_question_id(question_type),
        )
        self._enter_practice(subject, return_page="SubjectMenu")

    def practice_saved_units(self, ids):
        self.start_statement_practice(None, units=ids, label=tr("Saved units"))
        self._return_page = "Saved"
        self._practice_return_page = "Saved"
        self._practice_return_subject = None

    def practice_saved_questions(self, ids):
        self.question_page.set_queue(tr("Saved exercises"), ids)
        self._enter_practice("Saved", return_page="Saved")

    def open_settings(self):
        dialog = SettingsDialog(self.settings, self)
        if not dialog.exec():
            return
        previous_language = self.settings.language
        dialog.save_values()
        if self.settings.language != previous_language:
            self._relaunch_for_language()
            return
        ThemeManager.apply(self.app, self.settings.theme)
        self.sidebar.set_icon_pack(self.settings.icon_pack)
        self.dashboard.apply_theme(self.settings.theme)
        self.question_page.apply_theme(self.settings.theme)
        self.info_page.apply_theme(self.settings.theme)

    def _relaunch_for_language(self):
        """Restart straight into the new language instead of asking for it."""
        if not relaunch():
            QMessageBox.warning(
                self,
                tr("Language changed"),
                tr("Restart Study App to apply the new language."),
            )
            return
        self.close()
        self.app.quit()

    def closeEvent(self, event):
        self.updater.stop()
        self.webuntis.shutdown()
        self.session.stop()
        self.settings.set_window_geometry(self.saveGeometry())
        self.settings.sync()
        if self._owns_db:
            self.db.close()
        super().closeEvent(event)
