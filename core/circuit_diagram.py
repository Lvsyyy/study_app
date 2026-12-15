"""Draw a resistor circuit as a PNG schematic.

The style follows the course notes: thin black lines on white, every resistor a
labelled rectangle, filled dots at the junctions and the voltage source as two
open terminals on the bottom wire.

A circuit is described by the resistors that sit before and after a parallel
group and by the branches of that group; a series circuit has no branches, a
parallel circuit has no prefix or suffix, and a mixed circuit has both.
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

INK = "#111111"
PAPER = "#ffffff"

BOX_HEIGHT = 54
MIN_BOX_WIDTH = 146
WIRE = 34
LEAD = 28
ROW_SPACING = 110
MARGIN = 44
TOP = 34
LABEL_SIZE = 22
VALUE_SIZE = 16
SOURCE_SIZE = 20
LINE_WIDTH = 2.2
DOT_RADIUS = 5.0
TERMINAL_RADIUS = 5.5


@dataclass(frozen=True)
class Resistor:
    label: str
    value: str


@dataclass(frozen=True)
class Circuit:
    prefix: tuple[Resistor, ...] = ()
    branches: tuple[tuple[Resistor, ...], ...] = ()
    suffix: tuple[Resistor, ...] = ()
    source: str = "U"

    def resistors(self) -> tuple[Resistor, ...]:
        found = list(self.prefix)
        for branch in self.branches:
            found.extend(branch)
        found.extend(self.suffix)
        return tuple(found)


@lru_cache(maxsize=1)
def _qt():
    """The Qt classes, imported on demand so the bank tools stay Qt-free."""
    from PySide6.QtCore import QPointF, QRectF, Qt
    from PySide6.QtGui import (
        QColor,
        QFont,
        QFontMetricsF,
        QGuiApplication,
        QImage,
        QPainter,
        QPen,
    )

    if QGuiApplication.instance() is None:
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        QGuiApplication([])

    return {
        "QPointF": QPointF,
        "QRectF": QRectF,
        "Qt": Qt,
        "QColor": QColor,
        "QFont": QFont,
        "QFontMetricsF": QFontMetricsF,
        "QImage": QImage,
        "QPainter": QPainter,
        "QPen": QPen,
    }


@lru_cache(maxsize=1)
def _fonts():
    """The three fonts and their metrics, built once per process."""
    qt = _qt()
    label_font = qt["QFont"]()
    label_font.setPixelSize(LABEL_SIZE)
    value_font = qt["QFont"]()
    value_font.setPixelSize(VALUE_SIZE)
    source_font = qt["QFont"]()
    source_font.setPixelSize(SOURCE_SIZE)
    return (
        label_font,
        value_font,
        source_font,
        qt["QFontMetricsF"](label_font),
        qt["QFontMetricsF"](value_font),
        qt["QFontMetricsF"](source_font),
    )


def render(circuit: Circuit, path: Path) -> Path:
    """Draw `circuit` into `path` as a PNG and return the path."""
    qt = _qt()
    QPointF, QRectF, Qt = qt["QPointF"], qt["QRectF"], qt["Qt"]
    (
        label_font,
        value_font,
        source_font,
        label_metrics,
        value_metrics,
        source_metrics,
    ) = _fonts()

    widths: dict[Resistor, float] = {}

    def box_width(resistor: Resistor) -> float:
        if resistor not in widths:
            widest = max(
                label_metrics.horizontalAdvance(resistor.label),
                value_metrics.horizontalAdvance(resistor.value),
            )
            widths[resistor] = max(MIN_BOX_WIDTH, widest + 36)
        return widths[resistor]

    def row_width(resistors) -> float:
        if not resistors:
            return 0.0
        return sum(box_width(item) for item in resistors) + WIRE * (len(resistors) - 1)

    # -- layout ------------------------------------------------------------
    prefix_width = row_width(circuit.prefix)
    suffix_width = row_width(circuit.suffix)
    branch_widths = [row_width(branch) for branch in circuit.branches]
    span = max(branch_widths, default=0.0)

    x = MARGIN + LEAD
    prefix_x = x
    x += prefix_width
    if circuit.branches:
        split_x = x + WIRE
        branch_left = split_x + WIRE
        join_x = branch_left + span + WIRE
        x = join_x
    else:
        split_x = join_x = None
        branch_left = 0.0
    if circuit.suffix:
        x += WIRE
    suffix_x = x
    x += suffix_width
    content_right = x
    right_x = content_right + LEAD

    count = len(circuit.branches)
    rows = [
        (index - (count - 1) / 2) * ROW_SPACING for index in range(count)
    ]
    reach = max((abs(offset) for offset in rows), default=0.0)
    mid_y = TOP + BOX_HEIGHT / 2 + reach
    bottom_y = mid_y + reach + BOX_HEIGHT / 2 + 104

    width = right_x + MARGIN
    height = bottom_y + 72

    # -- painting ----------------------------------------------------------
    image = qt["QImage"](int(round(width)), int(round(height)), qt["QImage"].Format.Format_ARGB32)
    image.fill(qt["QColor"](PAPER))
    painter = qt["QPainter"](image)
    painter.setRenderHint(qt["QPainter"].RenderHint.Antialiasing, True)
    painter.setRenderHint(qt["QPainter"].RenderHint.TextAntialiasing, True)

    ink = qt["QColor"](INK)
    pen = qt["QPen"](ink, LINE_WIDTH)
    pen.setJoinStyle(Qt.PenJoinStyle.MiterJoin)
    painter.setPen(pen)
    painter.setBrush(Qt.BrushStyle.NoBrush)

    def line(x1: float, y1: float, x2: float, y2: float) -> None:
        painter.drawLine(QPointF(x1, y1), QPointF(x2, y2))

    def wire_row(resistors, start_x: float, y: float) -> float:
        """Draw one horizontal row of boxes and return the x after the last one."""
        cursor = start_x
        for index, resistor in enumerate(resistors):
            box = box_width(resistor)
            if index:
                line(cursor - WIRE, y, cursor, y)
            rect = QRectF(cursor, y - BOX_HEIGHT / 2, box, BOX_HEIGHT)
            painter.setBrush(qt["QColor"](PAPER))
            painter.drawRect(rect)
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setFont(label_font)
            painter.drawText(
                QRectF(rect.left(), rect.top() + 5, rect.width(), 26),
                Qt.AlignmentFlag.AlignCenter,
                resistor.label,
            )
            painter.setFont(value_font)
            painter.drawText(
                QRectF(rect.left(), rect.top() + 28, rect.width(), 20),
                Qt.AlignmentFlag.AlignCenter,
                resistor.value,
            )
            cursor += box + WIRE
        return cursor - WIRE

    # outer wires: the left lead, the right lead and the path down to the source
    line(MARGIN, mid_y, prefix_x if circuit.prefix else split_x, mid_y)
    line(MARGIN, mid_y, MARGIN, bottom_y)
    line(right_x, mid_y, right_x, bottom_y)

    if circuit.prefix:
        end = wire_row(circuit.prefix, prefix_x, mid_y)
        line(end, mid_y, split_x if circuit.branches else right_x, mid_y)

    if circuit.branches:
        branch_tops = [mid_y + offset for offset in rows]
        line(split_x, min(branch_tops + [mid_y]), split_x, max(branch_tops + [mid_y]))
        line(join_x, min(branch_tops + [mid_y]), join_x, max(branch_tops + [mid_y]))
        painter.setBrush(ink)
        for dot_x in (split_x, join_x):
            painter.drawEllipse(QPointF(dot_x, mid_y), DOT_RADIUS, DOT_RADIUS)
        painter.setBrush(Qt.BrushStyle.NoBrush)

        for branch, row_y, row_w in zip(circuit.branches, branch_tops, branch_widths):
            start = branch_left + (span - row_w) / 2
            line(split_x, row_y, start, row_y)
            end = wire_row(branch, start, row_y)
            line(end, row_y, join_x, row_y)

        if not circuit.suffix:
            line(join_x, mid_y, right_x, mid_y)

    if circuit.suffix:
        end = wire_row(circuit.suffix, suffix_x, mid_y)
        line(end, mid_y, right_x, mid_y)
    elif not circuit.branches:
        line(content_right, mid_y, right_x, mid_y)

    # voltage source: the bottom wire is interrupted by two open terminals
    centre = (MARGIN + right_x) / 2
    gap = 10.0
    line(MARGIN, bottom_y, centre - gap, bottom_y)
    line(centre + gap, bottom_y, right_x, bottom_y)
    painter.setBrush(qt["QColor"](PAPER))
    for terminal_x in (centre - gap, centre + gap):
        painter.drawEllipse(QPointF(terminal_x, bottom_y), TERMINAL_RADIUS, TERMINAL_RADIUS)
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.setFont(source_font)
    label_width = source_metrics.horizontalAdvance(circuit.source) + 40
    painter.drawText(
        QRectF(centre - label_width / 2, bottom_y + 12, label_width, 34),
        Qt.AlignmentFlag.AlignCenter,
        circuit.source,
    )

    painter.end()

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(str(path), "PNG")
    return path


def prune_images(folder: Path, keep: int = 240) -> None:
    """Delete the oldest generated schematics once the folder grows too large."""
    folder = Path(folder)
    if not folder.is_dir():
        return
    files = list(folder.glob("circuit-*.png"))
    if len(files) <= keep:
        return
    files.sort(key=lambda item: item.stat().st_mtime)
    for old in files[:-keep]:
        try:
            old.unlink()
        except OSError:
            pass
