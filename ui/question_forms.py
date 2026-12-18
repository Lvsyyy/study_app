"""Answer and solution views for the practice page.

One widget per answer shape (calculation tables, reference solution), so the
page only has to orchestrate a round.
"""
import json

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QAbstractItemView,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QPlainTextEdit,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from core.i18n import tr
from ui.pap_editor import PapEditor
from ui.question_content import is_math_layout
from ui.widgets import repolish


def _clear_layout(layout):
    """Delete every widget in a layout, leaving the layout itself in place."""
    while layout.count():
        item = layout.takeAt(0)
        widget = item.widget()
        if widget is not None:
            widget.deleteLater()


class MathCellInput(QLineEdit):
    """A small themed cell input with auto-advance and Backspace navigation."""

    def __init__(self, cell, default_allowed="01"):
        super().__init__()
        self.answer_key = str(cell.get("key", ""))
        self.allowed = str(cell.get("allowed", default_allowed) or default_allowed).upper()
        self.max_length = max(1, int(cell.get("maxlength", 1) or 1))
        accept = cell.get("accept")
        self.accept = (
            [str(item).strip().upper() for item in accept]
            if accept is not None else None
        )
        self._prev_input = None
        self._next_input = None
        self._on_edit = None
        self.setProperty("mathCell", "input")
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setMaxLength(self.max_length)
        self.textEdited.connect(self._handle_edit)

    def _handle_edit(self, text):
        sanitized = "".join(ch for ch in text.upper() if ch in self.allowed)
        sanitized = sanitized[:self.max_length]
        if sanitized != text:
            cursor = self.cursorPosition()
            self.setText(sanitized)
            self.setCursorPosition(min(cursor, len(sanitized)))
        self.setProperty("mark", "")
        repolish(self)
        if self._on_edit is not None:
            self._on_edit(self)
        if sanitized and len(sanitized) >= self.max_length:
            if self._next_input is not None:
                self._next_input.setFocus()
                self._next_input.selectAll()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Backspace and not self.text():
            if self._prev_input is not None:
                self._prev_input.setFocus()
                self._prev_input.selectAll()
                event.accept()
                return
        super().keyPressEvent(event)

    def focusInEvent(self, event):
        super().focusInEvent(event)
        self.selectAll()


class MathWorkspace(QFrame):
    """Render one Math grid or conversion workspace from its JSON spec."""

    changed = Signal()

    def __init__(self, spec, answers=None, read_only=False):
        super().__init__()
        self.spec = spec if isinstance(spec, dict) else {}
        self.answers = answers if isinstance(answers, dict) else {}
        self.read_only = read_only
        self.inputs = []
        self.inputs_by_key = {}
        self.copy_cells = []
        self.mirror_cells = []

        outer = QVBoxLayout(self)
        if read_only:
            outer.setContentsMargins(0, 0, 0, 0)
        else:
            self.setProperty("role", "card")
            outer.setContentsMargins(22, 20, 22, 18)
        outer.setSpacing(0)

        panel = QFrame()
        panel.setObjectName("MathWorkspace")
        self.body_layout = QVBoxLayout(panel)
        self.body_layout.setContentsMargins(18, 18, 18, 18)
        self.body_layout.setSpacing(14)
        outer.addWidget(panel)

        self._build_spec(self.spec, self.body_layout)
        if not self.read_only:
            for index, input_widget in enumerate(self.inputs):
                input_widget._prev_input = self.inputs[index - 1] if index else None
                input_widget._next_input = (
                    self.inputs[index + 1]
                    if index + 1 < len(self.inputs) else None
                )
                input_widget._on_edit = self._input_changed
        self.sync_derived()

    def _build_spec(self, spec, layout):
        layout_name = spec.get("layout")
        if layout_name == "conversion_sequence":
            for entry in spec.get("tables", []):
                if not isinstance(entry, dict):
                    continue
                title = entry.get("title")
                if title:
                    heading = QLabel(tr(str(title)))
                    heading.setWordWrap(True)
                    heading.setProperty("role", "question")
                    layout.addWidget(heading)
                content = entry.get("content", {})
                if isinstance(content, dict):
                    self._build_block(content, layout)
            return
        self._build_block(spec, layout)

    def _build_block(self, spec, layout):
        layout_name = spec.get("layout")
        if layout_name == "math_grid":
            self._build_math_grid(spec, layout)
        elif layout_name == "conversion_division":
            self._build_conversion_division(spec, layout)
        elif layout_name == "positional":
            self._build_positional(spec, layout)
        elif layout_name == "conversion_sequence":
            self._build_spec(spec, layout)

    def _decorate(self, widget, width, height, wide=False, small=False):
        widget.setFixedSize(width, height)
        if wide:
            widget.setProperty("wideCell", True)
        if small:
            widget.setProperty("smallCell", True)
        return widget

    def _register_input(self, cell, default_allowed, width, height,
                        wide=False, small=False):
        cell = cell if isinstance(cell, dict) else {}
        widget = MathCellInput(cell, default_allowed)
        self._decorate(widget, width, height, wide, small)
        if cell.get("sync"):
            widget.setProperty("sync", True)
        key = str(cell.get("key", ""))
        self.inputs_by_key[key] = widget
        if self.read_only:
            widget.setText(str(self.answers.get(key, "")))
            widget.setReadOnly(True)
            widget.setFocusPolicy(Qt.FocusPolicy.NoFocus)
            widget.setProperty("mark", "ok")
        else:
            self.inputs.append(widget)
        repolish(widget)
        return widget

    def _create_cell(self, cell, default_allowed, width, height,
                     wide=False, small=False):
        if cell is None:
            label = QLabel("·")
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setProperty("mathCell", "locked")
        elif cell.get("kind") == "given":
            label = QLabel(str(cell.get("value", "")))
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setProperty("mathCell", "auto" if cell.get("auto") else "given")
        elif cell.get("kind") == "input":
            return self._register_input(
                cell, default_allowed, width, height, wide, small
            )
        elif cell.get("kind") == "copy":
            label = QLabel("·")
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setProperty("mathCell", "copy")
            self.copy_cells.append((label, str(cell.get("ref", ""))))
        elif cell.get("kind") == "mirror":
            label = QLabel("↳")
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setProperty("mathCell", "mirror")
            label.setProperty("empty", True)
            self.mirror_cells.append((label, str(cell.get("ref", ""))))
        else:
            label = QLabel("")
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setProperty("mathCell", "locked")
        self._decorate(label, width, height, wide, small)
        repolish(label)
        return label

    def _grid_widget(self, columns, places, rows, default_allowed,
                     width, height, label_width, gap, wide=False, small=False):
        container = QWidget()
        grid = QGridLayout(container)
        grid.setContentsMargins(0, 0, 0, 0)
        grid.setHorizontalSpacing(gap)
        grid.setVerticalSpacing(gap)
        row_index = 0

        if places:
            corner = QLabel("")
            corner.setProperty("mathRole", "place")
            corner.setFixedWidth(label_width)
            corner.setAlignment(Qt.AlignmentFlag.AlignCenter)
            grid.addWidget(corner, row_index, 0)
            for index in range(columns):
                place = str(places[index]) if index < len(places) else ""
                label = QLabel(place)
                label.setProperty("mathRole", "place")
                label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                grid.addWidget(label, row_index, index + 1)
            row_index += 1

        for row in rows:
            if not isinstance(row, dict):
                continue
            if row.get("type") == "sep":
                separator = QFrame()
                separator.setObjectName("MathSep")
                separator.setFixedHeight(2)
                start = row.get("start")
                span = row.get("span")
                if start is not None and span is not None:
                    grid.addWidget(
                        separator, row_index, int(start) + 1, 1, int(span)
                    )
                else:
                    grid.addWidget(separator, row_index, 0, 1, columns + 1)
                row_index += 1
                continue

            label = QLabel(str(row.get("label", "")))
            label.setProperty("mathRole", "rowLabel")
            if small:
                label.setProperty("small", True)
            if row.get("operator"):
                label.setProperty("operator", True)
            if row.get("accent"):
                label.setProperty("accent", True)
            label.setFixedWidth(label_width)
            label.setAlignment(
                Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
            )
            grid.addWidget(label, row_index, 0)

            cells = list(row.get("cells") or [])
            for column in range(columns):
                cell = cells[column] if column < len(cells) else None
                widget = self._create_cell(
                    cell, default_allowed, width, height, wide, small
                )
                grid.addWidget(
                    widget, row_index, column + 1,
                    Qt.AlignmentFlag.AlignCenter,
                )
            row_index += 1
        return container

    def _build_helper(self, helper):
        frame = QFrame()
        frame.setProperty("mathHelper", True)
        box = QVBoxLayout(frame)
        box.setContentsMargins(16, 14, 16, 14)
        box.setSpacing(6)
        title = QLabel(tr(str(helper.get("title", ""))))
        title.setStyleSheet("font-size: 14px; font-weight: 700; background: transparent;")
        box.addWidget(title)

        width = max(1, int(helper.get("width", 1)))
        container = QWidget()
        grid = QGridLayout(container)
        grid.setContentsMargins(0, 0, 0, 0)
        grid.setHorizontalSpacing(5)
        grid.setVerticalSpacing(5)
        row_index = 0

        divisor_label = QLabel("Divisor")
        divisor_label.setProperty("mathRole", "rowLabel")
        divisor_label.setProperty("small", True)
        divisor_label.setFixedWidth(56)
        divisor_label.setAlignment(
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
        )
        grid.addWidget(divisor_label, row_index, 0)
        divider = str(helper.get("divider", ""))
        padded = divider.zfill(width)
        pad_count = max(0, width - len(divider))
        for index in range(width):
            cell = {
                "kind": "given",
                "value": padded[index],
                "auto": index < pad_count,
            }
            widget = self._create_cell(cell, "01", 34, 34, small=True)
            grid.addWidget(
                widget, row_index, index + 1, Qt.AlignmentFlag.AlignCenter
            )
        row_index += 1

        for row in helper.get("rows", []):
            if not isinstance(row, dict):
                continue
            if row.get("type") == "sep":
                separator = QFrame()
                separator.setObjectName("MathSep")
                separator.setFixedHeight(2)
                grid.addWidget(separator, row_index, 0, 1, width + 1)
                row_index += 1
                continue
            label = QLabel(str(row.get("label", "")))
            label.setProperty("mathRole", "rowLabel")
            label.setProperty("small", True)
            if row.get("operator"):
                label.setProperty("operator", True)
            label.setFixedWidth(56)
            label.setAlignment(
                Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
            )
            grid.addWidget(label, row_index, 0)
            cells = list(row.get("cells") or [])
            for column in range(width):
                cell = cells[column] if column < len(cells) else None
                widget = self._create_cell(
                    cell, "01", 34, 34, small=True
                )
                grid.addWidget(
                    widget, row_index, column + 1,
                    Qt.AlignmentFlag.AlignCenter,
                )
            row_index += 1
        box.addWidget(container)
        return frame

    def _build_math_grid(self, spec, layout):
        columns = int(spec.get("columns", 0) or 0)
        if columns <= 0:
            return
        wide = bool(spec.get("wide"))
        helper = spec.get("helper")
        if isinstance(helper, dict):
            helper_widget = self._build_helper(helper)
            grid_widget = self._grid_widget(
                columns,
                spec.get("places"),
                spec.get("rows") or [],
                str(spec.get("allowed", "01")),
                60 if wide else 38,
                42 if wide else 40,
                88,
                6 if wide else 5,
                wide=wide,
            )
            wrapper = QWidget()
            wrapper_layout = QVBoxLayout(wrapper)
            wrapper_layout.setContentsMargins(0, 0, 0, 0)
            wrapper_layout.setSpacing(18)
            wrapper_layout.addWidget(
                helper_widget, alignment=Qt.AlignmentFlag.AlignHCenter
            )
            wrapper_layout.addWidget(
                grid_widget, alignment=Qt.AlignmentFlag.AlignHCenter
            )
            layout.addWidget(wrapper)
            return
        grid_widget = self._grid_widget(
            columns,
            spec.get("places"),
            spec.get("rows") or [],
            str(spec.get("allowed", "01")),
            60 if wide else 38,
            42 if wide else 40,
            88,
            6 if wide else 5,
            wide=wide,
        )
        layout.addWidget(
            grid_widget, alignment=Qt.AlignmentFlag.AlignHCenter
        )

    def _build_conversion_division(self, spec, layout):
        rows = spec.get("rows") or []
        max_quotient = max(
            (
                len(str(self.answers.get(str((row.get("quotient") or {}).get("key", "")), "")))
                for row in rows if isinstance(row, dict)
            ),
            default=1,
        )
        quotient_width = max(46, 12 * max_quotient + 18)

        container = QWidget()
        container_layout = QVBoxLayout(container)
        container_layout.setContentsMargins(0, 0, 0, 0)
        container_layout.setSpacing(18)

        stack = QWidget()
        grid = QGridLayout(stack)
        grid.setContentsMargins(0, 0, 0, 0)
        grid.setHorizontalSpacing(10)
        grid.setVerticalSpacing(9)
        for row_index, row in enumerate(rows):
            if not isinstance(row, dict):
                continue
            prefix = QLabel(str(row.get("prefix", "")))
            prefix.setProperty("mathRole", "convText")
            prefix.setAlignment(
                Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
            )
            grid.addWidget(prefix, row_index, 0)
            quotient = self._register_input(
                row.get("quotient") or {},
                "0123456789",
                quotient_width,
                40,
            )
            grid.addWidget(
                quotient, row_index, 1, Qt.AlignmentFlag.AlignCenter
            )
            rest = QLabel("Rest")
            rest.setProperty("mathRole", "convRest")
            grid.addWidget(rest, row_index, 2)
            remainder = self._register_input(
                row.get("remainder") or {},
                "0123456789",
                46,
                40,
            )
            grid.addWidget(
                remainder, row_index, 3, Qt.AlignmentFlag.AlignCenter
            )
        container_layout.addWidget(
            stack, alignment=Qt.AlignmentFlag.AlignHCenter
        )

        strip = QWidget()
        strip_layout = QVBoxLayout(strip)
        strip_layout.setContentsMargins(0, 0, 0, 0)
        strip_layout.setSpacing(9)
        eyebrow = QLabel(tr(str(spec.get("result_label", ""))))
        eyebrow.setProperty("mathRole", "convEyebrow")
        eyebrow.setAlignment(Qt.AlignmentFlag.AlignCenter)
        strip_layout.addWidget(eyebrow, alignment=Qt.AlignmentFlag.AlignHCenter)

        boxes = QWidget()
        boxes_layout = QHBoxLayout(boxes)
        boxes_layout.setContentsMargins(0, 0, 0, 0)
        boxes_layout.setSpacing(7)
        for cell in spec.get("result", []):
            result_input = self._register_input(
                cell, "0123456789", 42, 40
            )
            boxes_layout.addWidget(result_input)
        strip_layout.addWidget(boxes, alignment=Qt.AlignmentFlag.AlignHCenter)
        container_layout.addWidget(
            strip, alignment=Qt.AlignmentFlag.AlignHCenter
        )
        layout.addWidget(container, alignment=Qt.AlignmentFlag.AlignHCenter)

    def _build_positional(self, spec, layout):
        columns = int(spec.get("columns", 0) or 0)
        if columns <= 0:
            return
        grid_widget = self._grid_widget(
            columns,
            spec.get("places"),
            spec.get("rows") or [],
            str(spec.get("allowed", "01")),
            60,
            42,
            88,
            6,
            wide=True,
        )
        layout.addWidget(grid_widget, alignment=Qt.AlignmentFlag.AlignHCenter)

        result = spec.get("result") if isinstance(spec.get("result"), dict) else {}
        strip = QWidget()
        strip_layout = QVBoxLayout(strip)
        strip_layout.setContentsMargins(0, 0, 0, 0)
        strip_layout.setSpacing(9)
        eyebrow = QLabel(tr(str(result.get("label", "SUMME"))))
        eyebrow.setProperty("mathRole", "convEyebrow")
        eyebrow.setAlignment(Qt.AlignmentFlag.AlignCenter)
        strip_layout.addWidget(eyebrow, alignment=Qt.AlignmentFlag.AlignHCenter)
        result_input = self._register_input(
            result.get("cell") or {}, "0123456789", 70, 40
        )
        strip_layout.addWidget(
            result_input, alignment=Qt.AlignmentFlag.AlignHCenter
        )
        layout.addWidget(strip, alignment=Qt.AlignmentFlag.AlignHCenter)

    def _input_changed(self, _widget):
        self.sync_derived()
        self.changed.emit()

    def sync_derived(self):
        for label, ref in self.copy_cells:
            source = self.inputs_by_key.get(ref)
            value = source.text().strip() if source is not None else ""
            label.setText(value if value else "·")
            label.setProperty("empty", not value)
            repolish(label)
        for label, ref in self.mirror_cells:
            source = self.inputs_by_key.get(ref)
            value = source.text().strip() if source is not None else ""
            label.setText(value if value else "↳")
            label.setProperty("empty", not value)
            repolish(label)

    def values(self):
        return {
            key: widget.text().strip().upper()
            for key, widget in self.inputs_by_key.items()
        }

    def has_input(self):
        return any(widget.text().strip() for widget in self.inputs)

    def grade(self):
        if not self.inputs:
            return True, 0, 0, 0
        correct = 0
        empty = 0
        for widget in self.inputs:
            value = widget.text().strip().upper()
            if widget.accept is not None:
                accepted = widget.accept
            else:
                accepted = [str(self.answers.get(widget.answer_key, "")).strip().upper()]
            ok = value in accepted
            widget.setProperty("mark", "ok" if ok else "bad")
            repolish(widget)
            if ok:
                correct += 1
            elif not value:
                empty += 1
        total = len(self.inputs)
        return correct == total, correct, total, empty

    def reveal(self):
        for widget in self.inputs:
            widget.setText(str(self.answers.get(widget.answer_key, "")))
            widget.setProperty("mark", "ok")
            repolish(widget)
        self.sync_derived()

    def reset(self):
        for widget in self.inputs:
            widget.setText("")
            widget.setProperty("mark", "")
            repolish(widget)
        self.sync_derived()

    def focus_first(self):
        if self.inputs:
            self.inputs[0].setFocus()
            self.inputs[0].selectAll()

    def lock(self):
        for widget in self.inputs:
            widget.setReadOnly(True)
            widget.setFocusPolicy(Qt.FocusPolicy.NoFocus)

    def unlock(self):
        if self.read_only:
            return
        for widget in self.inputs:
            widget.setReadOnly(False)
            widget.setFocusPolicy(Qt.FocusPolicy.StrongFocus)


class TableAnswer(QWidget):
    """Editable calculation tables for questions with a table template."""

    changed = Signal()

    def __init__(self):
        super().__init__()
        self.body_layout = QVBoxLayout(self)
        self.body_layout.setContentsMargins(0, 0, 0, 0)
        self.body_layout.setSpacing(14)
        self.tables = []
        self.titles = []
        self.workspaces = []
        self.hide()

    def clear(self):
        _clear_layout(self.body_layout)
        self.tables = []
        self.titles = []
        self.workspaces = []

    def show_data(self, data, answer_data=None):
        self.clear()
        if not isinstance(data, dict):
            return
        answers = (
            answer_data.get("answers", {})
            if isinstance(answer_data, dict) else {}
        )
        answers = answers if isinstance(answers, dict) else {}
        if is_math_layout(data):
            workspace = MathWorkspace(data, answers, read_only=False)
            self.workspaces.append(workspace)
            workspace.changed.connect(self.changed.emit)
            self.body_layout.addWidget(workspace)
            return
        tables = data.get("tables")
        entries = tables if isinstance(tables, list) else [data]
        for entry in entries:
            if not isinstance(entry, dict):
                continue
            if is_math_layout(entry):
                workspace = MathWorkspace(entry, answers, read_only=False)
                self.workspaces.append(workspace)
                workspace.changed.connect(self.changed.emit)
                self.body_layout.addWidget(workspace)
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
        if self.workspaces:
            self.workspaces[0].focus_first()
        elif self.tables:
            self.tables[0].setFocus()

    def value(self):
        if self.workspaces:
            merged = {}
            for workspace in self.workspaces:
                merged.update(workspace.values())
            return json.dumps(merged, ensure_ascii=False)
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

    def is_math_workspace(self):
        return bool(self.workspaces)

    def has_input(self):
        return any(workspace.has_input() for workspace in self.workspaces)

    def grade(self):
        correct = total = empty = 0
        for workspace in self.workspaces:
            _ok, workspace_correct, workspace_total, workspace_empty = workspace.grade()
            correct += workspace_correct
            total += workspace_total
            empty += workspace_empty
        return correct == total, correct, total, empty

    def reveal(self):
        for workspace in self.workspaces:
            workspace.reveal()

    def reset(self):
        for workspace in self.workspaces:
            workspace.reset()

    def lock(self):
        for workspace in self.workspaces:
            workspace.lock()

    def unlock(self):
        for workspace in self.workspaces:
            workspace.unlock()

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
        self.content.setMinimumHeight(44)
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
        self.content.setMinimumHeight(44)
        self.content.setMaximumHeight(300)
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
        lines = max(1, str(text or "").count("\n") + 1)
        height = min(300, max(44, 18 + lines * 24))
        self.content.setFixedHeight(height)
        self.content.show()
        self.show()

    def show_tables(self, data):
        self.content.clear()
        self.content.hide()
        self.diagram.hide()
        self._clear_tables()
        if is_math_layout(data):
            answers = data.get("answers", {})
            workspace = MathWorkspace(
                data,
                answers if isinstance(answers, dict) else {},
                read_only=True,
            )
            self.tables_layout.addWidget(workspace)
            self.tables_container.show()
            self.show()
            return
        tables = data.get("tables") if isinstance(data, dict) else None
        entries = tables if isinstance(tables, list) else [data]
        for entry in entries:
            if not isinstance(entry, dict):
                continue
            if is_math_layout(entry):
                answers = entry.get("answers", {})
                workspace = MathWorkspace(
                    entry,
                    answers if isinstance(answers, dict) else {},
                    read_only=True,
                )
                self.tables_layout.addWidget(workspace)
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
