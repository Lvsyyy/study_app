"""Generate fresh, table-based math questions on demand."""
import json
import math
import random
import secrets
from fractions import Fraction

from database.question_repository import QuestionRepository

from .circuit_diagram import Circuit, Resistor, prune_images, render
from .paths import app_data_dir

DIGITS = "0123456789ABCDEF"
BASE_NAMES = {2: "Binary", 8: "Octal", 10: "Decimal", 16: "Hexadecimal"}
CONVERSION_PAIRS = [(s, t) for s in (2, 8, 10, 16) for t in (2, 8, 10, 16) if s != t]
ELECTRO_TYPES = (
    "electro_ohms_law",
    "electro_power_law",
    "electro_power_resistance",
)
CIRCUIT_TYPES = (
    "circuit_series",
    "circuit_parallel",
    "circuit_mixed",
)
CIRCUIT_RESISTANCES = (10, 12, 15, 20, 24, 30, 40, 50, 60, 100, 120, 200)
CIRCUIT_VOLTAGES = (6, 12, 24, 36, 48, 60, 110, 230)
MATH_QUESTION_TYPES = [
    (f"convert_{source}_{target}", f"{BASE_NAMES[source]} → {BASE_NAMES[target]}")
    for source, target in CONVERSION_PAIRS
] + [
    ("binary_add", "Binary addition"),
    ("binary_subtract", "Binary subtraction"),
    ("binary_multiply", "Binary multiplication · writing method"),
    ("binary_multiply_shift", "Binary multiplication · left shift method"),
    ("binary_divide", "Binary division · writing method"),
]
# The electrical calculations belong to the CS_P subject, not to Math.
ELECTRO_QUESTION_TYPES = [
    ("electro_ohms_law", "Ohm's law · U, R, I"),
    ("electro_power_law", "Power · P, U, I"),
    ("electro_power_resistance", "Power & resistance · P, U, I, R"),
    ("circuit_series", "Series circuit · schematic"),
    ("circuit_parallel", "Parallel circuit · schematic"),
    ("circuit_mixed", "Mixed circuit · schematic"),
]
ELECTRO_MIX = "electro_mix"
ELECTRO_SUBJECT = "CS_P"
ELECTRO_TOPIC = "Elektrotechnik"

MATH_QUESTION_KEYS = tuple(key for key, _label in MATH_QUESTION_TYPES)
ELECTRO_QUESTION_KEYS = tuple(key for key, _label in ELECTRO_QUESTION_TYPES)


def base_string(number, base):
    if number == 0:
        return "0"
    result = ""
    while number:
        number, remainder = divmod(number, base)
        result = DIGITS[remainder] + result
    return result


def base_subscript(base):
    return str(base).translate(str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉"))


# --- Electrical calculations -------------------------------------------------
# The base formulas of the CS_P notes, solved for every variable. Only the
# correct forms appear: P = U²/R and P = I²·R. The circuit laws (series,
# parallel, mixed) and their schematics are deliberately not part of this.

ELECTRO_UNITS = {
    "U": ("V", "Volt"),
    "R": ("Ω", "Ohm"),
    "I": ("A", "Ampere"),
    "P": ("W", "Watt"),
}
VOLTAGES = (2, 4, 5, 6, 8, 10, 12, 15, 16, 20, 24, 25, 30, 40, 48, 50, 60, 100, 120, 230)
RESISTANCES = (1, 2, 4, 6, 8, 10, 12, 16, 20, 24, 25, 30, 40, 50, 60, 100, 120, 200, 230)
CURRENTS = ("0.5", "1", "1.5", "2", "2.5", "3", "4", "5", "6", "8", "10", "12")


def _exact(value):
    """True when the value can be written with at most two decimals."""
    return (value * 100).denominator == 1


def _number(value):
    """Write a fraction as a plain decimal string without trailing zeros."""
    cents = value * 100
    if cents.denominator != 1:
        raise ValueError(f"Value {value} does not fit two decimals")
    cents = cents.numerator
    whole, rest = divmod(abs(cents), 100)
    sign = "-" if cents < 0 else ""
    if rest == 0:
        return f"{sign}{whole}"
    return f"{sign}{whole}.{rest:02d}".rstrip("0")


def _german(value):
    """The same number with the decimal comma used in the question text."""
    return _number(value).replace(".", ",")


def _root(value):
    """The exact square root of a fraction, or None when it is not exact."""
    numerator, denominator = value.numerator, value.denominator
    top, bottom = math.isqrt(numerator), math.isqrt(denominator)
    if top * top == numerator and bottom * bottom == denominator:
        return Fraction(top, bottom)
    return None


def _alternatives(text, unit, long_unit, value):
    """The same answer written with a unit, a comma or an exact prefix.

    The plain number stays the stored answer; everything here is what the
    learner may type instead. The long unit name and an exact milli/kilo form
    are kept, so the no-space form drops out first when the list is full.
    """
    options = [f"{text} {unit}", f"{text}{unit}"]
    if "." in text:
        comma = text.replace(".", ",")
        options.extend((f"{comma} {unit}", f"{comma} {long_unit}"))
    else:
        options.extend((f"{text},0 {unit}", f"{text} {long_unit}"))
    if unit == "A" and value < 1 and (value * 1000).denominator == 1:
        options.append(f"{(value * 1000).numerator} mA")
    if unit in ("V", "W", "Ω") and value >= 1000 and _exact(value / 1000):
        options.append(f"{_number(value / 1000)} k{unit}")
    return list(dict.fromkeys(options))[:5]


def _ohms_triple(rng):
    """A voltage, resistance and current that all three formulas solve exactly."""
    for _attempt in range(400):
        resistance = Fraction(rng.choice(RESISTANCES))
        current = Fraction(rng.choice(CURRENTS))
        voltage = resistance * current
        if 1 <= voltage <= 400 and _exact(voltage):
            return voltage, resistance, current
    return Fraction(24), Fraction(12), Fraction(2)


def _power_triple(rng):
    """A voltage, current and power that P = U · I solves exactly."""
    for _attempt in range(400):
        voltage = Fraction(rng.choice(VOLTAGES))
        current = Fraction(rng.choice(CURRENTS))
        power = voltage * current
        if 2 <= power <= 3000 and _exact(power):
            return voltage, current, power
    return Fraction(230), Fraction(2), Fraction(460)


def _power_resistance_triple(rng):
    """Power with a resistance plus the voltage or the current behind it."""
    for _attempt in range(400):
        if rng.random() < 0.5:
            voltage = Fraction(rng.choice(VOLTAGES))
            resistance = Fraction(rng.choice(RESISTANCES))
            power = voltage * voltage / resistance
            if 1 <= power <= 3000 and _exact(power):
                return "voltage", {"U": voltage, "R": resistance, "P": power}
            continue
        current = Fraction(rng.choice(CURRENTS))
        resistance = Fraction(rng.choice(RESISTANCES))
        power = current * current * resistance
        if Fraction(1, 2) <= power <= 3000 and _exact(power):
            return "current", {"I": current, "R": resistance, "P": power}
    return "voltage", {"U": Fraction(24), "R": Fraction(12), "P": Fraction(48)}


def _question_payload(text, answer, alternatives, difficulty, image=None):
    """The stored fields shared by every generated electrical question."""
    question = {
        "subject_name": ELECTRO_SUBJECT,
        "topic_name": ELECTRO_TOPIC,
        "question_text": text,
        "answer": answer,
        "alt_answers": alternatives,
        "difficulty": difficulty,
    }
    if image is not None:
        question["question_image"] = str(image)
    return question


def _electro_question(target, value, text, difficulty):
    unit, long_unit = ELECTRO_UNITS[target]
    number = _number(value)
    return _question_payload(
        text,
        number,
        _alternatives(number, unit, long_unit, value),
        difficulty,
    )


def _ohms_law_question(rng):
    voltage, resistance, current = _ohms_triple(rng)
    target = rng.choice(("U", "R", "I"))
    if target == "U":
        value = resistance * current
        text = (
            f"Ein Widerstand von {_german(resistance)} Ω wird von "
            f"{_german(current)} A durchflossen. Berechne die Spannung in V."
        )
    elif target == "R":
        value = voltage / current
        text = (
            f"An einem Widerstand liegen {_german(voltage)} V, durch ihn "
            f"fließen {_german(current)} A. Berechne den Widerstand in Ω."
        )
    else:
        value = voltage / resistance
        text = (
            f"Ein Widerstand von {_german(resistance)} Ω liegt an "
            f"{_german(voltage)} V. Berechne die Stromstärke in A."
        )
    return _electro_question(target, value, text, 1)


def _power_law_question(rng):
    voltage, current, power = _power_triple(rng)
    target = rng.choice(("P", "U", "I"))
    if target == "P":
        value = voltage * current
        text = (
            f"Ein Gerät liegt an {_german(voltage)} V und nimmt "
            f"{_german(current)} A auf. Berechne die Leistung in W."
        )
    elif target == "U":
        value = power / current
        text = (
            f"Ein Gerät nimmt {_german(power)} W auf, dabei fließen "
            f"{_german(current)} A. Berechne die Spannung in V."
        )
    else:
        value = power / voltage
        text = (
            f"Ein Gerät nimmt bei {_german(voltage)} V eine Leistung von "
            f"{_german(power)} W auf. Berechne die Stromstärke in A."
        )
    return _electro_question(target, value, text, 1)


def _power_resistance_question(rng):
    for _attempt in range(20):
        kind, values = _power_resistance_triple(rng)
        voltage, current = values.get("U"), values.get("I")
        resistance, power = values["R"], values["P"]
        target = rng.choice(("P", "R", "U" if kind == "voltage" else "I"))

        if target == "P" and kind == "voltage":
            value = voltage * voltage / resistance
            text = (
                f"Ein Widerstand von {_german(resistance)} Ω liegt an "
                f"{_german(voltage)} V. Berechne die Leistung in W."
            )
        elif target == "P":
            value = current * current * resistance
            text = (
                f"Durch einen Widerstand von {_german(resistance)} Ω fließen "
                f"{_german(current)} A. Berechne die Leistung in W."
            )
        elif target == "R" and kind == "voltage":
            value = voltage * voltage / power
            text = (
                f"An einem Widerstand liegen {_german(voltage)} V, er nimmt "
                f"{_german(power)} W auf. Berechne den Widerstand in Ω."
            )
        elif target == "R":
            value = power / (current * current)
            text = (
                f"Ein Widerstand nimmt bei {_german(current)} A eine Leistung "
                f"von {_german(power)} W auf. Berechne den Widerstand in Ω."
            )
        elif target == "U":
            value = _root(power * resistance)
            if value is None:
                continue
            text = (
                f"Ein Widerstand von {_german(resistance)} Ω nimmt "
                f"{_german(power)} W auf. Berechne die Spannung in V."
            )
        else:
            value = _root(power / resistance)
            if value is None:
                continue
            text = (
                f"Ein Widerstand von {_german(resistance)} Ω nimmt "
                f"{_german(power)} W auf. Berechne die Stromstärke in A."
            )

        if value > 0 and _exact(value):
            return _electro_question(target, value, text, 2)

    # Exact by construction: 48 W over 12 Ω is 24 V and 2 A.
    return _electro_question(
        "U",
        Fraction(24),
        "Ein Widerstand von 12 Ω nimmt 48 W auf. Berechne die Spannung in V.",
        2,
    )


def _electro_question_for(question_type, rng):
    if question_type == "electro_ohms_law":
        return _ohms_law_question(rng)
    if question_type == "electro_power_law":
        return _power_law_question(rng)
    return _power_resistance_question(rng)


# --- Circuits ---------------------------------------------------------------
# The three circuit kinds of the CS_P notes. Every question draws its own random
# schematic next to the text, so the values are visible in the picture and the
# answer is still a single number.


def _circuits_dir():
    folder = app_data_dir() / "circuits"
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def _circuit_question(text, unit_key, value, difficulty, circuit):
    folder = _circuits_dir()
    image = render(circuit, folder / f"circuit-{secrets.token_hex(6)}.png")
    prune_images(folder)
    unit, long_unit = ELECTRO_UNITS[unit_key]
    number = _number(value)
    return _question_payload(
        text,
        number,
        _alternatives(number, unit, long_unit, value),
        difficulty,
        image,
    )


def _resistor(label, value):
    return Resistor(label, f"{_german(Fraction(value))} Ω")


def _labels(count):
    return ["R" + base_subscript(position) for position in range(1, count + 1)]


def _parallel_of(values):
    return 1 / sum(1 / value for value in values)


def _finish_circuit(rng, circuit, spec, prefix, tasks, difficulty):
    """Pick one task for the drawn circuit and build its question."""
    unit_key, value, text = rng.choice(tasks)
    return (
        _circuit_question(f"{prefix} {text}", unit_key, value, difficulty, circuit),
        spec,
    )


def _series_circuit(rng):
    for _attempt in range(80):
        count = rng.randint(2, 4)
        values = [Fraction(rng.choice(CIRCUIT_RESISTANCES)) for _ in range(count)]
        total = sum(values)
        voltage = Fraction(rng.choice(CIRCUIT_VOLTAGES))
        current = voltage / total
        labels = _labels(count)

        tasks = [
            ("R", total, "Berechne den Gesamtwiderstand Rges in Ω."),
        ]
        if _exact(current):
            tasks.append(
                ("I", current, "Berechne die Gesamtstromstärke Iges in A.")
            )
        for label, value in zip(labels, values):
            drop = current * value
            if _exact(drop):
                tasks.append(
                    ("U", drop, f"Berechne die Spannung an {label} in V.")
                )

        circuit = Circuit(
            prefix=tuple(_resistor(label, item) for label, item in zip(labels, values)),
            source=f"U = {_german(voltage)} V",
        )
        spec = {
            "total": total,
            "voltage": voltage,
            "current": current,
            "labels": labels,
            "values": values,
        }
        prefix = f"Die Schaltung zeigt {count} Widerstände in Reihe geschaltet."
        return _finish_circuit(rng, circuit, spec, prefix, tasks, 2)

    return _fallback_circuit("circuit_series")


def _parallel_circuit(rng):
    for _attempt in range(200):
        count = rng.randint(2, 3)
        values = [Fraction(rng.choice(CIRCUIT_RESISTANCES)) for _ in range(count)]
        total = _parallel_of(values)
        if not _exact(total):
            continue
        voltage = Fraction(rng.choice(CIRCUIT_VOLTAGES))
        current = voltage / total
        labels = _labels(count)

        tasks = [
            ("R", total, "Berechne den Gesamtwiderstand Rges in Ω."),
        ]
        if _exact(current):
            tasks.append(
                ("I", current, "Berechne die Gesamtstromstärke Iges in A.")
            )
        for label, value in zip(labels, values):
            branch_current = voltage / value
            if _exact(branch_current):
                tasks.append(
                    ("I", branch_current, f"Berechne die Stromstärke durch {label} in A.")
                )

        circuit = Circuit(
            branches=tuple((_resistor(label, item),) for label, item in zip(labels, values)),
            source=f"U = {_german(voltage)} V",
        )
        spec = {
            "total": total,
            "voltage": voltage,
            "current": current,
            "labels": labels,
            "values": values,
        }
        prefix = f"Die Schaltung zeigt {count} Widerstände parallel geschaltet."
        return _finish_circuit(rng, circuit, spec, prefix, tasks, 2)

    return _fallback_circuit("circuit_parallel")


def _mixed_circuit(rng):
    for _attempt in range(200):
        first = Fraction(rng.choice(CIRCUIT_RESISTANCES))
        left_count, right_count = rng.choice(((1, 2), (2, 1), (1, 1), (2, 2)))
        left = [Fraction(rng.choice(CIRCUIT_RESISTANCES)) for _ in range(left_count)]
        right = [Fraction(rng.choice(CIRCUIT_RESISTANCES)) for _ in range(right_count)]
        replacement = _parallel_of([sum(left), sum(right)])
        total = first + replacement
        if not _exact(total) or not _exact(replacement):
            continue
        voltage = Fraction(rng.choice(CIRCUIT_VOLTAGES))
        current = voltage / total
        across = current * replacement
        labels = _labels(1 + left_count + right_count)
        left_labels, right_labels = labels[1:1 + left_count], labels[1 + left_count:]

        tasks = [
            ("R", total, "Berechne den Gesamtwiderstand Rges in Ω."),
        ]
        if _exact(current):
            tasks.append(
                ("I", current, "Berechne die Gesamtstromstärke Iges in A.")
            )
        if _exact(across):
            tasks.append(
                ("U", across, "Berechne die Spannung an der Parallelgruppe in V.")
            )
        members = [(labels[0], first, current)]
        for branch_labels, branch, branch_current in (
            (left_labels, left, across / sum(left)),
            (right_labels, right, across / sum(right)),
        ):
            members.extend(
                (label, value, branch_current)
                for label, value in zip(branch_labels, branch)
            )
        for label, value, branch_current in members[1:]:
            drop = branch_current * value
            if _exact(drop):
                tasks.append(
                    ("U", drop, f"Berechne die Spannung an {label} in V.")
                )

        circuit = Circuit(
            prefix=(_resistor(labels[0], first),),
            branches=(
                tuple(_resistor(label, item) for label, item in zip(left_labels, left)),
                tuple(_resistor(label, item) for label, item in zip(right_labels, right)),
            ),
            source=f"U = {_german(voltage)} V",
        )
        spec = {
            "total": total,
            "voltage": voltage,
            "current": current,
            "replacement": replacement,
            "across": across,
            "prefix": [first],
            "branches": (left, right),
            "labels": labels,
            "values": [first, *left, *right],
        }
        prefix = "Die Schaltung zeigt einen Widerstand in Reihe zu einer Parallelgruppe."
        return _finish_circuit(rng, circuit, spec, prefix, tasks, 3)

    return _fallback_circuit("circuit_mixed")


def _fallback_circuit(question_type):
    """An exact example for the rare case that no random draw fits the decimals."""
    if question_type == "circuit_parallel":
        circuit = Circuit(
            branches=((_resistor("R₁", 20),), (_resistor("R₂", 20),)),
            source="U = 12 V",
        )
        text = (
            "Die Schaltung zeigt 2 Widerstände parallel geschaltet. "
            "Berechne den Gesamtwiderstand Rges in Ω."
        )
        question = _circuit_question(
            text, "R", Fraction(10), 2, circuit,
        )
        return question, {
            "total": Fraction(10),
            "voltage": Fraction(12),
            "current": Fraction(6, 5),
            "values": [Fraction(20), Fraction(20)],
        }

    if question_type == "circuit_mixed":
        circuit = Circuit(
            prefix=(_resistor("R₁", 20),),
            branches=((_resistor("R₂", 60),), (_resistor("R₃", 30), _resistor("R₄", 10))),
            source="U = 24 V",
        )
        text = (
            "Die Schaltung zeigt einen Widerstand in Reihe zu einer Parallelgruppe. "
            "Berechne den Gesamtwiderstand Rges in Ω."
        )
        question = _circuit_question(
            text, "R", Fraction(44), 3, circuit,
        )
        return question, {
            "total": Fraction(44),
            "voltage": Fraction(24),
            "current": Fraction(6, 11),
            "replacement": Fraction(24),
            "across": Fraction(144, 11),
            "values": [Fraction(20), Fraction(60), Fraction(30), Fraction(10)],
        }

    circuit = Circuit(
        prefix=(_resistor("R₁", 10), _resistor("R₂", 20), _resistor("R₃", 30)),
        source="U = 12 V",
    )
    text = (
        "Die Schaltung zeigt 3 Widerstände in Reihe geschaltet. "
        "Berechne den Gesamtwiderstand Rges in Ω."
    )
    question = _circuit_question(
        text, "R", Fraction(60), 2, circuit,
    )
    return question, {
        "total": Fraction(60),
        "voltage": Fraction(12),
        "current": Fraction(1, 5),
        "values": [Fraction(10), Fraction(20), Fraction(30)],
    }


def _circuit_question_for(question_type, rng):
    if question_type == "circuit_series":
        return _series_circuit(rng)[0]
    if question_type == "circuit_parallel":
        return _parallel_circuit(rng)[0]
    return _mixed_circuit(rng)[0]


def _dump_table(payload):
    return json.dumps(payload, ensure_ascii=False)


def _cell_given(value, auto=False):
    cell = {"kind": "given", "value": str(value)}
    if auto:
        cell["auto"] = True
    return cell


def _cell_input(key, accept=None, allowed=None, maxlength=None):
    cell = {"kind": "input", "key": key}
    if accept is not None:
        cell["accept"] = list(accept)
    if allowed is not None:
        cell["allowed"] = allowed
    if maxlength is not None:
        cell["maxlength"] = maxlength
    return cell


def _cell_copy(ref):
    return {"kind": "copy", "ref": ref}


def _cell_mirror(ref):
    return {"kind": "mirror", "ref": ref}


def _row(label, cells, operator=False, accent=False):
    row = {"label": label, "cells": cells}
    if operator:
        row["operator"] = True
    if accent:
        row["accent"] = True
    return row


def _sep(start=None, span=None):
    separator = {"type": "sep"}
    if start is not None and span is not None:
        separator["start"] = start
        separator["span"] = span
    return separator


def _math_payload(spec, answers, prompt=None, equation=None):
    data = dict(spec)
    if prompt is not None:
        data["prompt"] = prompt
    if equation is not None:
        data["equation"] = equation
    answer = {**data, "answers": answers}
    return _dump_table(answer), _dump_table(data)


def table_data(headers, answer_rows, template_rows=None):
    """Store a table schema in the existing text fields without a DB migration."""
    answer = {"headers": headers, "rows": answer_rows}
    template = {
        "headers": headers,
        "rows": template_rows if template_rows is not None else answer_rows,
    }
    return _dump_table(answer), _dump_table(template)


_SUPERSCRIPTS = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def _power_label(base, power):
    return f"{base}{str(power).translate(_SUPERSCRIPTS)}"


def _place_cells(start, cells, columns):
    row = [None] * columns
    for index, cell in enumerate(cells):
        row[start + index] = cell
    return row


def _right_cells(bits, columns, make_cell):
    cells = [None] * columns
    start = columns - len(bits)
    for index, bit in enumerate(bits):
        cells[start + index] = make_cell(bit, start + index)
    return cells


def _shifted_cells(bits, columns, shift, make_cell):
    cells = [None] * columns
    start = columns - shift - len(bits)
    for index, bit in enumerate(bits):
        cells[start + index] = make_cell(bit, start + index)
    return cells


def _input_with_answer(answers, key, bit):
    answers[key] = bit
    return _cell_input(key)


def _decimal_division_spec(number, base, prefix=""):
    rows = []
    answers = {}
    value = number
    while value:
        quotient, remainder = divmod(value, base)
        row_index = len(rows)
        quotient_key = f"{prefix}div-{row_index}-q"
        remainder_key = f"{prefix}div-{row_index}-r"
        quotient_text = str(quotient)
        remainder_text = DIGITS[remainder]
        answers[quotient_key] = quotient_text
        answers[remainder_key] = remainder_text
        rows.append({
            "prefix": f"{value} ÷ {base} =",
            "quotient": _cell_input(
                quotient_key,
                allowed="0123456789",
                maxlength=max(1, len(quotient_text)),
            ),
            "remainder": _cell_input(
                remainder_key,
                allowed=DIGITS[:base],
                maxlength=1,
            ),
        })
        value = quotient

    result = []
    for index, digit in enumerate(base_string(number, base)):
        key = f"{prefix}res-{index}"
        answers[key] = digit
        result.append(_cell_input(key, allowed=DIGITS[:base], maxlength=1))
    spec = {
        "layout": "conversion_division",
        "rows": rows,
        "result_label": "RESULT · READ REMAINDERS FROM BOTTOM TO TOP ↑",
        "result": result,
    }
    return spec, answers


def decimal_division_table(number, base, prompt=None, equation=None):
    spec, answers = _decimal_division_spec(number, base)
    return _math_payload(spec, answers, prompt, equation)


def _positional_spec(number, source, prefix=""):
    digits = base_string(number, source)
    columns = len(digits)
    places = [_power_label(source, columns - index - 1) for index in range(columns)]
    digit_cells = [_cell_given(digit) for digit in digits]
    value_cells = []
    answers = {}
    for index, digit in enumerate(digits):
        power = columns - index - 1
        value = int(digit, source) * source ** power
        key = f"{prefix}wert-{index}"
        answers[key] = str(value)
        value_cells.append(
            _cell_input(
                key,
                allowed="0123456789",
                maxlength=max(1, len(str(value))),
            )
        )
    sum_key = f"{prefix}sum"
    answers[sum_key] = str(number)
    spec = {
        "layout": "positional",
        "columns": columns,
        "wide": True,
        "places": places,
        "rows": [
            _row("Ziffer", digit_cells),
            _row("Wert", value_cells),
            _sep(),
        ],
        "result": {
            "label": "SUMME",
            "cell": _cell_input(
                sum_key,
                allowed="0123456789",
                maxlength=max(1, len(str(number))),
            ),
        },
    }
    return spec, answers


def positional_table(number, source, prompt=None, equation=None):
    spec, answers = _positional_spec(number, source)
    return _math_payload(spec, answers, prompt, equation)


def conversion_table(number, source, target, prompt=None, equation=None):
    if source == 10:
        spec, answers = _decimal_division_spec(number, target)
        return _math_payload(spec, answers, prompt, equation)
    if target == 10:
        spec, answers = _positional_spec(number, source)
        return _math_payload(spec, answers, prompt, equation)

    first_spec, first_answers = _positional_spec(number, source, prefix="t0-")
    second_spec, second_answers = _decimal_division_spec(number, target, prefix="t1-")
    spec = {
        "layout": "conversion_sequence",
        "tables": [
            {
                "title": f"{BASE_NAMES[source]} → Decimal",
                "content": first_spec,
            },
            {
                "title": f"Decimal → {BASE_NAMES[target]}",
                "content": second_spec,
            },
        ],
    }
    return _math_payload(spec, {**first_answers, **second_answers}, prompt, equation)


def _add_columns(aa, bb):
    """Add two equal-width bit strings from the right; return sum and carries."""
    carry = 0
    carry_outs = []
    result_reversed = []
    for left, right in zip(reversed(aa), reversed(bb), strict=True):
        total = int(left) + int(right) + carry
        result_reversed.append(str(total & 1))
        carry = total >> 1
        carry_outs.append(str(carry) if carry else "")
    return "".join(reversed(result_reversed)), carry, carry_outs


def _carry_row(carry_outs, width):
    if not carry_outs:
        return [""] * (width + 1)
    return [carry_outs[-1], *reversed(carry_outs[:-1]), ""]


def _binary_arithmetic_spec(a, b, operator):
    width = max(len(a), len(b))
    aa, bb = a.zfill(width), b.zfill(width)
    columns = width + 1
    places = [_power_label(2, power) for power in range(width, -1, -1)]
    answers = {}

    if operator == "+":
        result_body, carry, carry_outs = _add_columns(aa, bb)
        result = (str(carry) if carry else "") + result_body
        carry_values = _carry_row(carry_outs, width)

        carry_cells = []
        for column in range(width):
            value = carry_values[column]
            key = f"carry-{column}"
            if value:
                answers[key] = value
                carry_cells.append(_cell_input(key))
            else:
                answers[key] = "0"
                carry_cells.append(_cell_input(key, accept=["", "0"]))
        carry_cells.append(None)

        result_cells = _right_cells(
            result,
            columns,
            lambda bit, column: _input_with_answer(
                answers, f"res-{column}", bit
            ),
        )
        rows = [
            _row("", _right_cells(aa, columns, lambda bit, _c: _cell_given(bit))),
            _row(
                "+",
                _right_cells(bb, columns, lambda bit, _c: _cell_given(bit)),
                operator=True,
            ),
            _sep(),
            _row("Übertrag", carry_cells),
            _sep(),
            _row("Ergebnis", result_cells, accent=True),
        ]
    else:
        mask = (1 << width) - 1
        b1 = "".join("1" if bit == "0" else "0" for bit in bb)
        b2 = format((int(b1, 2) + 1) & mask, f"0{width}b")
        final_sum, _carry, _carry_outs = _add_columns(aa, b2)
        one = "0" * (width - 1) + "1"

        def input_row(bits, prefix):
            return _right_cells(
                bits,
                columns,
                lambda bit, column: _input_with_answer(
                    answers, f"{prefix}-{column}", bit
                ),
            )

        rows = [
            _row("", _right_cells(aa, columns, lambda bit, _c: _cell_given(bit))),
            _row(
                "-",
                _right_cells(bb, columns, lambda bit, _c: _cell_given(bit)),
                operator=True,
            ),
            _sep(),
            _row("B1", input_row(b1, "sub-b1")),
            _row(
                "+",
                _right_cells(one, columns, lambda bit, _c: _cell_given(bit)),
                operator=True,
            ),
            _sep(),
            _row("B2", input_row(b2, "sub-b2")),
            _sep(),
            _row("", _right_cells(aa, columns, lambda bit, _c: _cell_given(bit))),
            _row("+", input_row(b2, "sub-addb2"), operator=True),
            _sep(),
            _row("Ergebnis", input_row(final_sum, "sub-res"), accent=True),
        ]

    spec = {
        "layout": "math_grid",
        "columns": columns,
        "places": places,
        "allowed": "01",
        "rows": rows,
    }
    return spec, answers


def binary_arithmetic_table(a, b, operator, prompt=None, equation=None):
    spec, answers = _binary_arithmetic_spec(a, b, operator)
    return _math_payload(spec, answers, prompt, equation)


def _binary_multiplication_spec(a, b, method):
    product = int(a, 2) * int(b, 2)
    columns = max(len(a) + len(b) - 1, product.bit_length())
    product_bits = format(product, f"0{columns}b")
    places = [_power_label(2, power) for power in range(columns - 1, -1, -1)]
    answers = {}

    rows = [
        _row("", _right_cells(a, columns, lambda bit, _c: _cell_given(bit))),
        _row(
            "×",
            _right_cells(b, columns, lambda bit, _c: _cell_given(bit)),
            operator=True,
        ),
        _sep(),
    ]
    if method == "write":
        for row_index, shift in enumerate(range(len(b) - 1, -1, -1)):
            bit = b[-1 - shift]
            partial = (a if bit == "1" else "0" * len(a)) + "0" * shift
            cells = _right_cells(
                partial,
                columns,
                lambda value, column, row_index=row_index: _input_with_answer(
                    answers, f"mw-{row_index}-{column}", value
                ),
            )
            rows.append(_row("+", cells))
    else:
        for shift in range(len(b) - 1, -1, -1):
            if b[-1 - shift] != "1":
                continue
            cells = _shifted_cells(
                a,
                columns,
                shift,
                lambda value, column, shift=shift: _input_with_answer(
                    answers, f"ms-{shift}-{column}", value
                ),
            )
            rows.append(_row(f"<<{shift}", cells, accent=True))

    rows.extend([
        _sep(),
        _row(
            "Ergebnis",
            _right_cells(
                product_bits,
                columns,
                lambda bit, column: _input_with_answer(
                    answers, f"mult-res-{column}", bit
                ),
            ),
            accent=True,
        ),
    ])
    spec = {
        "layout": "math_grid",
        "columns": columns,
        "places": places,
        "allowed": "01",
        "rows": rows,
    }
    return spec, answers


def binary_multiplication_table(a, b, method="write", prompt=None, equation=None):
    """Return answer and template tables for one binary multiplication method."""
    spec, answers = _binary_multiplication_spec(a, b, method)
    return _math_payload(spec, answers, prompt, equation)


def _binary_division_spec(a, b):
    width = len(a)
    divisor_width = len(b)
    columns = width + 1
    helper_width = divisor_width + 1
    divisor = int(b, 2)
    padded = b.zfill(helper_width)
    b1 = "".join("1" if bit == "0" else "0" for bit in padded)
    b2 = format((int(b1, 2) + 1) & ((1 << helper_width) - 1), f"0{helper_width}b")
    one = "0" * (helper_width - 1) + "1"
    answers = {}

    b1_cells = []
    b2_cells = []
    for index in range(helper_width):
        key = f"b1-{index}"
        answers[key] = b1[index]
        b1_cells.append(_cell_input(key))
        key = f"b2-{index}"
        answers[key] = b2[index]
        cell = _cell_input(key)
        cell["sync"] = True
        b2_cells.append(cell)
    helper = {
        "title": "Two's complement helper",
        "divider": b,
        "width": helper_width,
        "rows": [
            _row("B1", b1_cells),
            _row("+", [_cell_given(bit) for bit in one], operator=True),
            _sep(),
            _row("B2", b2_cells),
        ],
    }

    quotient_cells = [None] * columns
    step_rows = []
    starts = range(0, width - divisor_width + 1)
    prefix_cells = [
        _cell_given(bit, auto=True) for bit in a[:divisor_width]
    ]
    prefix_bits = list(a[:divisor_width])

    for step_index, start in enumerate(starts):
        end = start + divisor_width
        if step_index == 0:
            window = [_cell_given("0", auto=True), *prefix_cells]
            value = int(a[:divisor_width], 2)
        else:
            incoming = _cell_given(a[end - 1], auto=True)
            window = [*prefix_cells, incoming]
            value = int("".join(prefix_bits) + a[end - 1], 2)

        quotient_bit = "1" if value >= divisor else "0"
        quotient_key = f"q-{end}"
        answers[quotient_key] = quotient_bit
        quotient_cells[end] = _cell_input(quotient_key)
        step_rows.append(
            _row(f"P{step_index + 1}", _place_cells(start, window, columns))
        )

        last_step = step_index == len(starts) - 1
        if value >= divisor:
            mirrors = [
                _cell_mirror(f"b2-{index}") for index in range(helper_width)
            ]
            step_rows.append(
                _row("+ B2", _place_cells(start, mirrors, columns))
            )
            step_rows.append(_sep(start, helper_width))
            remainder = value - divisor
            remainder_bits = format(remainder, f"0{divisor_width}b")
            if last_step:
                rest_cells = [_cell_given("0", auto=True)]
                for offset, bit in enumerate(remainder_bits):
                    key = f"rest-{start + 1 + offset}"
                    answers[key] = bit
                    rest_cells.append(_cell_input(key))
                step_rows.append(
                    _row(
                        "Rest",
                        _place_cells(start, rest_cells, columns),
                        accent=True,
                    )
                )
            else:
                remainder_cells = []
                remainder_keys = []
                for offset, bit in enumerate(remainder_bits):
                    key = f"r{step_index + 1}-{start + 1 + offset}"
                    answers[key] = bit
                    remainder_keys.append(key)
                    remainder_cells.append(_cell_input(key))
                step_rows.append(
                    _row(
                        f"R{step_index + 1}",
                        _place_cells(
                            start,
                            [_cell_given("0", auto=True), *remainder_cells],
                            columns,
                        ),
                    )
                )
                prefix_cells = [_cell_copy(key) for key in remainder_keys]
                prefix_bits = list(remainder_bits)
        elif last_step:
            remainder_bits = format(value, f"0{divisor_width}b")
            rest_cells = [_cell_given("0", auto=True)]
            for offset, bit in enumerate(remainder_bits):
                key = f"rest-{start + 1 + offset}"
                answers[key] = bit
                rest_cells.append(_cell_input(key))
            step_rows.append(
                _row(
                    "Rest",
                    _place_cells(start, rest_cells, columns),
                    accent=True,
                )
            )
        else:
            prefix_cells = list(window[1:])
            prefix_bits = list(format(value, f"0{divisor_width}b"))

    dividend_cells = [None, *[_cell_given(bit) for bit in a]]
    rows = [
        _row("Quotient", quotient_cells, accent=True),
        _row(f"{b} )", dividend_cells, operator=True),
        *step_rows,
    ]
    places = [""] + [
        _power_label(2, power) for power in range(width - 1, -1, -1)
    ]
    spec = {
        "layout": "math_grid",
        "columns": columns,
        "places": places,
        "allowed": "01",
        "rows": rows,
        "helper": helper,
    }
    return spec, answers


def binary_division_table(a, b, prompt=None, equation=None):
    """Division with the written method and two's-complement helper."""
    spec, answers = _binary_division_spec(a, b)
    return _math_payload(spec, answers, prompt, equation)


def _binary_multiplication_operands(rng):
    for _attempt in range(200):
        first_width = rng.randint(4, 5)
        second_width = rng.randint(2, 4)
        first = rng.randint(1 << (first_width - 1), (1 << first_width) - 1)
        second = rng.randint(1 << (second_width - 1), (1 << second_width) - 1)
        if second.bit_count() >= 2:
            return first, second
    return 10, 12


def _binary_division_operands(rng):
    for _attempt in range(400):
        width = rng.randint(6, 8)
        divisor_width = rng.randint(2, min(4, width - 2))
        first = rng.randint(1 << (width - 1), (1 << width) - 1)
        second = rng.randint(
            1 << (divisor_width - 1), (1 << divisor_width) - 1
        )
        if second < 2 or first <= second:
            continue
        quotient = first // second
        quotient_bits = format(quotient, "b")
        if "1" in quotient_bits and "0" in quotient_bits:
            return first, second
    return 255, 5


class MathQuestionGenerator:
    """Creates and stores a fresh random Math question on demand."""
    def __init__(self, question_repository: QuestionRepository):
        self.questions = question_repository

    def generate_question_id(self, question_type="mix"):
        self.questions.delete_unattempted_generated_math_questions()
        question = self._generate(question_type)
        question["question_type"] = "math_generated"
        return self.questions.add_question(**question)

    def _generate(self, question_type="mix"):
        if question_type == "mix":
            question_type = random.choice(MATH_QUESTION_KEYS)
        elif question_type == ELECTRO_MIX:
            question_type = random.choice(ELECTRO_QUESTION_KEYS)

        if question_type.startswith("convert_"):
            _, source, target = question_type.split("_")
            source, target = int(source), int(target)
            number = random.randint(12, 4095)
            source_value = base_string(number, source)
            prompt = f"Convert to {BASE_NAMES[target].lower()}"
            equation = f"{source_value}<sub>{source}</sub> → ?<sub>{target}</sub>"
            answer, template = conversion_table(
                number, source, target, prompt=prompt, equation=equation
            )
            return {
                "subject_name": "Math",
                "topic_name": "Number Systems",
                "question_text": prompt,
                "answer": answer,
                "answer_template": template,
                "difficulty": 2 if source == 10 or target == 10 else 3,
            }

        if question_type in ELECTRO_TYPES:
            return _electro_question_for(question_type, random)

        if question_type in CIRCUIT_TYPES:
            return _circuit_question_for(question_type, random)

        if question_type in {"binary_multiply", "binary_multiply_shift"}:
            first, second = _binary_multiplication_operands(random)
            a, b = format(first, "b"), format(second, "b")
            method = "write" if question_type == "binary_multiply" else "shift"
            prompt = "Calculate in binary"
            equation = f"{a}<sub>2</sub> × {b}<sub>2</sub>"
            answer, template = binary_multiplication_table(
                a, b, method, prompt=prompt, equation=equation
            )
            return {
                "subject_name": "Math",
                "topic_name": "Binary Arithmetic",
                "question_text": prompt,
                "answer": answer,
                "answer_template": template,
                "difficulty": 2,
            }

        if question_type == "binary_divide":
            first, second = _binary_division_operands(random)
            a, b = format(first, "b"), format(second, "b")
            prompt = "Calculate in binary"
            equation = f"{a}<sub>2</sub> : {b}<sub>2</sub>"
            answer, template = binary_division_table(
                a, b, prompt=prompt, equation=equation
            )
            return {
                "subject_name": "Math",
                "topic_name": "Binary Arithmetic",
                "question_text": prompt,
                "answer": answer,
                "answer_template": template,
                "difficulty": 2,
            }

        if question_type not in {"binary_add", "binary_subtract"}:
            raise ValueError(f"Unknown math question type: {question_type}")

        width = random.randint(4, 8)
        first = random.randint(1 << (width - 1), (1 << width) - 1)
        second = random.randint(1 << (width - 2), (1 << (width - 1)) - 1)
        a, b = format(first, "b"), format(second, "b")
        operator = "+" if question_type == "binary_add" else "-"
        if operator == "-":
            a, b = (a, b) if first >= second else (b, a)
        prompt = "Calculate in binary"
        equation = f"{a}<sub>2</sub> {operator} {b}<sub>2</sub>"
        answer, template = binary_arithmetic_table(
            a, b, operator, prompt=prompt, equation=equation
        )
        return {
            "subject_name": "Math",
            "topic_name": "Binary Arithmetic",
            "question_text": prompt,
            "answer": answer,
            "answer_template": template,
            "difficulty": 2,
        }
