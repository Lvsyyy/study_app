"""Subject menu: topics, their subtopics, and the remaining exercise pages.

Subtopics are the bundles that get confused, so they are the buttons a learner
picks from. A topic keeps a mixed button of its own. Exercises that are not
statements (code, flowcharts, subnetting) stay in their own card.
"""
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QGridLayout,
    QHBoxLayout,
    QScrollArea,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from core.i18n import subject_name, tr
from ui.widgets import (
    action_button,
    card,
    clear_layout,
    muted_label,
    section_title,
    title_label,
)


class SubjectMenuPage(QWidget):
    back_requested = Signal()
    subtopic_requested = Signal(str, str)
    topic_requested = Signal(str, str)
    exercise_requested = Signal(str, str)
    exam_practice_requested = Signal(str)
    vocab_requested = Signal(str, str)
    generator_requested = Signal(str, str)

    def __init__(self):
        super().__init__()
        root = QVBoxLayout(self)
        root.setContentsMargins(34, 30, 34, 30)
        root.setSpacing(18)

        header = QHBoxLayout()
        back = action_button("←  Back")
        back.clicked.connect(self.back_requested)
        header.addWidget(back)
        header.addStretch()
        root.addLayout(header)

        self.title = title_label("Subject")
        root.addWidget(self.title)
        self.intro = muted_label("Pick a subtopic to practise, or mix a whole topic.")
        root.addWidget(self.intro)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        content_widget = QWidget()
        self.content = QVBoxLayout(content_widget)
        self.content.setContentsMargins(0, 0, 8, 0)
        self.content.setSpacing(14)
        self.content.addStretch()

        scroll.setWidget(content_widget)
        root.addWidget(scroll, 1)

    def set_subject(
        self,
        subject,
        tree,
        exercises=(),
        exam_available=False,
        vocab_units=(),
        generator=None,
    ):
        self.title.setText(subject_name(subject))
        if subject == "CS":
            self.intro.setText(
                tr("Computer systems: components, firmware and architecture.")
            )
        elif subject == "CS_P":
            self.intro.setText(
                tr("Computer systems practice: electrical basics, logic gates and circuits.")
            )
        else:
            self.intro.setText(
                tr("Pick a subtopic to practise, or mix a whole topic.")
            )
        clear_layout(self.content)
        self.content.addStretch()
        # Statement mixing needs statements; a pure word-list subject would
        # only open an empty round.
        if tree or not vocab_units:
            self._add_mix_card(subject, exam_available)

        if not tree and not vocab_units:
            self._insert(muted_label(tr("No statements for this subject yet.")))
        for topic in tree:
            frame, box = card(padding=18)
            box.addWidget(section_title(topic["topic"]))
            units = sum(subtopic["units"] for subtopic in topic["subtopics"])
            statements = sum(subtopic["statements"] for subtopic in topic["subtopics"])
            box.addWidget(
                muted_label(
                    tr(
                        "{units} unit(s) · {statements} statement(s)",
                        units=units,
                        statements=statements,
                    )
                )
            )
            mix = action_button(tr("Mixed practice: {topic}", topic=topic["topic"]), primary=True)
            mix.setMinimumHeight(44)
            mix.clicked.connect(
                lambda _checked=False, name=subject, selected=topic["topic"]:
                    self.topic_requested.emit(name, selected)
            )
            box.addWidget(mix)
            self._add_subtopic_grid(box, subject, topic["subtopics"])
            self._insert(frame)

        if generator:
            self._add_generator_card(subject, generator)

        if vocab_units:
            # A subject with topics already has the exam button in its mix
            # card; a word-list-only subject needs its own.
            self._add_vocab_card(
                subject, vocab_units, exam_available and not tree
            )

        if exercises:
            frame, box = card(padding=18)
            box.addWidget(section_title("Exercises"))
            box.addWidget(muted_label("Generated or editable exercises beside the statements."))
            grid = QGridLayout()
            grid.setSpacing(10)
            for index, exercise in enumerate(exercises):
                button = action_button(exercise["label"])
                button.setMinimumHeight(48)
                button.setSizePolicy(
                    QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed
                )
                button.clicked.connect(
                    lambda _checked=False, name=subject, topic=exercise["topic"]:
                        self.exercise_requested.emit(name, topic)
                )
                span = 2 if (len(exercises) % 2 == 1 and index == len(exercises) - 1) else 1
                grid.addWidget(button, index // 2, index % 2, 1, span)
            for column in range(2):
                grid.setColumnStretch(column, 1)
            box.addLayout(grid)
            self._insert(frame)

    def _insert(self, widget):
        self.content.insertWidget(self.content.count() - 1, widget)

    def _add_mix_card(self, subject, exam_available):
        frame, box = card(padding=18)
        box.addWidget(section_title(tr("Mixed practice")))
        box.addWidget(muted_label(tr("Everything this subject carries, one round.")))
        buttons = QGridLayout()
        buttons.setSpacing(10)
        mix = action_button("Start mixed practice", primary=True)
        mix.setMinimumHeight(44)
        mix.clicked.connect(
            lambda _checked=False, name=subject:
                self.topic_requested.emit(name, None)
        )
        if exam_available:
            exam = action_button("Study for exam")
            exam.setMinimumHeight(44)
            exam.clicked.connect(
                lambda _checked=False, name=subject:
                    self.exam_practice_requested.emit(name)
            )
            buttons.addWidget(mix, 0, 0)
            buttons.addWidget(exam, 0, 1)
            buttons.setColumnStretch(0, 1)
            buttons.setColumnStretch(1, 1)
        else:
            buttons.addWidget(mix, 0, 0, 1, 2)
            buttons.setColumnStretch(0, 1)
        box.addLayout(buttons)
        self._insert(frame)

    def _add_generator_card(self, subject, generator):
        """Generated calculations, laid out like a topic card.

        The types are buttons in the card itself; there is no page in between,
        so picking one starts the round directly from the subject menu.
        """
        types = generator["types"]
        frame, box = card(padding=18)
        box.addWidget(section_title(generator["title"]))
        box.addWidget(
            muted_label(
                tr("{count} calculation type(s)", count=len(types))
            )
        )
        mix = action_button(generator["mix_label"], primary=True)
        mix.setMinimumHeight(44)
        mix.clicked.connect(
            lambda _checked=False, name=subject, key=generator["mix_key"]:
                self.generator_requested.emit(name, key)
        )
        box.addWidget(mix)

        grid = QGridLayout()
        grid.setSpacing(10)
        for index, (key, label) in enumerate(types):
            button = action_button(tr(label))
            button.setMinimumHeight(48)
            button.setSizePolicy(
                QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed
            )
            button.clicked.connect(
                lambda _checked=False, name=subject, question_type=key:
                    self.generator_requested.emit(name, question_type)
            )
            span = 2 if (len(types) % 2 == 1 and index == len(types) - 1) else 1
            grid.addWidget(button, index // 2, index % 2, 1, span)
        for column in range(2):
            grid.setColumnStretch(column, 1)
        box.addLayout(grid)
        self._insert(frame)

    def _add_vocab_card(self, subject, vocab_units, exam_available=False):
        """The word list of a language subject: cards in both directions."""
        frame, box = card(padding=18)
        box.addWidget(section_title(tr("Vocabulary · English ↔ German")))
        total = sum(unit["entries"] for unit in vocab_units)
        box.addWidget(
            muted_label(
                tr("{entries} word(s), both directions", entries=total)
            )
        )
        buttons = QGridLayout()
        buttons.setSpacing(10)
        mix = action_button(tr("Mixed vocabulary"), primary=True)
        mix.setMinimumHeight(44)
        mix.clicked.connect(
            lambda _checked=False, name=subject:
                self.vocab_requested.emit(name, "")
        )
        if exam_available:
            exam = action_button(tr("Study for exam"))
            exam.setMinimumHeight(44)
            exam.clicked.connect(
                lambda _checked=False, name=subject:
                    self.exam_practice_requested.emit(name)
            )
            buttons.addWidget(mix, 0, 0)
            buttons.addWidget(exam, 0, 1)
            buttons.setColumnStretch(0, 1)
            buttons.setColumnStretch(1, 1)
        else:
            buttons.addWidget(mix, 0, 0, 1, 2)
            buttons.setColumnStretch(0, 1)
        box.addLayout(buttons)

        grid = QGridLayout()
        grid.setSpacing(10)
        for index, unit in enumerate(vocab_units):
            button = action_button(
                tr(
                    "{unit} · {entries} words",
                    unit=unit["unit"],
                    entries=unit["entries"],
                )
            )
            button.setMinimumHeight(48)
            button.setSizePolicy(
                QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed
            )
            button.clicked.connect(
                lambda _checked=False, name=subject, selected=unit["unit"]:
                    self.vocab_requested.emit(name, selected)
            )
            span = 2 if (len(vocab_units) % 2 == 1 and index == len(vocab_units) - 1) else 1
            grid.addWidget(button, index // 2, index % 2, 1, span)
        for column in range(2):
            grid.setColumnStretch(column, 1)
        box.addLayout(grid)
        self._insert(frame)

    def _add_subtopic_grid(self, layout, subject, subtopics):
        if not subtopics:
            layout.addWidget(muted_label(tr("No subtopics available yet.")))
            return

        grid = QGridLayout()
        grid.setSpacing(10)
        for index, subtopic in enumerate(subtopics):
            button = action_button(
                tr(
                    "{name}  ·  {units} unit(s)",
                    name=subtopic["name"],
                    units=subtopic["units"],
                )
            )
            button.setMinimumHeight(48)
            button.setSizePolicy(
                QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed
            )
            button.clicked.connect(
                lambda _checked=False, name=subject, selected=subtopic["name"]:
                    self.subtopic_requested.emit(name, selected)
            )
            span = 2 if (len(subtopics) % 2 == 1 and index == len(subtopics) - 1) else 1
            grid.addWidget(button, index // 2, index % 2, 1, span)

        for column in range(2):
            grid.setColumnStretch(column, 1)
        layout.addLayout(grid)
