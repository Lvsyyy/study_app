"""The CS_P basics: electrical quantities, prefixes and the basic formulas.

Written from the CS_P notes on electrical basics and Ohm's law. Each entry is a
claim about a unit, never a question; a gap is marked with %%markers%% and
stored as its own field.

Only facts live here. The calculation items and the circuit diagrams of the
series, parallel and mixed circuits are a separate exercise and do not belong to
this module.
"""
from __future__ import annotations

from core.question_engine import (
    ROLE_DEFINITION,
    ROLE_EXAMPLE,
    ROLE_MERKMAL,
    ROLE_TASK,
)

from .statement_spec import S, ST, T, U

CS_P_BASIS = (
    T(
        "Elektrische Grundbasis",
        (
            ST(
                "Elektrische Größen",
                (
                    U(
                        "Stromstärke",
                        [
                            S("Die %%Stromstärke%% gibt an, wie viel elektrische Ladung pro Sekunde durch einen Leiter fließt.", ROLE_DEFINITION),
                            S("Pro Sekunde tritt dabei eine bestimmte Ladungsmenge durch den Leiterquerschnitt.", ROLE_TASK, key="Bedeutung"),
                            S("Gemessen wird die Größe in der Einheit Ampere, abgekürzt mit dem Buchstaben A.", ROLE_MERKMAL, key="Einheit"),
                            S("Im Formelzeichen steht ein großes I für diese elektrische Größe.", ROLE_MERKMAL, key="Formelzeichen"),
                        ],
                    ),
                    U(
                        "Spannung",
                        [
                            S("Die %%Spannung%% beschreibt den Unterschied der elektrischen Ladung zwischen zwei Punkten.", ROLE_DEFINITION),
                            S("Sie drückt das Bestreben aus, Ladung von einem Punkt zum anderen zu bewegen.", ROLE_TASK, key="Bedeutung"),
                            S("Die Größe wird in der Einheit Volt gemessen und mit dem Buchstaben V abgekürzt.", ROLE_MERKMAL, key="Einheit"),
                            S("Im Formelzeichen steht ein großes U für diese elektrische Größe.", ROLE_MERKMAL, key="Formelzeichen"),
                        ],
                    ),
                    U(
                        "Widerstand",
                        [
                            S("Der %%Widerstand%% beschreibt, wie stark ein Bauteil den elektrischen Strom behindert.", ROLE_DEFINITION),
                            S("Er widersetzt sich dem Fluss der Ladungsträger durch einen Leiter.", ROLE_TASK, key="Bedeutung"),
                            S("Die Größe wird in der Einheit Ohm gemessen und mit dem Buchstaben Ω abgekürzt.", ROLE_MERKMAL, key="Einheit"),
                            S("Im Formelzeichen steht ein großes R für diese elektrische Größe.", ROLE_MERKMAL, key="Formelzeichen"),
                        ],
                    ),
                    U(
                        "Leistung",
                        [
                            S("Die %%Leistung%% gibt an, wie viel elektrische Energie pro Sekunde umgesetzt wird.", ROLE_DEFINITION),
                            S("Sie beschreibt die in einer bestimmten Zeit anfallende Menge an Energie.", ROLE_TASK, key="Bedeutung"),
                            S("Die Größe wird in der Einheit Watt gemessen und mit dem Buchstaben W abgekürzt.", ROLE_MERKMAL, key="Einheit"),
                            S("Im Formelzeichen steht ein großes P für diese elektrische Größe.", ROLE_MERKMAL, key="Formelzeichen"),
                        ],
                    ),
                ),
            ),
            ST(
                "Vorsätze",
                (
                    U(
                        "Mega",
                        [
                            S("Das %%Mega%% steht als Vorsatz für den Faktor einer Million.", ROLE_DEFINITION),
                            S("Vor der Einheit bedeutet der Vorsatz die Zahl mit sechs Nullen.", ROLE_TASK),
                            S("Als Kürzel dient der große Buchstabe M vor der jeweiligen Einheit.", ROLE_MERKMAL),
                            S("Ein Widerstand von einem Megaohm entspricht einer Million Ohm.", ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Kilo",
                        [
                            S("Das %%Kilo%% steht als Vorsatz für den Faktor tausend.", ROLE_DEFINITION),
                            S("Vor der Einheit bedeutet der Vorsatz die Zahl mit drei Nullen.", ROLE_TASK),
                            S("Als Kürzel dient der kleine Buchstabe k vor der jeweiligen Einheit.", ROLE_MERKMAL),
                            S("Eine Leistung von einem Kilowatt entspricht genau tausend Watt.", ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Milli",
                        [
                            S("Das %%Milli%% steht als Vorsatz für den Faktor eines Tausendstels.", ROLE_DEFINITION),
                            S("Vor der Einheit teilt der Vorsatz den Wert durch tausend.", ROLE_TASK),
                            S("Als Kürzel dient der kleine Buchstabe m vor der jeweiligen Einheit.", ROLE_MERKMAL),
                            S("Eine Stromstärke von einem Milliampere ist ein Tausendstel Ampere.", ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Mikro",
                        [
                            S("Das %%Mikro%% steht als Vorsatz für den Faktor eines Millionstels.", ROLE_DEFINITION),
                            S("Vor der Einheit teilt der Vorsatz den Wert durch eine Million.", ROLE_TASK),
                            S("Als Kürzel dient das griechische Zeichen µ vor der jeweiligen Einheit.", ROLE_MERKMAL),
                            S("Eine Stromstärke von einem Mikroampere ist ein Millionstel Ampere.", ROLE_EXAMPLE),
                        ],
                    ),
                ),
            ),
            ST(
                "Stromarten",
                (
                    U(
                        "Gleichstrom",
                        [
                            S("Der %%Gleichstrom%% fließt ständig in dieselbe Richtung durch den Leiter.", ROLE_DEFINITION),
                            S("Seine Stromstärke ändert sich im zeitlichen Verlauf nicht.", ROLE_MERKMAL, key="Verlauf"),
                            S("Batterien und Akkus liefern Strom dieser Art an angeschlossene Geräte.", ROLE_TASK, key="Erzeugung"),
                            S("Computer, Netzteile und Audiogeräte arbeiten mit dieser Stromart.", ROLE_EXAMPLE),
                        ],
                        abbreviation="DC",
                        spelled_out="Direct current",
                    ),
                    U(
                        "Wechselstrom",
                        [
                            S("Der %%Wechselstrom%% ändert seine Richtung in regelmäßigen Abständen.", ROLE_DEFINITION),
                            S("Der zeitliche Verlauf dieser Stromart wiederholt sich periodisch.", ROLE_MERKMAL, key="Verlauf"),
                            S("Steckdose, Beleuchtung und rotierende elektrische Maschinen werden damit betrieben.", ROLE_TASK, key="Erzeugung"),
                            S("Die Energieversorgung überträgt elektrische Energie in dieser Stromart.", ROLE_EXAMPLE),
                        ],
                        abbreviation="AC",
                        spelled_out="Alternating current",
                    ),
                ),
            ),
        ),
    ),
    T(
        "Ohmsches Gesetz",
        (
            ST(
                "Zusammenhang der Größen",
                (
                    U(
                        "Ohmsches Gesetz",
                        [
                            S("Das Ohmsche Gesetz beschreibt den Zusammenhang zwischen Spannung, Stromstärke und Widerstand.", ROLE_DEFINITION),
                            S("Das Gesetz verknüpft die drei elektrischen %%Grundgrößen%% in einer einzigen Gleichung.", ROLE_MERKMAL),
                            S("Bei gleichbleibendem Widerstand steigt die Stromstärke im gleichen Verhältnis wie die Spannung.", ROLE_TASK, key="Aussage"),
                            S("Die Spannung und die Stromstärke sind in diesem Fall zueinander proportional.", ROLE_MERKMAL, key="Aussage"),
                            S("Bei gleichbleibender Stromstärke wächst die Spannung mit dem Widerstand.", ROLE_MERKMAL),
                        ],
                        accepted=("Ohm'sches Gesetz",),
                    ),
                    U(
                        "Spannungsformel",
                        [
                            S("Die %%Spannungsformel%% stellt das Ohmsche Gesetz nach der elektrischen Spannung um.", ROLE_DEFINITION),
                            S("Die Spannung ergibt sich aus dem Produkt von Widerstand und Stromstärke.", ROLE_TASK, key="Aufgabe"),
                            S("Als Formel lautet dieser Zusammenhang U gleich R mal I.", ROLE_MERKMAL, key="Formel"),
                            S("Ein doppelt so großer Widerstand verdoppelt bei gleicher Stromstärke die Spannung.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Widerstandsformel",
                        [
                            S("Die %%Widerstandsformel%% stellt das Ohmsche Gesetz nach dem elektrischen Widerstand um.", ROLE_DEFINITION),
                            S("Der Widerstand ergibt sich aus der Spannung geteilt durch die Stromstärke.", ROLE_TASK, key="Aufgabe"),
                            S("Als Formel lautet dieser Zusammenhang R gleich U durch I.", ROLE_MERKMAL, key="Formel"),
                        ],
                    ),
                    U(
                        "Stromstärkeformel",
                        [
                            S("Die %%Stromstärkeformel%% stellt das Ohmsche Gesetz nach der elektrischen Stromstärke um.", ROLE_DEFINITION),
                            S("Die Stromstärke ergibt sich aus der Spannung geteilt durch den Widerstand.", ROLE_TASK, key="Aufgabe"),
                            S("Als Formel lautet dieser Zusammenhang I gleich U durch R.", ROLE_MERKMAL, key="Formel"),
                        ],
                    ),
                ),
            ),
            ST(
                "Leistungsformeln",
                (
                    U(
                        "Leistung aus Spannung und Strom",
                        [
                            S("Die Leistung ergibt sich hier aus dem Produkt von %%Spannung und Stromstärke%%.", ROLE_DEFINITION),
                            S("Umgestellt ergibt die Leistung geteilt durch die Spannung die Stromstärke.", ROLE_TASK, key="Aufgabe"),
                            S("Umgestellt ergibt die Leistung geteilt durch die Stromstärke die Spannung.", ROLE_TASK, key="Aufgabe"),
                            S("Als Formel für die Leistung gilt P gleich U mal I.", ROLE_MERKMAL, key="Formel"),
                        ],
                    ),
                    U(
                        "Leistung aus der Spannung",
                        [
                            S("Die Leistung lässt sich allein aus %%Spannung und Widerstand%% berechnen.", ROLE_DEFINITION),
                            S("Das Quadrat der Spannung wird dabei durch den Widerstand geteilt.", ROLE_TASK, key="Aufgabe"),
                            S("Als Formel für diesen Fall gilt P gleich U im Quadrat geteilt durch R.", ROLE_MERKMAL, key="Formel"),
                            S("Umgestellt ergibt sich der Widerstand aus dem Quadrat der Spannung durch die Leistung.", ROLE_MERKMAL, key="Umstellung"),
                            S("Die Spannung folgt umgestellt aus dem Quadratwurzelwert des Produkts aus Leistung und Widerstand.", ROLE_MERKMAL, key="Umstellung"),
                        ],
                    ),
                    U(
                        "Leistung aus der Stromstärke",
                        [
                            S("Die Leistung lässt sich allein aus %%Stromstärke und Widerstand%% berechnen.", ROLE_DEFINITION),
                            S("Das Quadrat der Stromstärke wird dabei mit dem Widerstand multipliziert.", ROLE_TASK, key="Aufgabe"),
                            S("Als Formel für diesen Fall gilt P gleich I im Quadrat mal R.", ROLE_MERKMAL, key="Formel"),
                            S("Umgestellt ergibt sich der Widerstand aus der Leistung geteilt durch das Quadrat der Stromstärke.", ROLE_MERKMAL, key="Umstellung"),
                            S("Die Stromstärke folgt umgestellt aus der Quadratwurzel der Leistung durch den Widerstand.", ROLE_MERKMAL, key="Umstellung"),
                        ],
                    ),
                ),
            ),
        ),
    ),
)
