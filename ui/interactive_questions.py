import json
import random

from PySide6.QtCore import QMimeData, Qt, Signal
from PySide6.QtGui import QDrag
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QComboBox,
    QFrame,
    QGridLayout,
    QLabel,
    QListWidget,
    QRadioButton,
    QVBoxLayout,
    QWidget,
)

from core.i18n import tr
from core.theme_manager import ThemeManager


class _SortCard(QLabel):
    def __init__(self, text, card_index, palette, parent=None):
        super().__init__(text, parent)
        self.card_index = card_index
        self._start = None
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setWordWrap(True)
        self.setMinimumHeight(76)
        self.setCursor(Qt.CursorShape.OpenHandCursor)
        self.setStyleSheet(f"border: 1px solid {palette['border']}; border-radius: 8px; padding: 12px; background: {palette['card']}; color: {palette['text']};")

    def mousePressEvent(self, event):
        self._start = event.position().toPoint()

    def mouseMoveEvent(self, event):
        if self._start is None or not (event.buttons() & Qt.MouseButton.LeftButton):
            return
        if (event.position().toPoint() - self._start).manhattanLength() < QApplication.startDragDistance():
            return
        drag = QDrag(self)
        mime = QMimeData()
        mime.setData("application/x-table-sort-card", str(self.card_index).encode("ascii"))
        drag.setMimeData(mime)
        drag.exec(Qt.DropAction.MoveAction)


class _SortDropZone(QFrame):
    dropped = Signal(int, str)

    def __init__(self, category, parent=None):
        super().__init__(parent)
        self.category = category
        self.setAcceptDrops(True)
        self.setMinimumHeight(110)
        self.setStyleSheet("QFrame { border: 2px dashed palette(mid); border-radius: 8px; }")
        self.label = QLabel(tr("Drop here"))
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setWordWrap(True)
        layout = QVBoxLayout(self)
        layout.addWidget(self.label)

    def dragEnterEvent(self, event):
        if event.mimeData().hasFormat("application/x-table-sort-card"):
            event.acceptProposedAction()

    def dropEvent(self, event):
        try:
            card_index = int(bytes(event.mimeData().data("application/x-table-sort-card")).decode("ascii"))
        except (TypeError, ValueError, UnicodeDecodeError):
            event.ignore()
            return
        self.dropped.emit(card_index, self.category)
        event.acceptProposedAction()


class _TableSort(QWidget):
    def __init__(self, data, palette, parent=None):
        super().__init__(parent)
        self.data = data
        self.palette = palette
        self.cards = list(data.get("cards", []))
        random.shuffle(self.cards)
        self.index = 0
        self.completed = False
        self.zones = {}
        layout = QVBoxLayout(self)
        grid = QGridLayout()
        for column, category in enumerate(data.get("categories", [])):
            header = QLabel(str(category))
            header.setAlignment(Qt.AlignmentFlag.AlignCenter)
            header.setStyleSheet("font-weight: 700; padding: 8px;")
            zone = _SortDropZone(str(category))
            zone.dropped.connect(self._drop)
            self.zones[str(category)] = zone
            grid.addWidget(header, 0, column)
            grid.addWidget(zone, 1, column)
        layout.addLayout(grid)
        self.feedback = QLabel()
        self.feedback.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.feedback)
        self.card_host = QWidget()
        self.card_layout = QVBoxLayout(self.card_host)
        self.card_layout.setContentsMargins(0, 8, 0, 0)
        layout.addWidget(self.card_host)
        self._show_card()

    def _show_card(self):
        while self.card_layout.count():
            item = self.card_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        if self.index >= len(self.cards):
            self.completed = True
            self.feedback.setText(tr("All cards placed correctly."))
            return
        self.card_layout.addWidget(_SortCard(str(self.cards[self.index].get("text", "")), self.index, self.palette))

    def _drop(self, card_index, category):
        if self.completed or self.index >= len(self.cards) or card_index != self.index:
            return
        current = self.cards[self.index]
        text = str(current.get("text", ""))
        if category == str(current.get("category", "")):
            zone = self.zones[category]
            existing = zone.label.text()
            zone.label.setText(
                text if existing == tr("Drop here") else existing + "\n" + text
            )
            self.feedback.setText(tr("Right"))
            self.index += 1
            self._show_card()
        else:
            self.feedback.setText(tr("Wrong – try again."))

    def get_answer(self):
        return json.dumps({"completed": self.completed, "placed": self.index}, ensure_ascii=False)

    def is_correct(self):
        return self.completed

    def reveal_solution(self):
        for category, zone in self.zones.items():
            assigned = [str(card.get("text", "")) for card in self.cards if str(card.get("category", "")) == category]
            zone.label.setText("\n".join(assigned) if assigned else "—")
        self.index = len(self.cards)
        self.completed = True
        self._show_card()


class InteractiveQuestion(QWidget):
    """Multi-select, drag ordering and term-to-definition matching."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        self.layout.setSpacing(10)
        self.kind = None
        self.data = {}
        self.controls = []
        self.multi_select_indices = []
        self.order_list = None
        self.match_options = []
        self.match_definitions = []
        self.match_expected = []
        self.match_prompt_ids = []
        self.table_sort = None
        self.apply_theme("Rose Pine")

    def apply_theme(self, theme):
        p = ThemeManager.palette(theme)
        self._theme_palette = p
        self.setStyleSheet(f"""
            QCheckBox {{
                background: {p['card']};
                color: {p['text']};
                border: 1px solid {p['border']};
                border-radius: 8px;
                padding: 11px 12px;
                spacing: 10px;
            }}
            QCheckBox:hover {{ border-color: {p['accent']}; }}
            QCheckBox::indicator {{
                width: 18px; height: 18px;
                border: 1px solid {p['muted']};
                border-radius: 4px;
                background: {p['panel']};
            }}
            QCheckBox::indicator:checked {{
                background: {p['accent']};
                border-color: {p['accent']};
            }}
            QRadioButton {{
                background: {p['card']};
                color: {p['text']};
                border: 1px solid {p['border']};
                border-radius: 8px;
                padding: 11px 12px;
                spacing: 10px;
            }}
            QRadioButton:hover {{ border-color: {p['accent']}; }}
            QRadioButton::indicator {{
                width: 18px; height: 18px;
                border: 1px solid {p['muted']};
                border-radius: 9px;
                background: {p['panel']};
            }}
            QRadioButton::indicator:checked {{
                background: {p['accent']};
                border-color: {p['accent']};
            }}
            QListWidget {{
                background: {p['panel']};
                alternate-background-color: {p['card']};
                color: {p['text']};
                border: 1px solid {p['border']};
                border-radius: 8px;
                padding: 6px;
                outline: 0;
            }}
            QListWidget::item {{
                background: {p['card']};
                border: 1px solid {p['border']};
                border-radius: 6px;
                padding: 10px;
                margin: 3px;
            }}
            QListWidget::item:selected {{
                background: {p['raised']};
                color: {p['text']};
                border-color: {p['accent']};
            }}
            QListWidget::item:hover {{ border-color: {p['accent']}; }}
            QComboBox {{
                background: {p['panel']};
                color: {p['text']};
                border: 1px solid {p['border']};
                border-radius: 7px;
                padding: 8px;
                min-height: 22px;
            }}
            QComboBox QAbstractItemView {{
                background: {p['panel']};
                color: {p['text']};
                selection-background-color: {p['raised']};
                selection-color: {p['text']};
                border: 1px solid {p['border']};
            }}
            QLabel {{ background: transparent; color: {p['text']}; }}
        """)

    def _clear(self):
        while self.layout.count():
            item = self.layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()
        self.controls = []
        self.multi_select_indices = []
        self.order_list = None
        self.match_options = []
        self.match_definitions = []
        self.match_expected = []
        self.match_prompt_ids = []
        self.table_sort = None

    def load(self, kind, raw_answer):
        self._clear()
        self.kind = kind
        try:
            self.data = json.loads(raw_answer)
        except (TypeError, json.JSONDecodeError):
            self.data = {}

        if kind == "multi_select":
            options = list(enumerate(self.data.get("options", [])))
            random.shuffle(options)
            for original_index, option in options:
                control = QCheckBox(str(option))
                self.controls.append(control)
                self.multi_select_indices.append(original_index)
                self.layout.addWidget(control)
        elif kind == "single_best":
            for index, option in enumerate(self.data.get("options", [])):
                control = QRadioButton(str(option))
                self.controls.append(control)
                self.multi_select_indices.append(index)
                self.layout.addWidget(control)
        elif kind == "ordering":
            self.layout.addWidget(QLabel(tr("Drag the items into the correct order:")))
            self.order_list = QListWidget()
            self.order_list.setAlternatingRowColors(True)
            values = list(self.data.get("items", []))
            item_count = len(values)
            self.order_list.setMinimumHeight(min(560, max(280, item_count * 58 + 20)))
            self.order_list.setMaximumHeight(560)
            self.order_list.setDragDropMode(QListWidget.DragDropMode.InternalMove)
            self.order_list.setDefaultDropAction(Qt.DropAction.MoveAction)
            self.order_list.setDragEnabled(True)
            self.order_list.setAcceptDrops(True)
            self.order_list.setDropIndicatorShown(True)
            random.shuffle(values)
            for value in values:
                self.order_list.addItem(str(value))
            self.layout.addWidget(self.order_list)
        elif kind == "table_sort":
            self.table_sort = _TableSort(self.data, self._theme_palette)
            self.layout.addWidget(self.table_sort)
        elif kind == "matching":
            # Randomise both the prompts and the definitions, so neither side
            # can be answered from memory of the previous order.
            indexed_pairs = list(enumerate(self.data.get("pairs", [])))
            random.shuffle(indexed_pairs)
            # Display row -> original pair index, needed to reveal the solution.
            self.match_prompt_ids = [index for index, _pair in indexed_pairs]
            self.match_definitions = [
                (index, str(pair.get("right", "")))
                for index, pair in indexed_pairs
            ]
            random.shuffle(self.match_definitions)
            self.match_expected = [pair.get("right") for _index, pair in indexed_pairs]
            for _index, pair in indexed_pairs:
                row = QWidget()
                row_layout = QVBoxLayout(row)
                row_layout.setContentsMargins(0, 0, 0, 0)
                row_layout.addWidget(QLabel(str(pair.get("left", ""))))
                combo = QComboBox()
                combo.setMaximumWidth(440)
                combo.setMinimumHeight(64)
                combo.setMaxVisibleItems(8)
                view = combo.view()
                view.setWordWrap(True)
                view.setTextElideMode(Qt.TextElideMode.ElideNone)
                view.setMinimumWidth(440)
                combo.addItem(tr("Select a definition…"), None)
                for definition_id, definition in self.match_definitions:
                    combo.addItem(definition, definition_id)
                row_layout.addWidget(combo)
                self.match_options.append(combo)
                self.layout.addWidget(row)
            for combo in self.match_options:
                combo.currentIndexChanged.connect(self._refresh_match_options)
        self.setEnabled(True)

    def _refresh_match_options(self, *_):
        """Remove definitions selected elsewhere from every other dropdown."""
        selected = [combo.currentData() for combo in self.match_options]
        for index, combo in enumerate(self.match_options):
            current = selected[index]
            unavailable = {
                value for other_index, value in enumerate(selected)
                if other_index != index and value is not None
            }
            combo.blockSignals(True)
            combo.clear()
            combo.addItem(tr("Select a definition…"), None)
            for definition_id, definition in self.match_definitions:
                if definition_id not in unavailable:
                    combo.addItem(definition, definition_id)
            selected_index = combo.findData(current)
            combo.setCurrentIndex(selected_index if selected_index >= 0 else 0)
            combo.blockSignals(False)

    def set_answer_locked(self, locked):
        if self.kind == "ordering" and self.order_list:
            self.order_list.setDragEnabled(not locked)
            self.order_list.setDragDropMode(
                QListWidget.DragDropMode.NoDragDrop if locked
                else QListWidget.DragDropMode.InternalMove
            )
        if self.table_sort:
            self.table_sort.setEnabled(not locked)
        for control in self.controls:
            control.setEnabled(not locked)
        for combo in self.match_options:
            combo.setEnabled(not locked)

    def get_answer(self):
        if self.kind == "multi_select":
            return json.dumps([self.multi_select_indices[i] for i, control in enumerate(self.controls) if control.isChecked()])
        if self.kind == "single_best":
            return json.dumps(
                [index for index, control in enumerate(self.controls) if control.isChecked()]
            )
        if self.kind == "ordering" and self.order_list:
            return json.dumps([self.order_list.item(i).text() for i in range(self.order_list.count())], ensure_ascii=False)
        if self.kind == "matching":
            definitions = dict(self.match_definitions)
            return json.dumps(
                [definitions.get(combo.currentData()) for combo in self.match_options],
                ensure_ascii=False,
            )
        if self.kind == "table_sort" and self.table_sort:
            return self.table_sort.get_answer()
        return ""

    def is_correct(self):
        try:
            entered = json.loads(self.get_answer())
        except json.JSONDecodeError:
            return False
        if self.kind in ("multi_select", "single_best"):
            return sorted(entered) == sorted(self.data.get("correct", []))
        if self.kind == "ordering":
            return entered == self.data.get("items", [])
        if self.kind == "matching":
            return entered == self.match_expected
        if self.kind == "table_sort" and self.table_sort:
            return self.table_sort.is_correct()
        return False

    def reveal_solution(self):
        if self.kind in ("multi_select", "single_best"):
            correct = set(self.data.get("correct", []))
            for control, original_index in zip(
                self.controls, self.multi_select_indices, strict=True
            ):
                control.setChecked(original_index in correct)
        elif self.kind == "ordering" and self.order_list:
            self.order_list.clear()
            for value in self.data.get("items", []):
                self.order_list.addItem(str(value))
        elif self.kind == "table_sort" and self.table_sort:
            self.table_sort.reveal_solution()
        elif self.kind == "matching":
            for combo, pair_id in zip(
                self.match_options, self.match_prompt_ids, strict=True
            ):
                index = combo.findData(pair_id)
                if index >= 0:
                    combo.setCurrentIndex(index)
