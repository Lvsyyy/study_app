"""Question typing, answer comparison and solution text.

Kept free of Qt so the practice page stays a thin orchestrator and this logic
can be tested directly.
"""
import json

from core.i18n import tr

PAP = "pap"
INTERACTIVE = "interactive"
TABLE = "table"
TEXT = "text"

INTERACTIVE_TYPES = ("multi_select", "ordering", "matching", "table_sort")
MATH_LAYOUTS = (
    "math_grid",
    "conversion_division",
    "positional",
    "conversion_sequence",
)


def parse_answer(raw):
    """Decode a stored answer, returning None when it is not JSON."""
    try:
        return json.loads(raw)
    except (json.JSONDecodeError, TypeError):
        return None


def is_math_layout(data):
    """True when an answer uses the Math grid or conversion layout."""
    return isinstance(data, dict) and data.get("layout") in MATH_LAYOUTS


def has_tables(data):
    """True when an answer is rendered as one or more tables."""
    return isinstance(data, dict) and (
        ("headers" in data and "rows" in data)
        or is_math_layout(data)
        or isinstance(data.get("tables"), list)
    )


def question_mode(question_type, template=None):
    """Pick the answer view for a question, in the same order the page used."""
    if question_type == PAP:
        return PAP
    if question_type in INTERACTIVE_TYPES:
        return INTERACTIVE
    if template is not None and has_tables(template):
        return TABLE
    return TEXT


def format_solution_text(question, data, mode, interactive_kind=None):
    """Build the reference answer shown when the user reveals it."""
    if mode == PAP and isinstance(data, dict):
        return _pap_solution(data)
    if mode == INTERACTIVE and isinstance(data, dict):
        text = _interactive_solution(data, interactive_kind)
        if text is not None:
            return text
    if isinstance(data, dict) and "solution" in data:
        return str(data["solution"])
    return str(question["answer"])


def _pap_solution(data):
    nodes = {node.get("id"): node for node in data.get("nodes", [])}
    lines = [tr("Flowchart blocks:")]
    for node in data.get("nodes", []):
        lines.append(f'- {node.get("type", "Block")}: {node.get("text", "")}')
    lines.extend(("", tr("Connections:")))
    for edge in data.get("edges", []):
        source = nodes.get(edge.get("from"), {})
        target = nodes.get(edge.get("to"), {})
        lines.append(
            f'- {source.get("text", edge.get("from"))} '
            f'--[{edge.get("label", "Normal")}]--> '
            f'{target.get("text", edge.get("to"))}'
        )
    return "\n".join(lines)


def _interactive_solution(data, kind):
    if kind == "multi_select":
        return _choice_solution(data)
    if kind == "ordering":
        return _ordering_solution(data)
    if kind == "matching":
        return _matching_solution(data)
    if kind == "table_sort":
        return _table_sort_solution(data)
    return None


def _choice_solution(data):
    options, correct = data.get("options", []), data.get("correct", [])
    return tr("Correct options:") + "\n" + "\n".join(
        f"✓ {options[index]}"
        for index in correct
        if isinstance(index, int) and 0 <= index < len(options)
    )


def _ordering_solution(data):
    return tr("Correct order:") + "\n" + "\n".join(
        f"{index + 1}. {value}"
        for index, value in enumerate(data.get("items", []))
    )


def _matching_solution(data):
    return tr("Correct matches:") + "\n" + "\n".join(
        f'{pair.get("left", "")}  →  {pair.get("right", "")}'
        for pair in data.get("pairs", [])
    )


def _table_sort_solution(data):
    categories, cards = data.get("categories", []), data.get("cards", [])
    return tr("Correct categories:") + "\n" + "\n".join(
        f"{category}: " + ", ".join(
            str(card.get("text", ""))
            for card in cards
            if str(card.get("category", "")) == str(category)
        )
        for category in categories
    )
