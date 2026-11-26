"""The statement bank: the only content the activities are built from.

Nothing here is a question. Each entry is a subject, a topic, a subtopic, a
unit and the claims that are true about that unit. A gap is written with
%%markers%% inside the sentence and is stored as a separate field.

Each subject lives in its own module; the entry helpers come from
`statement_spec.py` and `seed_statements` validates every statement against
`core.statement_rules` before it is written to the database.
"""
from __future__ import annotations

from core.question_engine import (
    ROLE_ADVANTAGE,
    ROLE_DEFINITION,
    ROLE_DISADVANTAGE,
    ROLE_EXAMPLE,
    ROLE_JUSTIFICATION,
    ROLE_MERKMAL,
    ROLE_PLAIN,
)

from .bs_statements import BS
from .nt_statements import NT
from .statement_spec import S, ST, T, U

PUG = (
    T(
        "Arbeitsvertrag",
        (
            ST(
                "Vertrag und Pflichten",
                (
                    U(
                        "Arbeitsvertrag",
                        [
                            S("Der %%Arbeitsvertrag%% regelt die Rechte und Pflichten von Arbeitgeber und Arbeitnehmer.",
                              role=ROLE_DEFINITION),
                            S("Der Vertrag kann mündlich, schriftlich oder durch tatsächliche Beschäftigung entstehen.",
                              role=ROLE_MERKMAL),
                            S("Der Arbeitnehmer verpflichtet sich, die vereinbarte Arbeit persönlich zu leisten.",
                              role=ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Pflichtangaben",
                        [
                            S("Zu den %%Pflichtangaben%% gehören Name und Anschrift beider Vertragsparteien.",
                              role=ROLE_DEFINITION),
                            S("Der Vertrag nennt den Beginn, die Tätigkeit, die Arbeitszeit und den Urlaub.",
                              role=ROLE_EXAMPLE),
                            S("Die Angaben werden spätestens einen Monat nach Arbeitsbeginn schriftlich festgehalten.",
                              role=ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Probezeit",
                        [
                            S("Beide Seiten müssen einer Verlängerung der Frist ausdrücklich zustimmen.",
                              role=ROLE_MERKMAL),
                            S("Während der ersten Monate kann das Arbeitsverhältnis ohne Angabe von Gründen beendet werden.",
                              role=ROLE_MERKMAL),
                            S("Die %%Probezeit%% dient dazu, dass beide Seiten die Zusammenarbeit prüfen können.",
                              role=ROLE_DEFINITION),
                            S("Die Probezeit beträgt in der Regel zwischen einem und sechs Monaten.",
                              role=ROLE_MERKMAL),
                            S("Während der Probezeit gilt eine verkürzte Kündigungsfrist von zwei Wochen.",
                              role=ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Kündigungsfrist",
                        [
                            S("Die %%Kündigungsfrist%% legt fest, wie viel Zeit zwischen Kündigung und Vertragsende liegt.",
                              role=ROLE_DEFINITION),
                            S("Die gesetzliche Frist steigt mit der Dauer der Betriebszugehörigkeit.",
                              role=ROLE_MERKMAL),
                            S("Eine Kündigung muss schriftlich erfolgen und die Frist muss eingehalten werden.",
                              role=ROLE_EXAMPLE),
                        ],
                    ),
                ),
            ),
        ),
    ),
    T(
        "Arbeitszeitgesetz",
        (
            ST(
                "Arbeitszeit und Ruhepausen",
                (
                    U(
                        "Arbeitszeit",
                        [
                            S("Überstunden werden nur vergütet, wenn der Vertrag oder eine Regelung es vorsieht.",
                              role=ROLE_MERKMAL),
                            S("Die werktägliche %%Arbeitszeit%% darf acht Stunden nicht überschreiten.",
                              role=ROLE_DEFINITION),
                            S("Eine Verlängerung auf zehn Stunden ist nur mit einem Ausgleich innerhalb von sechs Monaten zulässig.",
                              role=ROLE_MERKMAL),
                            S("Die Pausen werden nicht zur täglichen Arbeitszeit gezählt.",
                              role=ROLE_PLAIN),
                        ],
                    ),
                    U(
                        "Pausen",
                        [
                            S("Nach sechs Stunden Arbeit ist eine Pause von mindestens dreißig Minuten vorgeschrieben.",
                              role=ROLE_MERKMAL),
                            S("Bei mehr als neun Stunden Arbeitszeit beträgt die Pause mindestens fünfundvierzig Minuten.",
                              role=ROLE_MERKMAL),
                            S("Die Pausen dienen der Erholung und müssen im Voraus feststehen.",
                              role=ROLE_DEFINITION),
                        ],
                        accepted=("Ruhepausen",),
                    ),
                    U(
                        "Ruhezeit",
                        [
                            S("Die elf Stunden können in Ausnahmefällen auf zehn Stunden verkürzt werden.",
                              role=ROLE_MERKMAL),
                            S("Eine Unterbrechung durch einen Anruf des Betriebs zählt nicht als Erholung.",
                              role=ROLE_MERKMAL),
                            S("Nach dem Ende der Arbeit müssen mindestens elf Stunden %%Ruhezeit%% eingehalten werden.",
                              role=ROLE_DEFINITION),
                            S("Die Ruhezeit beginnt nach dem tatsächlichen Arbeitsende und dient der Erholung.",
                              role=ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Sonntagsarbeit",
                        [
                            S("Sonntage und gesetzliche Feiertage sind für Beschäftigte grundsätzlich arbeitsfrei.",
                              role=ROLE_DEFINITION),
                            S("Ausnahmen erlaubt das Gesetz nur für bestimmte Branchen und mit einem Ausgleichstag.",
                              role=ROLE_MERKMAL),
                            S("Beschäftigte in Krankenhäusern und Gastronomie arbeiten regelmäßig an Sonntagen.",
                              role=ROLE_EXAMPLE),
                        ],
                    ),
                ),
            ),
        ),
    ),
)

AE = (
    T(
        "Grundlagen der Programmierung",
        (
            ST(
                "Algorithmen",
                (
                    U(
                        "Algorithmus",
                        [
                            S("Die Beschreibung darf keine mehrdeutigen oder widersprüchlichen Schritte enthalten.",
                              role=ROLE_MERKMAL),
                            S("Der Ablauf lässt sich als Text, als Pseudocode oder als Zeichnung darstellen.",
                              role=ROLE_MERKMAL),
                            S("Ein %%Algorithmus%% ist eine eindeutige Folge von Schritten zur Lösung eines Problems.",
                              role=ROLE_DEFINITION),
                            S("Ein Algorithmus muss eindeutig sein und nach endlich vielen Schritten enden.",
                              role=ROLE_MERKMAL),
                            S("Das Sortieren einer Liste ist ein typisches Beispiel für einen Algorithmus.",
                              role=ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Anweisung",
                        [
                            S("Ein Befehl wird vom Programm Zeile für Zeile abgearbeitet.",
                              role=ROLE_MERKMAL),
                            S("Eine Schleife wiederholt mehrere Befehle, bis eine Bedingung erfüllt ist.",
                              role=ROLE_MERKMAL),
                            S("Eine %%Anweisung%% ist eine einzelne ausführbare Handlung in einem Programm.",
                              role=ROLE_DEFINITION),
                            S("Eine Zuweisung ändert den Wert einer Variablen und ist eine Anweisung.",
                              role=ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Ausdruck",
                        [
                            S("Die Berechnung erfolgt nach Vorrangregeln: Punktrechnung vor Strichrechnung.",
                              role=ROLE_MERKMAL),
                            S("Das Ergebnis kann als Zahl, Wahrheitswert oder Text vorliegen.",
                              role=ROLE_MERKMAL),
                            S("Ein %%Ausdruck%% ist ein Teil des Programms, der zu einem Wert ausgewertet wird.",
                              role=ROLE_DEFINITION),
                            S("Ein Ausdruck kann Zahlen, Variablen und Operatoren enthalten.",
                              role=ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Kommentar",
                        [
                            S("Der Text dient dem Verständnis und wird beim Übersetzen entfernt.",
                              role=ROLE_MERKMAL),
                            S("Mehrere Zeilen lassen sich zwischen zwei Schrägstrich-Sternchen einfassen.",
                              role=ROLE_MERKMAL),
                            S("Ein %%Kommentar%% erklärt den Code und wird vom Programm nicht ausgeführt.",
                              role=ROLE_DEFINITION),
                            S("In C# beginnt ein einzeiliger Kommentar mit zwei Schrägstrichen.",
                              role=ROLE_EXAMPLE),
                        ],
                    ),
                ),
            ),
            ST(
                "Sprachgenerationen",
                (
                    U(
                        "Sprachgenerationen",
                        [
                            S("Die erste Generation besteht aus Maschinensprachen mit direktem Binärcode.",
                              role=ROLE_EXAMPLE),
                            S("Die zweite Generation verwendet Assembler-Sprachen mit mnemonischen Kürzeln.",
                              role=ROLE_EXAMPLE),
                            S("Die dritte Generation umfasst prozedurale Sprachen wie C und Pascal.",
                              role=ROLE_EXAMPLE),
                            S("Die vierte Generation bietet mächtige Werkzeuge für Datenbanken und Berichte.",
                              role=ROLE_EXAMPLE),
                            S("Zur fünften Generation zählen Systeme der künstlichen Intelligenz.",
                              role=ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Maschinensprache",
                        [
                            S("Jeder Befehl besteht aus einem Operationscode und optionalen Adressen.",
                              role=ROLE_MERKMAL),
                            S("Die %%Maschinensprache%% besteht aus Befehlen, die der Prozessor direkt ausführen kann.",
                              role=ROLE_DEFINITION),
                            S("Ein Programm in dieser Sprache ist an einen bestimmten Prozessortyp gebunden.",
                              role=ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Assemblersprache",
                        [
                            S("Die Kürzel werden eins zu eins in die binären Befehle übertragen.",
                              role=ROLE_MERKMAL),
                            S("Die %%Assemblersprache%% verwendet Kürzel für die Befehle der Maschinensprache.",
                              role=ROLE_DEFINITION),
                            S("Ein Assembler übersetzt die Kürzel zurück in ausführbare Maschinenbefehle.",
                              role=ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Prozedurale Sprache",
                        [
                            S("Das Programm wird von oben nach unten abgearbeitet und in Teilaufgaben gegliedert.",
                              role=ROLE_MERKMAL),
                            S("Eine %%prozedurale Sprache%% beschreibt ein Programm als Folge von Anweisungen und Unterprogrammen.",
                              role=ROLE_DEFINITION),
                            S("C und Pascal sind typische Vertreter dieser Sprachgeneration.",
                              role=ROLE_EXAMPLE),
                        ],
                    ),
                ),
            ),
        ),
    ),
)

SUBJECTS = {
    "BS": BS,
    "NT": NT,
    "PuG": PUG,
    "AE": AE,
}
