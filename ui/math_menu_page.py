from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QGridLayout, QScrollArea, QSizePolicy, QVBoxLayout, QWidget

from core.i18n import tr
from core.math_question_generator import ELECTRO_QUESTION_TYPES, MATH_QUESTION_TYPES
from ui.widgets import action_button, card, muted_label, section_title, title_label


class MathMenuPage(QWidget):
    """A grid of generated question types.

    The same page serves the Math subject and the electrical calculations of
    CS_P, which is why the title, the type list and the mixed key are passed in:
    every button reports the menu it belongs to, so the round returns to the
    right page.
    """

    back_requested = Signal()
    question_type_requested = Signal(str, str)

    def __init__(
        self,
        menu="Math",
        title="Math",
        subtitle="Choose which type of question to practise.",
        types=None,
        mix_key="mix",
        mix_text="All question types in random order",
        mix_button="Start mixed practice",
        parent=None,
    ):
        super().__init__(parent)
        self.menu = menu
        self.types = list(MATH_QUESTION_TYPES if types is None else types)

        root = QVBoxLayout(self)
        root.setContentsMargins(34, 30, 34, 30)
        root.setSpacing(18)

        back = action_button("←  Back")
        back.clicked.connect(self.back_requested)
        root.addWidget(back, 0)
        root.addWidget(title_label(tr(title)))
        root.addWidget(muted_label(tr(subtitle)))

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        content_widget = QWidget()
        content = QVBoxLayout(content_widget)
        content.setContentsMargins(0, 0, 8, 0)
        content.setSpacing(14)

        mix_frame, mix_layout = card(padding=18)
        mix_layout.addWidget(section_title(tr("Mixed practice")))
        mix_layout.addWidget(muted_label(tr(mix_text)))
        start = action_button(tr(mix_button), primary=True)
        start.setMinimumHeight(44)
        start.clicked.connect(
            lambda: self.question_type_requested.emit(self.menu, mix_key)
        )
        mix_layout.addWidget(start)
        content.addWidget(mix_frame)

        types_frame, types_layout = card(padding=18)
        types_layout.addWidget(section_title(tr("Question types")))
        grid = QGridLayout()
        grid.setSpacing(10)
        for index, (key, label) in enumerate(self.types):
            button = action_button(tr(label))
            button.setMinimumHeight(48)
            button.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
            button.clicked.connect(
                lambda _checked=False, question_type=key:
                    self.question_type_requested.emit(self.menu, question_type)
            )
            grid.addWidget(button, index // 2, index % 2)
        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)
        types_layout.addLayout(grid)
        content.addWidget(types_frame)
        content.addStretch()

        scroll.setWidget(content_widget)
        root.addWidget(scroll, 1)


# The electrical menu is the same page with the CS_P content.
ElectroMenuPage = MathMenuPage


def electro_menu() -> MathMenuPage:
    return MathMenuPage(
        menu="ElectroMenu",
        title="Elektrotechnik",
        subtitle="Calculate voltages, currents, resistances and circuits.",
        types=ELECTRO_QUESTION_TYPES,
        mix_key="electro_mix",
        mix_text="All calculation types in random order",
        mix_button="Start electrical practice",
    )
