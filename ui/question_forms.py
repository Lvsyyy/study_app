"""Answer and solution views for the practice page.

One widget per answer shape (calculation tables, reference solution), so the
page only has to orchestrate a round.
"""
import json

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QAbstractItemView,
    QFrame,
    QHeaderView,
    QLabel,
    QPlainTextEdit,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from core.i18n import tr
from ui.pap_editor import PapEditor


def _clear_layout(layout):
    """Delete every widget in a layout, leaving the layout itself in place."""
    while layout.count():
        item = layout.takeAt(0)
        widget = item.widget()
        if widget is not None:
            widget.deleteLater()


class TableAnswer(QWidget):
    """Editable calculation tables for questions with a table template."""

    def __init__(self):
        super().__init__()
        self.body_layout = QVBoxLayout(self)
        self.body_layout.setContentsMargins(0, 0, 0, 0)
        self.body_layout.setSpacing(14)
        self.tables = []
        self.titles = []
        self.hide()

    def clear(self):
        _clear_layout(self.body_layout)
        self.tables = []
        self.titles = []

    def show_data(self, data):
        self.clear()
        if not isinstance(data, dict):
            return
        tables = data.get("tables")
        entries = tables if isinstance(tables, list) else [data]
        for entry in entries:
            if not isinstance(entry, dict):
                continue
            self.titles.append(entry.get("title", ""))
            if entry.get("title"):
                heading = QLabel(entry["title"])
                heading.setWordWrap(True)
                heading.setProperty("role", "question")
                self.body_layout.addWidget(heading)
            table = QTableWidget()
            self._populate(table, entry)
            self.tables.append(table)
            self.body_layout.addWidget(table)

    def focus_first(self):
        if self.tables:
            self.tables[0].setFocus()

    def value(self):
        tables = [self._table_data(table) for table in self.tables]
        if not tables:
            return ""
        if len(tables) > 1:
            return json.dumps({
                "tables": [
                    {"title": title, **table}
                    for title, table in zip(self.titles, tables, strict=True)
                ]
            }, ensure_ascii=False)
        return json.dumps(tables[0], ensure_ascii=False)

    @staticmethod
    def _populate(table, data, show_answer=False):
        if not isinstance(data, dict):
            return
        headers = list(data.get("headers") or [])
        rows = list(data.get("rows") or [])
        binary_layout = bool(headers and headers[0] == "__binary_layout__")
        if binary_layout:
            headers = headers[1:]
        TableAnswer._set_resize_modes(table, headers, binary_layout)
        if not show_answer and headers == ["Rechnung", "R", "GQ"]:
            rows = [["", "", ""] for _row in rows]

        table.clear()
        table.setColumnCount(len(headers))
        table.setRowCount(len(rows))
        table.setHorizontalHeaderLabels(headers)
        TableAnswer._style_table(table, binary_layout)
        for row_index, row in enumerate(rows):
            if binary_layout and row and row[0] == "__SEPARATOR__":
                TableAnswer._add_separator_row(table, row_index, len(headers))
            else:
                TableAnswer._fill_row(table, row_index, row)
        table.resizeRowsToContents()
        TableAnswer._fit_height(table)

    @staticmethod
    def _set_resize_modes(table, headers, binary_layout):
        table.setProperty("binary_layout", binary_layout)
        if binary_layout:
            table.horizontalHeader().setSectionResizeMode(
                0, QHeaderView.ResizeMode.ResizeToContents
            )
            for column in range(1, len(headers)):
                table.horizontalHeader().setSectionResizeMode(
                    column, QHeaderView.ResizeMode.Stretch
                )
        else:
            table.horizontalHeader().setSectionResizeMode(
                QHeaderView.ResizeMode.Stretch
            )

    @staticmethod
    def _style_table(table, binary_layout):
        table.horizontalHeader().setVisible(not binary_layout)
        table.verticalHeader().setVisible(False)
        table.setAlternatingRowColors(True)
        table.setShowGrid(True)
        table.setStyleSheet(
            "QLineEdit { background: transparent; border: none; "
            "border-radius: 0; padding: 0; margin: 0; }"
        )
        table.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        table.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

    @staticmethod
    def _add_separator_row(table, row_index, column_count):
        for column_index in range(column_count):
            item = QTableWidgetItem("")
            item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            if column_index == 0:
                item.setData(Qt.ItemDataRole.UserRole, "__SEPARATOR__")
            table.setItem(row_index, column_index, item)

            divider = QFrame()
            divider.setFrameShape(QFrame.Shape.HLine)
            divider.setFrameShadow(QFrame.Shadow.Plain)
            divider.setLineWidth(2)
            divider.setMidLineWidth(0)
            table.setCellWidget(row_index, column_index, divider)

    @staticmethod
    def _fill_row(table, row_index, row):
        for column_index, value in enumerate(row):
            item = QTableWidgetItem(str(value or ""))
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            if value not in (None, "") and "____" not in str(value):
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
            table.setItem(row_index, column_index, item)

    @staticmethod
    def _fit_height(table):
        table_height = (
            table.horizontalHeader().height()
            + sum(table.rowHeight(row) for row in range(table.rowCount()))
            + table.frameWidth() * 2
            + 4
        )
        table.setFixedHeight(max(170, table_height))

    @staticmethod
    def _table_data(table):
        headers = [
            table.horizontalHeaderItem(i).text()
            for i in range(table.columnCount())
        ]
        binary_layout = bool(table.property("binary_layout"))
        if binary_layout:
            headers.insert(0, "__binary_layout__")
        rows = [
            TableAnswer._row_data(table, row, binary_layout)
            for row in range(table.rowCount())
        ]
        return {"headers": headers, "rows": rows}

    @staticmethod
    def _row_data(table, row, binary_layout):
        first = table.item(row, 0)
        if (
            binary_layout
            and first
            and first.data(Qt.ItemDataRole.UserRole) == "__SEPARATOR__"
        ):
            return ["__SEPARATOR__", *[""] * (table.columnCount() - 1)]
        return [
            table.item(row, column).text() if table.item(row, column) else ""
            for column in range(table.columnCount())
        ]


class SolutionPanel(QFrame):
    """Reference solution: text, real tables, or a read-only flowchart."""

    def __init__(self):
        super().__init__()
        self.setProperty("role", "card")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(8)

        self.title = QLabel(tr("Correct solution"))
        self.title.setProperty("role", "question")
        layout.addWidget(self.title)

        self.content = QPlainTextEdit()
        self.content.setReadOnly(True)
        self.content.setMinimumHeight(110)
        self.content.setMaximumHeight(300)
        self.content.setLineWrapMode(QPlainTextEdit.LineWrapMode.WidgetWidth)
        layout.addWidget(self.content)

        self.tables_container = QWidget()
        self.tables_layout = QVBoxLayout(self.tables_container)
        self.tables_layout.setContentsMargins(0, 0, 0, 0)
        self.tables_layout.setSpacing(12)
        self.tables = []
        self.tables_container.hide()
        layout.addWidget(self.tables_container)

        self.diagram = PapEditor()
        self.diagram.hide()
        layout.addWidget(self.diagram)
        self.hide()

    def reset(self):
        self.hide()
        self.content.clear()
        self._clear_tables()
        self.tables_container.hide()
        self.diagram.hide()
        self.diagram.reset()

    def _clear_tables(self):
        _clear_layout(self.tables_layout)
        self.tables = []

    def show_text(self, text):
        self._clear_tables()
        self.tables_container.hide()
        self.diagram.hide()
        self.content.setPlainText(text)
        self.content.show()
        self.show()

    def show_tables(self, data):
        self.content.clear()
        self.content.hide()
        self.diagram.hide()
        self._clear_tables()
        tables = data.get("tables") if isinstance(data, dict) else None
        entries = tables if isinstance(tables, list) else [data]
        for entry in entries:
            if not isinstance(entry, dict):
                continue
            if entry.get("title"):
                heading = QLabel(str(entry["title"]))
                heading.setWordWrap(True)
                heading.setProperty("role", "question")
                self.tables_layout.addWidget(heading)
            table = QTableWidget()
            TableAnswer._populate(table, entry, show_answer=True)
            table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
            table.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
            self.tables.append(table)
            self.tables_layout.addWidget(table)
        self.tables_container.show()
        self.show()

    def show_diagram(self, data):
        """Show a read-only flowchart; returns False when it cannot load."""
        try:
            self.diagram.load_config(data or {}, show_solution=True)
            self.diagram.set_editing_enabled(False)
        except (AttributeError, TypeError, ValueError):
            self.show_text(tr("The flowchart solution could not be loaded."))
            return False
        self._clear_tables()
        self.tables_container.hide()
        self.content.hide()
        self.diagram.show()
        self.show()
        return True
