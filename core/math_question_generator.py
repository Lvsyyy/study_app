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


def _question_payload(text, answer, alternatives, hint, difficulty, image=None):
    """The stored fields shared by every generated electrical question."""
    question = {
        "subject_name": ELECTRO_SUBJECT,
        "topic_name": ELECTRO_TOPIC,
        "question_text": text,
        "answer": answer,
        "alt_answers": alternatives,
        "hint": hint,
        "difficulty": difficulty,
    }
    if image is not None:
        question["question_image"] = str(image)
    return question


def _electro_question(target, value, text, hint, difficulty):
    unit, long_unit = ELECTRO_UNITS[target]
    number = _number(value)
    return _question_payload(
        text,
        number,
        _alternatives(number, unit, long_unit, value),
        hint,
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
        hint = "Nutze U = R · I."
    elif target == "R":
        value = voltage / current
        text = (
            f"An einem Widerstand liegen {_german(voltage)} V, durch ihn "
            f"fließen {_german(current)} A. Berechne den Widerstand in Ω."
        )
        hint = "Nutze R = U / I."
    else:
        value = voltage / resistance
        text = (
            f"Ein Widerstand von {_german(resistance)} Ω liegt an "
            f"{_german(voltage)} V. Berechne die Stromstärke in A."
        )
        hint = "Nutze I = U / R."
    return _electro_question(target, value, text, hint, 1)


def _power_law_question(rng):
    voltage, current, power = _power_triple(rng)
    target = rng.choice(("P", "U", "I"))
    if target == "P":
        value = voltage * current
        text = (
            f"Ein Gerät liegt an {_german(voltage)} V und nimmt "
            f"{_german(current)} A auf. Berechne die Leistung in W."
        )
        hint = "Nutze P = U · I."
    elif target == "U":
        value = power / current
        text = (
            f"Ein Gerät nimmt {_german(power)} W auf, dabei fließen "
            f"{_german(current)} A. Berechne die Spannung in V."
        )
        hint = "Nutze U = P / I."
    else:
        value = power / voltage
        text = (
            f"Ein Gerät nimmt bei {_german(voltage)} V eine Leistung von "
            f"{_german(power)} W auf. Berechne die Stromstärke in A."
        )
        hint = "Nutze I = P / U."
    return _electro_question(target, value, text, hint, 1)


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
            hint = "Nutze P = U² / R."
        elif target == "P":
            value = current * current * resistance
            text = (
                f"Durch einen Widerstand von {_german(resistance)} Ω fließen "
                f"{_german(current)} A. Berechne die Leistung in W."
            )
            hint = "Nutze P = I² · R."
        elif target == "R" and kind == "voltage":
            value = voltage * voltage / power
            text = (
                f"An einem Widerstand liegen {_german(voltage)} V, er nimmt "
                f"{_german(power)} W auf. Berechne den Widerstand in Ω."
            )
            hint = "Nutze R = U² / P."
        elif target == "R":
            value = power / (current * current)
            text = (
                f"Ein Widerstand nimmt bei {_german(current)} A eine Leistung "
                f"von {_german(power)} W auf. Berechne den Widerstand in Ω."
            )
            hint = "Nutze R = P / I²."
        elif target == "U":
            value = _root(power * resistance)
            if value is None:
                continue
            text = (
                f"Ein Widerstand von {_german(resistance)} Ω nimmt "
                f"{_german(power)} W auf. Berechne die Spannung in V."
            )
            hint = "Nutze U = √(P · R)."
        else:
            value = _root(power / resistance)
            if value is None:
                continue
            text = (
                f"Ein Widerstand von {_german(resistance)} Ω nimmt "
                f"{_german(power)} W auf. Berechne die Stromstärke in A."
            )
            hint = "Nutze I = √(P / R)."

        if value > 0 and _exact(value):
            return _electro_question(target, value, text, hint, 2)

    # Exact by construction: 48 W over 12 Ω is 24 V and 2 A.
    return _electro_question(
        "U",
        Fraction(24),
        "Ein Widerstand von 12 Ω nimmt 48 W auf. Berechne die Spannung in V.",
        "Nutze U = √(P · R).",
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


def _circuit_question(text, hint, unit_key, value, difficulty, circuit):
    folder = _circuits_dir()
    image = render(circuit, folder / f"circuit-{secrets.token_hex(6)}.png")
    prune_images(folder)
    unit, long_unit = ELECTRO_UNITS[unit_key]
    number = _number(value)
    return _question_payload(
        text,
        number,
        _alternatives(number, unit, long_unit, value),
        hint,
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
    unit_key, value, text, hint = rng.choice(tasks)
    return (
        _circuit_question(f"{prefix} {text}", hint, unit_key, value, difficulty, circuit),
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
            ("R", total, "Berechne den Gesamtwiderstand Rges in Ω.",
             "In der Reihenschaltung addieren sich die Widerstände: Rges = R₁ + R₂ + …"),
        ]
        if _exact(current):
            tasks.append(
                ("I", current, "Berechne die Gesamtstromstärke Iges in A.",
                 "Berechne zuerst Rges; für die Stromstärke gilt Iges = U / Rges.")
            )
        for label, value in zip(labels, values):
            drop = current * value
            if _exact(drop):
                tasks.append(
                    ("U", drop, f"Berechne die Spannung an {label} in V.",
                     "Die Stromstärke ist an jeder Stelle gleich; nutze U = R · I.")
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
            ("R", total, "Berechne den Gesamtwiderstand Rges in Ω.",
             "Für die Parallelschaltung gilt 1/Rges = 1/R₁ + 1/R₂ + …"),
        ]
        if _exact(current):
            tasks.append(
                ("I", current, "Berechne die Gesamtstromstärke Iges in A.",
                 "An jedem Zweig liegt die volle Spannung; Iges = I₁ + I₂ + …")
            )
        for label, value in zip(labels, values):
            branch_current = voltage / value
            if _exact(branch_current):
                tasks.append(
                    ("I", branch_current, f"Berechne die Stromstärke durch {label} in A.",
                     "An jedem Zweig liegt die volle Spannung; nutze I = U / R.")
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
            ("R", total, "Berechne den Gesamtwiderstand Rges in Ω.",
             "Berechne zuerst den Ersatzwiderstand der Parallelgruppe, dann Rges = R₁ + Rp."),
        ]
        if _exact(current):
            tasks.append(
                ("I", current, "Berechne die Gesamtstromstärke Iges in A.",
                 "Rges berechnen, dann Iges = U / Rges.")
            )
        if _exact(across):
            tasks.append(
                ("U", across, "Berechne die Spannung an der Parallelgruppe in V.",
                 "U_p = Iges · Rp mit dem Ersatzwiderstand der Parallelgruppe.")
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
                    ("U", drop, f"Berechne die Spannung an {label} in V.",
                     "Teilstrom im Zweig = U_p / R des Zweigs; dann U = R · I.")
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
            text, "Für die Parallelschaltung gilt 1/Rges = 1/R₁ + 1/R₂.",
            "R", Fraction(10), 2, circuit,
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
            text,
            "Berechne zuerst den Ersatzwiderstand der Parallelgruppe, dann Rges = R₁ + Rp.",
            "R", Fraction(44), 3, circuit,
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
        text, "In der Reihenschaltung addieren sich die Widerstände: Rges = R₁ + R₂ + …",
        "R", Fraction(60), 2, circuit,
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


def _table_payload(headers, answer_rows, template_rows=None):
    """The answer and template tables as dictionaries, before JSON encoding."""
    answer = {"headers": headers, "rows": answer_rows}
    template = {
        "headers": headers,
        "rows": template_rows if template_rows is not None else answer_rows,
    }
    return answer, template


def _dump_table(payload):
    return json.dumps(payload, ensure_ascii=False)


def table_data(headers, answer_rows, template_rows=None):
    """Store a table schema in the existing text fields without a DB migration."""
    answer, template = _table_payload(headers, answer_rows, template_rows)
    return _dump_table(answer), _dump_table(template)


def _decimal_division_payload(number, base):
    answer_rows, template_rows = [], []
    value, accumulated = number, ""
    while value:
        quotient, remainder = divmod(value, base)
        digit = DIGITS[remainder]
        accumulated = digit + accumulated
        answer_rows.append([f"{value} / {base} = {quotient}", digit, accumulated])
        template_rows.append(["", "", ""])
        value = quotient
    return _table_payload(["Rechnung", "R", "GQ"], answer_rows, template_rows)


def decimal_division_table(number, base):
    answer, template = _decimal_division_payload(number, base)
    return _dump_table(answer), _dump_table(template)


def _positional_payload(number, source):
    digits = base_string(number, source)
    answer_rows, template_rows = [], []
    for index, digit in enumerate(digits):
        power = len(digits) - index - 1
        value = int(digit, source) * source ** power
        answer_rows.append(
            [digit, f"{source}^{power}", f"{int(digit, source)} × {source}^{power}", str(value)]
        )
        template_rows.append([digit, f"{source}^{power}", "", ""])
    answer_rows.append(["", "", "Summe", str(number)])
    template_rows.append(["", "", "Summe", ""])
    return _table_payload(
        ["Ziffer", "Stellenwert", "Rechnung", "Ergebnis"], answer_rows, template_rows
    )


def positional_table(number, source):
    answer, template = _positional_payload(number, source)
    return _dump_table(answer), _dump_table(template)


def conversion_table(number, source, target):
    if source == 10:
        return decimal_division_table(number, target)
    if target == 10:
        return positional_table(number, source)

    first_answer, first_template = _positional_payload(number, source)
    second_answer, second_template = _decimal_division_payload(number, target)
    return (
        json.dumps(
            {
                "tables": [
                    {"title": f"{BASE_NAMES[source]} → Decimal", **first_answer},
                    {"title": f"Decimal → {BASE_NAMES[target]}", **second_answer},
                ]
            },
            ensure_ascii=False,
        ),
        json.dumps(
            {
                "tables": [
                    {"title": f"{BASE_NAMES[source]} → Decimal", **first_template},
                    {"title": f"Decimal → {BASE_NAMES[target]}", **second_template},
                ]
            },
            ensure_ascii=False,
        ),
    )


def _binary_layout_row(label, bits, width):
    """Align a bit string under the operand columns, including an overflow column."""
    bits = bits[-(width + 1):].rjust(width + 1)
    return [label, *[bit if bit.strip() else "" for bit in bits]]


def _binary_separator(width):
    return ["__SEPARATOR__", *[""] * (width + 1)]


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


def binary_arithmetic_table(a, b, operator):
    width = max(len(a), len(b))
    aa, bb = a.zfill(width), b.zfill(width)
    answer_rows, template_rows = [], []

    if operator == "+":
        result_body, carry, carry_outs = _add_columns(aa, bb)
        result = (str(carry) if carry else "") + result_body
        carry_row = _carry_row(carry_outs, width)

        answer_rows.extend([
            _binary_layout_row("", aa, width),
            _binary_layout_row("+", bb, width),
            _binary_separator(width),
            ["", *carry_row],
            _binary_separator(width),
            _binary_layout_row("Ergebnis", result, width),
        ])
        template_rows.extend([
            _binary_layout_row("", aa, width),
            _binary_layout_row("+", bb, width),
            _binary_separator(width),
            ["", *[""] * (width + 1)],
            _binary_separator(width),
            _binary_layout_row("Ergebnis", "", width),
        ])
    else:
        # Subtraction is shown using the two's-complement method:
        # invert B (B1), add one (B2), then add A + B2.
        mask = (1 << width) - 1
        b1 = "".join("1" if bit == "0" else "0" for bit in bb)
        b2_value = ((int(b1, 2) + 1) & mask)
        b2 = format(b2_value, f"0{width}b")

        # Two's-complement subtraction discards the final carry-out.
        final_sum, _carry, carry_outs = _add_columns(aa, b2)
        carry_row = _carry_row(carry_outs, width)
        one = "0" * (width - 1) + "1"

        answer_rows.extend([
            _binary_layout_row("", aa, width),
            _binary_layout_row("-", bb, width),
            _binary_separator(width),
            _binary_layout_row("B1", b1, width),
            _binary_layout_row("+", one, width),
            _binary_separator(width),
            _binary_layout_row("B2", b2, width),
            _binary_separator(width),
            _binary_layout_row("", aa, width),
            _binary_layout_row("+", b2, width),
            _binary_separator(width),
            ["", *carry_row],
            _binary_separator(width),
            _binary_layout_row("Ergebnis", final_sum, width),
        ])
        template_rows.extend([
            _binary_layout_row("", aa, width),
            _binary_layout_row("-", bb, width),
            _binary_separator(width),
            _binary_layout_row("B1", "", width),
            _binary_layout_row("+", one, width),
            _binary_separator(width),
            _binary_layout_row("B2", "", width),
            _binary_separator(width),
            _binary_layout_row("", aa, width),
            _binary_layout_row("+", "", width),
            _binary_separator(width),
            ["", *[""] * (width + 1)],
            _binary_separator(width),
            _binary_layout_row("Ergebnis", "", width),
        ])

    headers = ["__binary_layout__", *[""] * (width + 2)]
    return table_data(headers, answer_rows, template_rows)


def _binary_shifted_row(label, bits, shift, columns, blank_bits=False):
    """Show a raw bit string at its left-shifted column position."""
    cells = [" "] * columns
    start = columns - shift - len(bits)
    for index, bit in enumerate(bits):
        cells[start + index] = "" if blank_bits else bit
    return [label, *cells]


def _binary_value_row(label, bits, width, blank_bits=False):
    """Right-align a value and lock the columns it does not reach."""
    columns = width + 1
    bits = bits[-columns:]
    cells = [" "] * (columns - len(bits))
    cells.extend("" if blank_bits else bit for bit in bits)
    return [label, *cells]


def _binary_multiplication_table(a, b, method):
    """Multiplication as written long multiplication or as left-shifted rows."""
    product = int(a, 2) * int(b, 2)
    columns = max(len(a) + len(b) - 1, product.bit_length())
    width = columns - 1
    product_bits = format(product, f"0{columns}b")

    answer_rows = [
        _binary_layout_row("", a, width),
        _binary_layout_row("×", b, width),
        _binary_separator(width),
    ]
    template_rows = [
        _binary_layout_row("", a, width),
        _binary_layout_row("×", b, width),
        _binary_separator(width),
    ]
    if method == "write":
        for index, shift in enumerate(range(len(b) - 1, -1, -1)):
            bit = b[-1 - shift]
            partial = (a if bit == "1" else "0" * len(a)) + "0" * shift
            label = "" if index == 0 else "+"
            answer_rows.append(_binary_value_row(label, partial, width))
            template_rows.append(
                _binary_value_row(label, partial, width, blank_bits=True)
            )
    else:
        for shift in range(len(b) - 1, -1, -1):
            if b[-1 - shift] == "1":
                label = f"<<{shift}"
                answer_rows.append(
                    _binary_shifted_row(label, a, shift, columns)
                )
                template_rows.append(
                    _binary_shifted_row(label, a, shift, columns, blank_bits=True)
                )

    answer_rows.extend([
        _binary_separator(width),
        _binary_layout_row("Ergebnis", product_bits, width),
    ])
    template_rows.extend([
        _binary_separator(width),
        _binary_layout_row("Ergebnis", "", width),
    ])

    headers = ["__binary_layout__", *[""] * (width + 2)]
    return table_data(headers, answer_rows, template_rows)


def binary_multiplication_table(a, b, method="write"):
    """Return answer and template tables for one binary multiplication method."""
    return _binary_multiplication_table(a, b, method)


def _binary_division_steps(a, b, width):
    """Run binary long division and return each two's-complement subtraction."""
    divisor = int(b, 2)
    remainder = 0
    steps = []
    for bit in a:
        remainder = (remainder << 1) | int(bit)
        if remainder >= divisor:
            before = remainder
            remainder -= divisor
            steps.append((
                format(before, f"0{width}b"),
                format(remainder, f"0{width}b"),
            ))
    quotient = int(a, 2) // divisor
    remainder = int(a, 2) % divisor
    return (
        format(quotient, f"0{width}b"),
        format(remainder, f"0{width}b"),
        steps,
    )


def binary_division_table(a, b):
    """Division with two's-complement subtractions in a binary table."""
    width = max(len(a), len(b))
    bb = b.zfill(width)
    mask = (1 << width) - 1
    b1 = "".join("1" if bit == "0" else "0" for bit in bb)
    b2 = format((int(b1, 2) + 1) & mask, f"0{width}b")
    one = "0" * (width - 1) + "1"
    quotient, remainder, steps = _binary_division_steps(a, b, width)

    answer_rows = [
        _binary_layout_row("", a, width),
        _binary_layout_row(":", bb, width),
        _binary_separator(width),
        _binary_layout_row("B1", b1, width),
        _binary_layout_row("+", one, width),
        _binary_separator(width),
        _binary_layout_row("B2", b2, width),
        _binary_separator(width),
    ]
    template_rows = [
        _binary_layout_row("", a, width),
        _binary_layout_row(":", bb, width),
        _binary_separator(width),
        _binary_layout_row("B1", "", width),
        _binary_layout_row("+", one, width),
        _binary_separator(width),
        _binary_layout_row("B2", "", width),
        _binary_separator(width),
    ]
    for index, (before, after) in enumerate(steps, start=1):
        answer_rows.extend([
            _binary_layout_row(f"P{index}", before, width),
            _binary_layout_row("+", b2, width),
            _binary_separator(width),
            _binary_layout_row(f"R{index}", after, width),
            _binary_separator(width),
        ])
        template_rows.extend([
            _binary_layout_row(f"P{index}", "", width),
            _binary_layout_row("+", "", width),
            _binary_separator(width),
            _binary_layout_row(f"R{index}", "", width),
            _binary_separator(width),
        ])

    answer_rows.extend([
        _binary_layout_row("Quotient", quotient, width),
        _binary_layout_row("Rest", remainder, width),
    ])
    template_rows.extend([
        _binary_layout_row("Quotient", "", width),
        _binary_layout_row("Rest", "", width),
    ])

    headers = ["__binary_layout__", *[""] * (width + 2)]
    return table_data(headers, answer_rows, template_rows)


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
        width = rng.randint(4, 5)
        first = rng.randint(1 << (width - 1), (1 << width) - 1)
        second_width = rng.randint(2, max(2, width - 1))
        second = rng.randint(1 << (second_width - 1), (1 << second_width) - 1)
        if second < 2 or first <= second:
            continue
        quotient = first // second
        if 1 <= quotient.bit_count() <= 3:
            return first, second
    return 10, 9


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
            answer, template = conversion_table(number, source, target)
            two_steps = source != 10 and target != 10
            suffix = (
                " First convert to decimal, then to the target base. Complete both tables."
                if two_steps
                else " Complete the table."
            )
            return {
                "subject_name": "Math",
                "topic_name": "Number Systems",
                "question_text": (
                    f"Convert {source_value}₍{base_subscript(source)}₎ from {BASE_NAMES[source]} "
                    f"to {BASE_NAMES[target]}." + suffix
                ),
                "answer": answer,
                "answer_template": template,
                "hint": "Complete each row, then read the final result in the target base.",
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
            answer, template = binary_multiplication_table(a, b, method)
            method_text = (
                "the writing method" if method == "write" else "the left shift method"
            )
            hint = (
                "Write a partial product for each bit of the second number, then add the rows."
                if method == "write"
                else "Write the first number shifted left for each 1 bit of the second number, then add the rows."
            )
            return {
                "subject_name": "Math",
                "topic_name": "Binary Arithmetic",
                "question_text": (
                    f"Calculate in binary: {a}₂ × {b}₂. "
                    f"Complete the table with {method_text}."
                ),
                "answer": answer,
                "answer_template": template,
                "hint": hint,
                "difficulty": 2,
            }

        if question_type == "binary_divide":
            first, second = _binary_division_operands(random)
            a, b = format(first, "b"), format(second, "b")
            answer, template = binary_division_table(a, b)
            return {
                "subject_name": "Math",
                "topic_name": "Binary Arithmetic",
                "question_text": (
                    f"Calculate in binary: {a}₂ : {b}₂. "
                    "Complete the table with the writing method."
                ),
                "answer": answer,
                "answer_template": template,
                "hint": (
                    "Compare each part of the dividend with the divisor. If it fits, "
                    "add the two's complement and write 1 in the quotient; otherwise "
                    "write 0 and bring down the next bit."
                ),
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
        answer, template = binary_arithmetic_table(a, b, operator)
        return {
            "subject_name": "Math",
            "topic_name": "Binary Arithmetic",
            "question_text": f"Calculate in binary: {a}₂ {operator} {b}₂. Complete the table.",
            "answer": answer,
            "answer_template": template,
            "hint": "Work from the rightmost bit to the left, one column at a time.",
            "difficulty": 2,
        }
