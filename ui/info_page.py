"""Reference information: an outline rail beside one continuous document.

The page keeps a single document and a single rail instead of a stack of
wizard views. The rail is the table of contents a PDF reader shows (subject →
topic → section) and can be dragged down to a strip of section numbers; the
document renders the stored text as a list hanging off a vertical spine.

Nothing here touches the `infos` table: the layout is derived from the body
text, so the study material stays the only source of truth.
"""
from __future__ import annotations

import re
from urllib.parse import quote

from PySide6.QtCore import QEvent, QPoint, QRect, QTimer, QUrl, Qt
from PySide6.QtGui import QColor, QDesktopServices, QFont, QPainter, QPen
from PySide6.QtWidgets import (
    QAbstractItemView,
    QApplication,
    QFrame,
    QHBoxLayout,
    QLabel,
    QProgressBar,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QSplitter,
    QStackedWidget,
    QStyle,
    QStyledItemDelegate,
    QToolButton,
    QTreeWidget,
    QTreeWidgetItem,
    QVBoxLayout,
    QWidget,
)

from core.i18n import subject_name, tr
from core.practice_batches import exam_covers
from core.settings_store import RAIL_WIDTH_DEFAULT, RAIL_WIDTH_MAX, RAIL_WIDTH_MIN
from core.statement_rules import sequence_marks
from core.tutor_prompt import build_prompt
from core.theme_manager import ThemeManager
from ui.widgets import clear_layout, muted_label

RAIL_COLLAPSED = 52
RAIL_SNAP = 140
# The open rail may be dragged narrower than RAIL_WIDTH_MIN so that the drag
# can cross RAIL_SNAP and collapse; it springs back to RAIL_WIDTH_MIN.
RAIL_DRAG_FLOOR = 120
RAIL_MARGINS_OPEN = (12, 14, 10, 12)
RAIL_MARGINS_CLOSED = (4, 8, 4, 8)

# Left column of one section: the number, the spine and the node dot.
GUTTER = 56
SPINE_X = 43

COLUMN_WIDTH = 760

WEBSITE_URL = "https://lvsyyy.github.io/study_app/"

KIND_ROLE = int(Qt.ItemDataRole.UserRole) + 1
ACTIVE_ROLE = int(Qt.ItemDataRole.UserRole) + 2
COUNT_ROLE = int(Qt.ItemDataRole.UserRole) + 3
EXAM_ROLE = int(Qt.ItemDataRole.UserRole) + 4

_BULLET = re.compile(r"^[•\-\*]\s+")
_NUMBERED = re.compile(r"^\d+[.)]\s+")
_DEFINITION = re.compile(r"^(.{2,48}?)\s=\s(.+)$")


# -- body rendering ---------------------------------------------------------
def _wrapping_row(layout):
    """A row whose height follows the wrapped text inside it."""
    row = QWidget()
    row.setLayout(layout)
    policy = row.sizePolicy()
    policy.setHeightForWidth(True)
    row.setSizePolicy(policy)
    return row


def _text_label(text, muted=False, role="body"):
    label = QLabel(text)
    label.setWordWrap(True)
    label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
    label.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
    if muted:
        label.setProperty("muted", True)
    if role:
        label.setProperty("role", role)
    return label


def _bullet_row(text):
    layout = QHBoxLayout()
    layout.setContentsMargins(0, 2, 0, 0)
    layout.setSpacing(9)
    dot = QLabel("•")
    dot.setProperty("muted", True)
    dot.setProperty("role", "body")
    dot.setFixedWidth(10)
    dot.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
    layout.addWidget(dot, 0)
    layout.addWidget(_text_label(text), 1)
    return _wrapping_row(layout)


def _step_row(number, text):
    layout = QHBoxLayout()
    layout.setContentsMargins(0, 2, 0, 0)
    layout.setSpacing(9)
    badge = QLabel(str(number))
    badge.setProperty("role", "stepNo")
    badge.setFixedWidth(16)
    badge.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignRight)
    layout.addWidget(badge, 0)
    layout.addWidget(_text_label(text), 1)
    return _wrapping_row(layout)


def _definition_row(term, value):
    layout = QHBoxLayout()
    layout.setContentsMargins(0, 2, 0, 0)
    layout.setSpacing(10)
    term_label = QLabel(term)
    term_label.setProperty("role", "term")
    term_label.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
    layout.addWidget(term_label, 0)
    layout.addWidget(_text_label(value, muted=True), 1)
    return _wrapping_row(layout)


def _label_row(text):
    layout = QVBoxLayout()
    layout.setContentsMargins(0, 6, 0, 0)
    layout.addWidget(_text_label(text, role="eyebrow"))
    return _wrapping_row(layout)


def _gap_widget():
    gap = QWidget()
    gap.setFixedHeight(8)
    return gap


def _body_widgets(text):
    """Turn one stored body into rows: bullets, pairs, steps, paragraphs."""
    widgets = []
    step = 0
    for raw in (text or "").splitlines():
        line = raw.strip()
        if not line:
            step = 0
            widgets.append(_gap_widget())
            continue
        bullet = _BULLET.match(line)
        content = _BULLET.sub("", line) if bullet else line
        # "BIOS = Basic Input/Output System" reads better as a pair, even when
        # the stored body lists it as a bullet.
        definition = _DEFINITION.match(content)
        if definition:
            step = 0
            widgets.append(
                _definition_row(
                    definition.group(1).strip(), definition.group(2).strip()
                )
            )
            continue
        if bullet:
            step = 0
            widgets.append(_bullet_row(content))
            continue
        numbered = _NUMBERED.match(line)
        if numbered or sequence_marks(line):
            step += 1
            widgets.append(_step_row(step, _NUMBERED.sub("", line)))
            continue
        if line.endswith(":") and len(line.split()) <= 5:
            step = 0
            widgets.append(_label_row(line[:-1]))
            continue
        step = 0
        widgets.append(_text_label(line))
    return widgets


class _SectionBlock(QWidget):
    """One section: number, spine node, title and its rendered body."""

    def __init__(self, page, number, heading, exam=False):
        super().__init__()
        self.page = page
        self.number = number
        self.exam = exam
        self._active = False

        layout = QVBoxLayout(self)
        layout.setContentsMargins(GUTTER, 0, 0, 0)
        layout.setSpacing(9)

        title = QLabel(heading)
        title.setProperty("role", "entry")
        title.setWordWrap(True)
        title.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        layout.addWidget(title)

        self.body = QWidget()
        self.body_layout = QVBoxLayout(self.body)
        self.body_layout.setContentsMargins(0, 0, 0, 0)
        self.body_layout.setSpacing(7)
        layout.addWidget(self.body)

    def add_rows(self, widgets):
        for widget in widgets:
            self.body_layout.addWidget(widget)

    def set_active(self, active):
        if self._active != active:
            self._active = active
            self.update()

    def paintEvent(self, event):  # noqa: N802 - Qt override
        painter = QPainter(self)
        colors = self.page.colors

        line = QColor(colors["border"])
        line.setAlpha(150)
        painter.setPen(QPen(line, 1))
        painter.drawLine(SPINE_X, 0, SPINE_X, self.height())

        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        painter.setPen(Qt.PenStyle.NoPen)
        accent = QColor(colors["accent"])
        if self.exam:
            # Exam sections keep a soft halo behind their spine dot so they
            # stand out while reading, without turning the column into badges.
            glow = QColor(accent)
            glow.setAlpha(70)
            painter.setBrush(glow)
            painter.drawEllipse(QPoint(SPINE_X, 13), 8, 8)
        if self._active:
            painter.setBrush(accent)
            painter.drawEllipse(QPoint(SPINE_X, 13), 4, 4)
        else:
            painter.setBrush(accent if self.exam else QColor(colors["border"]))
            painter.drawEllipse(QPoint(SPINE_X, 13), 3, 3)

        font = QFont(self.font())
        font.setPixelSize(10)
        font.setBold(True)
        painter.setFont(font)
        painter.setPen(QColor(colors["muted"]))
        painter.drawText(
            QRect(0, 5, SPINE_X - 9, 14),
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter,
            f"{self.number:02d}",
        )
        painter.end()


# -- rail -------------------------------------------------------------------
class _RailDelegate(QStyledItemDelegate):
    """Draws the outline: indent guides, counts, chevrons, active marker."""

    step = 14

    def __init__(self, page):
        super().__init__(page)
        self.page = page

    def sizeHint(self, option, index):  # noqa: N802 - Qt override
        size = super().sizeHint(option, index)
        size.setHeight(29 if index.parent().isValid() else 31)
        return size

    def paint(self, painter, option, index):  # noqa: N802 - Qt override
        colors = self.page.colors
        rect = option.rect
        depth = 0
        parent = index.parent()
        while parent.isValid():
            depth += 1
            parent = parent.parent()

        selected = bool(option.state & QStyle.StateFlag.State_Selected)
        active = bool(index.data(ACTIVE_ROLE))

        painter.save()
        if selected or active:
            fill = QColor(colors["raised"])
            if not selected:
                fill.setAlpha(175)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(fill)
            painter.drawRoundedRect(rect.adjusted(0, 1, -3, -1), 6, 6)

        painter.setPen(QPen(QColor(colors["border"]), 1))
        guide = rect.left() - self.step // 2 - 1
        for _ in range(depth):
            painter.drawLine(guide, rect.top() + 2, guide, rect.bottom() - 2)
            guide -= self.step

        if depth == 2:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
            painter.setPen(Qt.PenStyle.NoPen)
            exam = bool(index.data(EXAM_ROLE))
            painter.setBrush(
                QColor(colors["accent"] if active or exam else colors["border"])
            )
            painter.drawEllipse(QPoint(rect.left() - 7, rect.center().y()), 2, 2)

        right = rect.right() - 8
        count = index.data(COUNT_ROLE)
        if count:
            font = QFont(option.font)
            font.setPixelSize(9)
            font.setBold(False)
            painter.setFont(font)
            painter.setPen(QColor(colors["muted"]))
            text = str(count)
            width = painter.fontMetrics().horizontalAdvance(text)
            painter.drawText(
                QRect(right - width, rect.top(), width + 1, rect.height()),
                Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter,
                text,
            )
            right -= width + 10

        if index.model().hasChildren(index):
            arrow = "▾" if option.state & QStyle.StateFlag.State_Open else "▸"
            font = QFont(option.font)
            font.setPixelSize(9)
            painter.setFont(font)
            painter.setPen(QColor(colors["muted"]))
            painter.drawText(
                QRect(right - 9, rect.top(), 10, rect.height()),
                Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter,
                arrow,
            )
            right -= 14

        font = QFont(option.font)
        font.setPixelSize(13 if depth == 0 else 12 if depth == 1 else 11)
        font.setBold(depth == 0)
        painter.setFont(font)
        if active and depth == 2:
            painter.setPen(QColor(colors["accent"]))
        elif depth == 2:
            painter.setPen(QColor(colors["muted"]))
        else:
            painter.setPen(QColor(colors["text"]))
        text = str(index.data(Qt.ItemDataRole.DisplayRole) or "")
        room = max(20, right - rect.left() - 6)
        elided = painter.fontMetrics().elidedText(
            text, Qt.TextElideMode.ElideRight, room
        )
        painter.drawText(
            rect.adjusted(3, 0, -(rect.right() - right) - 4, 0),
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
            elided,
        )
        painter.restore()


class _NumberStrip(QWidget):
    """The collapsed rail: two-digit numbers of the open document."""

    def __init__(self, on_pick, on_expand):
        super().__init__()
        self.on_pick = on_pick
        self.on_expand = on_expand
        self.buttons = []
        self._labels = None

        self.body_layout = QVBoxLayout(self)
        self.body_layout.setContentsMargins(0, 0, 0, 0)
        self.body_layout.setSpacing(4)
        self.body_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self._clear()

    def _clear(self):
        while self.body_layout.count():
            item = self.body_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.setParent(None)
                widget.deleteLater()
        self.buttons = []

    def _build(self):
        self._clear()
        expand = QToolButton()
        expand.setText("›")
        expand.setProperty("railToggle", True)
        expand.setFixedSize(38, 26)
        expand.setToolTip(tr("Expand contents"))
        expand.setCursor(Qt.CursorShape.PointingHandCursor)
        expand.clicked.connect(lambda: self.on_expand())
        self.body_layout.addWidget(expand, 0, Qt.AlignmentFlag.AlignHCenter)

    def set_entries(self, labels):
        labels = tuple(labels)
        if labels == self._labels:
            return
        self._labels = labels
        self._build()
        for index, label in enumerate(labels):
            button = QPushButton(f"{index + 1:02d}")
            button.setProperty("strip", True)
            button.setCheckable(True)
            button.setFixedSize(38, 26)
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            button.setToolTip(label)
            button.clicked.connect(
                lambda _checked=False, position=index: self.on_pick(position)
            )
            self.body_layout.addWidget(button, 0, Qt.AlignmentFlag.AlignHCenter)
            self.buttons.append(button)

    def set_active(self, index):
        for position, button in enumerate(self.buttons):
            button.setChecked(position == index)


# -- page -------------------------------------------------------------------
class InfoPage(QWidget):
    def __init__(self, infos, settings=None):
        super().__init__()
        self.infos = infos
        self.settings = settings
        self.colors = ThemeManager.palette(
            settings.theme if settings is not None else "Rose Pine"
        )

        self._mode = None
        self._spy = []
        self._active_index = -1
        self._active_item = None
        self._active_block = None
        self._crumb_leaf = None
        self._scroll_memory = {}
        self._pending_scroll = 0
        self._pending_anchor = None
        self._collapsed = False
        self._rail_width = (
            settings.info_rail_width if settings is not None else RAIL_WIDTH_DEFAULT
        )
        self._started = False

        self._save_timer = QTimer(self)
        self._save_timer.setSingleShot(True)
        self._save_timer.setInterval(400)
        self._save_timer.timeout.connect(self._persist_width)
        self._all_timer = QTimer(self)
        self._all_timer.setSingleShot(True)
        self._all_timer.setInterval(40)
        self._all_timer.timeout.connect(self._build_all_document)

        self._load()
        self._build_ui()
        self._build_rail()
        self._apply_rail_state(
            bool(settings is not None and settings.info_rail_collapsed)
        )
        self.show_subjects()

    # -- data ---------------------------------------------------------------
    def _load(self):
        self._subjects = [dict(row) for row in self.infos.list_subjects()]
        self._sections_by_topic = {}
        for row in self.infos.all_sections():
            section = dict(row)
            section["exam"] = exam_covers(
                section["subject"], section["topic"], section["heading"]
            )
            self._sections_by_topic.setdefault(
                (row["subject"], row["topic"]), []
            ).append(section)
        self._topics_by_subject = {}
        for subject, topic in self._sections_by_topic:
            self._topics_by_subject.setdefault(subject, []).append(topic)
        # The topic order is fixed once the bank is loaded, so navigation can
        # look a topic up instead of rebuilding and scanning a key list.
        self._topic_keys = list(self._sections_by_topic)
        self._topic_positions = {
            key: position for position, key in enumerate(self._topic_keys)
        }

    # -- construction -------------------------------------------------------
    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        self.splitter = QSplitter(Qt.Orientation.Horizontal)
        self.splitter.setHandleWidth(6)
        self.splitter.setChildrenCollapsible(False)
        self.splitter.splitterMoved.connect(self._on_splitter_moved)
        root.addWidget(self.splitter)

        self._build_rail_panel()
        document = self._build_document_panel()
        self.splitter.addWidget(self.rail)
        self.splitter.addWidget(document)
        self.splitter.setStretchFactor(0, 0)
        self.splitter.setStretchFactor(1, 1)
        self.splitter.setSizes([self._rail_width, 1100])
        self.splitter.handle(1).installEventFilter(self)

    def _build_rail_panel(self):
        self.rail = QWidget()
        self.rail.setObjectName("InfoRail")
        self.rail.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.rail.setMinimumWidth(RAIL_COLLAPSED)
        self.rail.setMaximumWidth(RAIL_WIDTH_MAX)
        rail_layout = QVBoxLayout(self.rail)
        rail_layout.setContentsMargins(*RAIL_MARGINS_OPEN)
        rail_layout.setSpacing(8)
        self.rail_layout = rail_layout

        self.rail_stack = QStackedWidget()
        rail_layout.addWidget(self.rail_stack, 1)
        self._build_tree_page()
        self._build_strip_page()

    def _build_tree_page(self):
        tree_page = QWidget()
        tree_layout = QVBoxLayout(tree_page)
        tree_layout.setContentsMargins(0, 0, 0, 0)
        tree_layout.setSpacing(4)
        header = QHBoxLayout()
        header.setSpacing(2)
        caption = QLabel(tr("Contents").upper())
        caption.setProperty("role", "eyebrow")
        header.addWidget(caption, 0)
        header.addStretch(1)
        collapse = QToolButton()
        collapse.setText("‹")
        collapse.setProperty("railToggle", True)
        collapse.setFixedSize(22, 22)
        collapse.setToolTip(tr("Collapse contents"))
        collapse.setCursor(Qt.CursorShape.PointingHandCursor)
        collapse.clicked.connect(lambda: self._apply_rail_state(True))
        header.addWidget(collapse, 0)
        tree_layout.addLayout(header)

        self.tree = QTreeWidget()
        self.tree.setProperty("role", "rail")
        self.tree.setHeaderHidden(True)
        self.tree.setIndentation(14)
        self.tree.setRootIsDecorated(False)
        self.tree.setUniformRowHeights(True)
        self.tree.setExpandsOnDoubleClick(False)
        self.tree.setFrameShape(QFrame.Shape.NoFrame)
        self.tree.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )
        self.tree.setSelectionMode(
            QAbstractItemView.SelectionMode.NoSelection
        )
        self.tree.setItemDelegate(_RailDelegate(self))
        self.tree.itemClicked.connect(self._on_rail_click)
        self.tree.viewport().setAutoFillBackground(False)
        tree_layout.addWidget(self.tree, 1)
        self.rail_stack.addWidget(tree_page)

    def _build_strip_page(self):
        strip_page = QWidget()
        strip_layout = QVBoxLayout(strip_page)
        strip_layout.setContentsMargins(0, 0, 0, 0)
        self.strip = _NumberStrip(
            self._jump_to, lambda: self._apply_rail_state(False)
        )
        strip_layout.addWidget(self.strip)
        strip_layout.addStretch(1)
        self.rail_stack.addWidget(strip_page)

    def _build_document_panel(self):
        document = QWidget()
        document_layout = QVBoxLayout(document)
        document_layout.setContentsMargins(0, 0, 0, 0)
        document_layout.setSpacing(0)

        self.progress = QProgressBar()
        self.progress.setObjectName("ReadingProgress")
        self.progress.setRange(0, 100)
        self.progress.setTextVisible(False)
        self.progress.setFixedHeight(3)
        document_layout.addWidget(self.progress)

        self._build_crumb_bar(document_layout)
        self._build_scroll_area(document_layout)
        return document

    def _build_crumb_bar(self, document_layout):
        crumb_bar = QWidget()
        crumb_layout = QHBoxLayout(crumb_bar)
        crumb_layout.setContentsMargins(28, 12, 28, 6)
        crumb_layout.setSpacing(6)
        self.crumb_row = QHBoxLayout()
        self.crumb_row.setSpacing(4)
        crumb_layout.addLayout(self.crumb_row, 1)
        self.counter = QLabel("")
        self.counter.setProperty("muted", True)
        crumb_layout.addWidget(self.counter, 0)

        self.website = QToolButton()
        self.website.setText("↗ " + tr("Website"))
        self.website.setProperty("crumb", True)
        self.website.setToolTip(tr("Open on the website"))
        self.website.setCursor(Qt.CursorShape.PointingHandCursor)
        self.website.clicked.connect(self._open_website)
        crumb_layout.addWidget(self.website, 0)

        # The learner keeps the chat, the app only composes the text: a subject
        # is copied as one prompt, with or without the non-exam material.
        self.tutor_prompt = QToolButton()
        self.tutor_prompt.setText("✎  " + tr("Tutor prompt"))
        self.tutor_prompt.setProperty("crumb", True)
        self.tutor_prompt.setCursor(Qt.CursorShape.PointingHandCursor)
        self.tutor_prompt.clicked.connect(lambda: self._copy_prompt(False))
        crumb_layout.addWidget(self.tutor_prompt, 0)

        self.exam_prompt = QToolButton()
        self.exam_prompt.setText("★  " + tr("Exam prompt"))
        self.exam_prompt.setProperty("crumb", True)
        self.exam_prompt.setCursor(Qt.CursorShape.PointingHandCursor)
        self.exam_prompt.clicked.connect(lambda: self._copy_prompt(True))
        crumb_layout.addWidget(self.exam_prompt, 0)

        document_layout.addWidget(crumb_bar)

    def _build_scroll_area(self, document_layout):
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.scroll.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )
        holder = QWidget()
        holder_layout = QHBoxLayout(holder)
        holder_layout.setContentsMargins(0, 0, 0, 0)
        holder_layout.setSpacing(0)
        holder_layout.addStretch(1)
        self.column = QWidget()
        self.column.setMaximumWidth(COLUMN_WIDTH)
        self.column_layout = QVBoxLayout(self.column)
        self.column_layout.setContentsMargins(0, 4, 28, 48)
        self.column_layout.setSpacing(0)
        holder_layout.addWidget(self.column, 1)
        holder_layout.addStretch(1)
        self.scroll.setWidget(holder)
        document_layout.addWidget(self.scroll, 1)
        self.scroll.verticalScrollBar().valueChanged.connect(self._on_scroll)

    def _build_rail(self):
        self.tree.clear()
        self._subject_items = {}
        self._topic_items = {}
        self._section_items = {}

        self._add_all_item()
        for subject in self._subjects_with_topics():
            self._add_subject_item(subject)

    def _add_all_item(self):
        total_sections = sum(
            len(rows) for rows in self._sections_by_topic.values()
        )
        all_item = QTreeWidgetItem([tr("All topics")])
        all_item.setData(0, KIND_ROLE, ("all",))
        all_item.setData(0, COUNT_ROLE, total_sections)
        all_item.setToolTip(
            0,
            tr(
                "{topics} topics · {sections} sections",
                topics=len(self._sections_by_topic),
                sections=total_sections,
            ),
        )
        self.tree.addTopLevelItem(all_item)
        self._all_item = all_item

    def _add_subject_item(self, subject):
        name = subject["name"]
        topics = self._topics_by_subject.get(name, [])
        item = QTreeWidgetItem([subject_name(name)])
        item.setData(0, KIND_ROLE, ("subject", name))
        item.setData(0, COUNT_ROLE, subject["sections"] or None)
        self.tree.addTopLevelItem(item)
        self._subject_items[name] = item
        for topic in topics:
            self._add_topic_item(name, topic, item)

    def _add_topic_item(self, subject, topic, parent):
        sections = self._sections_by_topic[(subject, topic)]
        topic_item = QTreeWidgetItem([topic])
        topic_item.setData(0, KIND_ROLE, ("topic", subject, topic))
        topic_item.setData(0, COUNT_ROLE, len(sections))
        parent.addChild(topic_item)
        self._topic_items[(subject, topic)] = topic_item
        for row in sections:
            self._add_section_item(subject, topic, row, topic_item)

    def _add_section_item(self, subject, topic, row, parent):
        section_item = QTreeWidgetItem([row["heading"]])
        section_item.setData(
            0, KIND_ROLE, ("section", subject, topic, row["heading"])
        )
        section_item.setData(0, EXAM_ROLE, bool(row.get("exam")))
        parent.addChild(section_item)
        self._section_items[(subject, topic, row["heading"])] = section_item

    # -- rail behaviour -----------------------------------------------------
    def _on_rail_click(self, item, _column=0):
        payload = item.data(0, KIND_ROLE) or ()
        kind = payload[0] if payload else None
        if kind == "all":
            self._show_all()
        elif kind == "subject":
            item.setExpanded(not item.isExpanded())
            if not self._topics_by_subject.get(payload[1]):
                self._show_empty(payload[1])
        elif kind == "topic":
            self._open_topic(payload[1], payload[2])
        elif kind == "section":
            self._open_topic(payload[1], payload[2], anchor=payload[3])

    def _reveal(self, item):
        parent = item.parent()
        while parent is not None:
            parent.setExpanded(True)
            parent = parent.parent()
        if item.parent() is not None:
            self.tree.scrollToItem(
                item, QAbstractItemView.ScrollHint.PositionAtCenter
            )

    def _mark_active(self, item):
        if self._active_item is item:
            return
        if self._active_item is not None:
            self._active_item.setData(0, ACTIVE_ROLE, False)
        self._active_item = item
        if item is not None:
            item.setData(0, ACTIVE_ROLE, True)
        self.tree.viewport().update()

    def _apply_rail_state(self, collapsed):
        self._collapsed = collapsed
        if collapsed:
            self.rail_layout.setContentsMargins(*RAIL_MARGINS_CLOSED)
            self.rail_layout.setSpacing(6)
            self.rail_stack.setCurrentIndex(1)
            self.rail.setMinimumWidth(RAIL_COLLAPSED)
            self.rail.setMaximumWidth(RAIL_COLLAPSED)
            total = self.splitter.width() or 1100
            self.splitter.setSizes([RAIL_COLLAPSED, max(1, total - RAIL_COLLAPSED)])
            self._rebuild_strip()
        else:
            self.rail_layout.setContentsMargins(*RAIL_MARGINS_OPEN)
            self.rail_layout.setSpacing(8)
            self.rail_stack.setCurrentIndex(0)
            self.rail.setMinimumWidth(RAIL_DRAG_FLOOR)
            self.rail.setMaximumWidth(RAIL_WIDTH_MAX)
            width = max(RAIL_WIDTH_MIN, min(RAIL_WIDTH_MAX, self._rail_width))
            total = self.splitter.width() or 1100
            self.splitter.setSizes([width, max(1, total - width)])
        if self.settings is not None:
            self.settings.set_info_rail_collapsed(collapsed)

    def _on_splitter_moved(self, _position, _index):
        if self._collapsed:
            return
        width = self.splitter.sizes()[0]
        if width <= RAIL_SNAP:
            self._apply_rail_state(True)
            return
        if width >= RAIL_WIDTH_MIN:
            self._rail_width = min(RAIL_WIDTH_MAX, width)
            self._save_timer.start()

    def _settle_rail_width(self):
        """After a drag, spring a too-narrow rail back to its smallest width."""
        if self._collapsed:
            return
        if self.splitter.sizes()[0] < RAIL_WIDTH_MIN:
            total = self.splitter.width() or 1100
            self.splitter.setSizes(
                [RAIL_WIDTH_MIN, max(1, total - RAIL_WIDTH_MIN)]
            )
            self._rail_width = RAIL_WIDTH_MIN
            self._save_timer.start()

    def _persist_width(self):
        if self.settings is not None and not self._collapsed:
            self.settings.set_info_rail_width(self._rail_width)

    def eventFilter(self, watched, event):  # noqa: N802 - Qt override
        if watched is self.splitter.handle(1):
            if event.type() == QEvent.Type.MouseButtonDblClick:
                self._apply_rail_state(not self._collapsed)
                return True
            if event.type() == QEvent.Type.MouseButtonRelease:
                QTimer.singleShot(0, self._settle_rail_width)
        return super().eventFilter(watched, event)

    def _subject_names(self):
        return [subject["name"] for subject in self._subjects_with_topics()]

    def _subjects_with_topics(self):
        return [
            subject
            for subject in self._subjects
            if self._topics_by_subject.get(subject["name"])
        ]

    def _rebuild_strip(self):
        labels = (
            [entry["label"] for entry in self._spy]
            if self._spy
            else self._subject_names()
        )
        self.strip.set_entries(labels)
        self.strip.set_active(self._active_index if self._spy else -1)

    # -- document building --------------------------------------------------
    def _start_document(self):
        self._all_timer.stop()
        self._update_prompt_buttons()
        clear_layout(self.column_layout)
        self._nav_previous = None
        self._nav_next = None
        self._spy = []
        self._active_index = -1
        self._active_block = None
        self._mark_active(None)
        self.progress.setValue(0)
        self.counter.setText("")

    def _hairline(self):
        line = QFrame()
        line.setProperty("role", "hairline")
        line.setFixedHeight(1)
        return line

    def _section_block(self, number, row):
        block = _SectionBlock(
            self, number, row["heading"], exam=bool(row.get("exam"))
        )
        block.add_rows(_body_widgets(row["body"]))
        return block

    def _topic_header(self, subject, topic, count):
        header = QWidget()
        layout = QVBoxLayout(header)
        layout.setContentsMargins(0, 0, 0, 4)
        layout.setSpacing(5)
        eyebrow = QLabel(subject_name(subject).upper())
        eyebrow.setProperty("role", "eyebrow")
        layout.addWidget(eyebrow)
        title = QLabel(topic)
        title.setProperty("role", "title")
        title.setWordWrap(True)
        layout.addWidget(title)
        layout.addWidget(muted_label(tr("{count} sections", count=count)))
        return header

    def _topic_heading(self, topic, count):
        box = QWidget()
        layout = QVBoxLayout(box)
        layout.setContentsMargins(0, 20, 0, 6)
        layout.setSpacing(3)
        title = QLabel(topic)
        title.setProperty("role", "entry")
        title.setWordWrap(True)
        layout.addWidget(title)
        layout.addWidget(muted_label(tr("{count} sections", count=count)))
        return box

    def _finish_document(self, scroll=0, anchor=None):
        self.column_layout.addStretch(1)
        self._pending_scroll = scroll
        self._pending_anchor = anchor
        self._rebuild_strip()
        QTimer.singleShot(0, self._after_build)

    def _fit_column(self):
        width = self.scroll.viewport().width()
        if width <= 0:
            return
        target = max(320, min(COLUMN_WIDTH, width - 40))
        if self.column.width() != target:
            self.column.setFixedWidth(target)

    def resizeEvent(self, event):  # noqa: N802 - Qt override
        super().resizeEvent(event)
        self._fit_column()

    def _scroll_to(self, widget):
        top = widget.mapTo(self.scroll.widget(), QPoint(0, 0)).y()
        self.scroll.verticalScrollBar().setValue(max(0, top - 8))

    def _after_build(self):
        self._fit_column()
        self.column_layout.activate()
        # The scroll area updates its widget size in its own layout pass; an
        # anchor that is scrolled to before that pass would land at zero.
        self.column.adjustSize()
        if self._pending_anchor is not None:
            self._scroll_to(self._pending_anchor)
        else:
            self.scroll.verticalScrollBar().setValue(self._pending_scroll)
        self._pending_scroll = 0
        self._pending_anchor = None
        self._on_scroll(self.scroll.verticalScrollBar().value())

    def _remember_scroll(self):
        if self._mode is not None:
            self._scroll_memory[self._mode] = (
                self.scroll.verticalScrollBar().value()
            )

    # -- views --------------------------------------------------------------
    def show_subjects(self):
        """Called whenever the page is shown again; the state just persists."""
        if self._started:
            return
        self._started = True
        if self.settings is not None:
            subject, topic = self.settings.info_location
            if (subject, topic) in self._sections_by_topic:
                self._open_topic(subject, topic)
                return
        self._show_overview()

    def show_subject(self, subject):
        """Open one subject's chapter directly, for jumps from the app."""
        self._open_subject(subject)

    def _show_overview(self):
        self._remember_scroll()
        self._mode = ("overview",)
        self._start_document()
        self._crumbs([(tr("Information"), None)])

        intro = QWidget()
        layout = QVBoxLayout(intro)
        layout.setContentsMargins(0, 8, 0, 12)
        layout.setSpacing(6)
        title = QLabel(tr("Information"))
        title.setProperty("role", "title")
        layout.addWidget(title)
        layout.addWidget(muted_label(tr("Pick a topic on the left")))
        self.column_layout.addWidget(intro)

        for subject in self._subjects_with_topics():
            self._add_overview_subject(subject)
        self._finish_document()
        self._mark_active(None)

    def _add_overview_subject(self, subject):
        button = QPushButton(
            f"{subject_name(subject['name'])}    ·    "
            + tr("{count} sections", count=subject["sections"])
        )
        button.setProperty("link", True)
        button.setCursor(Qt.CursorShape.PointingHandCursor)
        button.clicked.connect(
            lambda _checked=False, name=subject["name"]: self._open_subject(name)
        )
        self.column_layout.addWidget(button)
        self.column_layout.addWidget(self._hairline())

    # -- tutor prompts ------------------------------------------------------

    def _prompt_subject(self):
        """The subject in view; the overview and the empty page have none."""
        mode = self._mode or ()
        if len(mode) > 1 and mode[0] != "overview":
            return mode[1]
        return None

    def _prompt_sections(self, subject):
        rows = []
        for topic in self._topics_by_subject.get(subject, ()):
            rows.extend(self._sections_by_topic.get((subject, topic), ()))
        return rows

    def _update_prompt_buttons(self):
        subject = self._prompt_subject()
        sections = self._prompt_sections(subject) if subject else []
        has_exam = any(bool(row.get("exam")) for row in sections)
        self.tutor_prompt.setEnabled(bool(sections))
        self.exam_prompt.setEnabled(has_exam)
        self.tutor_prompt.setToolTip(
            tr("Copy a tutoring prompt with the material of {subject}", subject=subject)
            if sections
            else tr("Open a subject to copy its tutor prompt")
        )
        self.exam_prompt.setToolTip(
            tr(
                "Copy an exam prompt with only the exam material of {subject}",
                subject=subject,
            )
            if has_exam
            else tr("No exam material for this subject yet")
        )

    def _copy_prompt(self, exam_only=False):
        subject = self._prompt_subject()
        if not subject:
            return
        text = build_prompt(
            subject, self._prompt_sections(subject), exam_only=exam_only
        )
        if not text:
            return
        QApplication.clipboard().setText(text)
        button = self.exam_prompt if exam_only else self.tutor_prompt
        original = button.text()
        button.setText("✓  " + tr("Copied"))
        QTimer.singleShot(1600, lambda: button.setText(original))

    def _open_subject(self, subject):
        topics = self._topics_by_subject.get(subject) or []
        if topics:
            self._open_topic(subject, topics[0])
        else:
            self._show_empty(subject)

    def _show_empty(self, subject, topic=None):
        self._remember_scroll()
        self._mode = ("empty", subject, topic)
        self._start_document()
        self._crumbs(
            [
                (tr("Information"), self._show_overview),
                (subject_name(subject), lambda: self._open_subject(subject)),
            ]
        )
        box = QWidget()
        layout = QVBoxLayout(box)
        layout.setContentsMargins(0, 8, 0, 0)
        layout.setSpacing(6)
        title = QLabel(topic or subject_name(subject))
        title.setProperty("role", "title")
        layout.addWidget(title)
        layout.addWidget(
            muted_label(
                tr("No information for this topic yet.")
                if topic
                else tr("No information for this subject yet.")
            )
        )
        self.column_layout.addWidget(box)
        self._finish_document()
        item = self._topic_items.get((subject, topic)) or self._subject_items.get(
            subject
        )
        if item is not None:
            self._mark_active(item)

    def _open_topic(self, subject, topic, anchor=None):
        sections = self._sections_by_topic.get((subject, topic))
        if not sections:
            self._show_empty(subject, topic)
            return
        self._remember_scroll()
        self._mode = ("topic", subject, topic)
        self._start_document()
        self._crumbs(
            [
                (tr("Information"), self._show_overview),
                (subject_name(subject), lambda: self._open_subject(subject)),
                (topic, None),
            ]
        )
        self.column_layout.addWidget(
            self._topic_header(subject, topic, len(sections))
        )
        target = self._add_topic_sections(subject, topic, sections, anchor)
        self.column_layout.addSpacing(28)
        self.column_layout.addLayout(self._section_footer())
        self._finish_document(
            scroll=self._scroll_memory.get(self._mode, 0), anchor=target
        )
        topic_item = self._topic_items.get((subject, topic))
        if topic_item is not None:
            self._reveal(topic_item)
        if self.settings is not None:
            self.settings.set_info_location(subject, topic)

    def _add_topic_sections(self, subject, topic, sections, anchor=None):
        target = None
        for number, row in enumerate(sections, start=1):
            block = self._section_block(number, row)
            if row["heading"] == anchor:
                target = block
            item = self._section_items.get((subject, topic, row["heading"]))
            self._spy.append(
                {
                    "label": row["heading"],
                    "widget": block,
                    "item": item,
                    "block": block,
                }
            )
            self.column_layout.addWidget(block)
            if number < len(sections):
                self.column_layout.addSpacing(22)
                self.column_layout.addWidget(self._hairline())
                self.column_layout.addSpacing(22)
        return target

    def _show_all(self):
        self._remember_scroll()
        self._mode = ("all",)
        self._start_document()
        self._crumbs([(tr("Information"), self._show_overview), (tr("All topics"), None)])
        self.column_layout.addWidget(muted_label(tr("Loading all sections…")))
        self.column_layout.addStretch(1)
        self._all_timer.start()

    def _build_all_document(self):
        if self._mode != ("all",):
            return
        self._start_document()
        self._crumbs([(tr("Information"), self._show_overview), (tr("All topics"), None)])
        self.column_layout.addWidget(
            muted_label(tr("Every subject and topic in one document"))
        )
        for subject in self._subjects_with_topics():
            self._add_all_subject(subject)
        self._finish_document(scroll=self._scroll_memory.get(("all",), 0))
        self._reveal(self._all_item)

    def _add_all_subject(self, subject):
        head = QWidget()
        layout = QVBoxLayout(head)
        layout.setContentsMargins(0, 28, 0, 8)
        layout.setSpacing(4)
        name = QLabel(subject_name(subject["name"]))
        name.setProperty("role", "subtitle")
        layout.addWidget(name)
        self.column_layout.addWidget(head)
        self.column_layout.addWidget(self._hairline())

        for topic in self._topics_by_subject[subject["name"]]:
            self._add_all_topic(subject["name"], topic)

    def _add_all_topic(self, subject, topic):
        sections = self._sections_by_topic[(subject, topic)]
        heading = self._topic_heading(topic, len(sections))
        item = self._topic_items[(subject, topic)]
        self._spy.append(
            {
                "label": f"{subject_name(subject)} · {topic}",
                "widget": heading,
                "item": item,
                "block": None,
            }
        )
        self.column_layout.addWidget(heading)
        for number, row in enumerate(sections, start=1):
            self.column_layout.addWidget(self._section_block(number, row))
            if number < len(sections):
                self.column_layout.addSpacing(18)
                self.column_layout.addWidget(self._hairline())
                self.column_layout.addSpacing(18)

    def _section_footer(self):
        row = QHBoxLayout()
        row.setSpacing(10)
        previous = QPushButton(tr("Previous topic"))
        previous.clicked.connect(lambda: self._jump_topic(-1))
        following = QPushButton(tr("Next topic"))
        following.clicked.connect(lambda: self._jump_topic(1))
        self._nav_previous = previous
        self._nav_next = following
        row.addWidget(previous, 0)
        row.addStretch(1)
        row.addWidget(following, 0)
        self._update_topic_nav()
        return row

    def _topic_index(self):
        if not self._mode or self._mode[0] != "topic":
            return -1
        return self._topic_positions.get((self._mode[1], self._mode[2]), -1)

    def _jump_topic(self, step):
        index = self._topic_index()
        if index < 0:
            return
        target = index + step
        if 0 <= target < len(self._topic_keys):
            self._open_topic(*self._topic_keys[target])

    def _update_topic_nav(self):
        if self._nav_previous is None or self._nav_next is None:
            return
        index = self._topic_index()
        self._nav_previous.setEnabled(index > 0)
        self._nav_next.setEnabled(0 <= index < len(self._topic_keys) - 1)

    def _website_url(self):
        if self._mode and self._mode[0] == "topic":
            parts = [self._mode[1], self._mode[2]]
            if 0 <= self._active_index < len(self._spy):
                heading = self._spy[self._active_index].get("label")
                if heading:
                    parts.append(heading)
            return WEBSITE_URL + "#/" + "/".join(
                quote(part, safe="") for part in parts
            )
        if self._mode and self._mode[0] == "all":
            return WEBSITE_URL + "#/all"
        return WEBSITE_URL

    def _open_website(self):
        QDesktopServices.openUrl(QUrl(self._website_url()))

    def _crumbs(self, parts):
        clear_layout(self.crumb_row)
        self._crumb_leaf = None
        for position, (text, callback) in enumerate(parts):
            if position:
                separator = QLabel("›")
                separator.setProperty("muted", True)
                self.crumb_row.addWidget(separator)
            if callback is None:
                leaf = QLabel(text)
                leaf.setProperty("role", "crumbLeaf")
                self._crumb_leaf = leaf
                self.crumb_row.addWidget(leaf)
            else:
                button = QToolButton()
                button.setText(text)
                button.setProperty("crumb", True)
                button.setCursor(Qt.CursorShape.PointingHandCursor)
                button.clicked.connect(lambda _checked=False, slot=callback: slot())
                self.crumb_row.addWidget(button)
        self.crumb_row.addStretch(1)

    # -- scrolling ----------------------------------------------------------
    def _jump_to(self, index):
        if not self._spy:
            names = self._subject_names()
            if 0 <= index < len(names):
                self._open_subject(names[index])
            return
        index = max(0, min(index, len(self._spy) - 1))
        self._scroll_to(self._spy[index]["widget"])

    def _on_scroll(self, value):
        if not self._spy:
            self.progress.setValue(0)
            return
        bar = self.scroll.verticalScrollBar()
        limit = value + 72
        index = 0
        # The spy is in document order, so the first block below the reading
        # line ends the search instead of scanning the whole document.
        for position, entry in enumerate(self._spy):
            top = entry["widget"].mapTo(self.column, QPoint(0, 0)).y()
            if top > limit:
                break
            index = position
        self._activate(index)
        maximum = bar.maximum()
        self.progress.setValue(int(value / maximum * 100) if maximum else 0)

    def _activate(self, index):
        if self._active_index == index:
            return
        if self._active_block is not None:
            self._active_block.set_active(False)
        self._active_index = index
        entry = self._spy[index]
        block = entry.get("block")
        if block is not None:
            block.set_active(True)
        self._active_block = block
        self._mark_active(entry["item"])
        if self._crumb_leaf is not None and (not self._mode or self._mode[0] != "all"):
            self._crumb_leaf.setText(entry["label"])
        self.counter.setText(f"{index + 1:02d} / {len(self._spy):02d}")
        self.strip.set_active(index)

    # -- theme --------------------------------------------------------------
    def apply_theme(self, name):
        self.colors = ThemeManager.palette(name)
        for entry in self._spy:
            block = entry.get("block")
            if block is not None:
                block.update()
        self.tree.viewport().update()
        self.update()
