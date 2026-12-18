from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QLabel,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from core.i18n import subject_name, tr
from core.icons import icon

NAV_ITEMS = ("Home", "Subjects", "Statistics", "Information", "Saved")


class Sidebar(QWidget):
    def __init__(self, subjects, icon_pack, on_navigate, on_settings):
        super().__init__()
        self.setObjectName("Sidebar")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedWidth(218)
        self.icon_pack = icon_pack

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        top = QWidget()
        top_layout = QVBoxLayout(top)
        top_layout.setContentsMargins(14, 22, 14, 4)
        self.brand = QLabel()
        self.brand.setProperty("role", "brand")
        top_layout.addWidget(self.brand)
        layout.addWidget(top)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.scroll.viewport().setAutoFillBackground(False)

        content = QWidget()
        links = QVBoxLayout(content)
        links.setContentsMargins(14, 4, 14, 8)
        links.setSpacing(7)

        self.buttons = {}
        self._icon_buttons = {}
        for name in NAV_ITEMS:
            button = self._nav_button(lambda _=False, target=name: on_navigate(target))
            links.addWidget(button)
            self.buttons[name] = button
            self._icon_buttons[name] = (button, name)

        caption = QLabel(tr("SUBJECTS"))
        caption.setProperty("role", "caption")
        links.addWidget(caption)
        self.subject_buttons = {}
        for subject in subjects:
            button = self._nav_button(lambda _=False, target=subject: on_navigate(target))
            # The button keeps the subject name as its target, only the label
            # is translated, so navigation never depends on the language.
            button.setText(subject_name(subject))
            links.addWidget(button)
            self.buttons[subject] = button
            self.subject_buttons[subject] = button
        links.addStretch(1)
        self.scroll.setWidget(content)
        layout.addWidget(self.scroll, 1)

        bottom = QWidget()
        bottom_layout = QVBoxLayout(bottom)
        bottom_layout.setContentsMargins(14, 8, 14, 16)
        settings = self._nav_button(on_settings, checkable=False)
        bottom_layout.addWidget(settings)
        layout.addWidget(bottom)
        self._icon_buttons["Settings"] = (settings, "Settings")

        self.set_icon_pack(icon_pack)
        self.set_active("Home")

    @staticmethod
    def _nav_button(slot, checkable=True):
        button = QPushButton()
        button.setProperty("nav", True)
        button.setCheckable(checkable)
        button.clicked.connect(slot)
        return button

    def set_icon_pack(self, pack):
        self.icon_pack = pack
        self.brand.setText(f"{icon('brand', pack)}  STUDY")
        for key, (button, label) in self._icon_buttons.items():
            button.setText(f"{icon(key, pack)}   {tr(label)}")
        for subject, button in self.subject_buttons.items():
            button.setText(subject_name(subject))

    def set_active(self, name):
        for key, button in self.buttons.items():
            button.setChecked(key == name)
