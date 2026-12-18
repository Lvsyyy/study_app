"""The OSI reference model as NT units, claims and reference sections.

The seven layers are units of their own so their number, English name, main
task and technical example can be compared. Layer 8 is kept as a separate,
clearly marked piece of network folklore: it is the user, not an official OSI
layer.
"""
from __future__ import annotations

from core.question_engine import (
    ROLE_ADVANTAGE,
    ROLE_DEFINITION,
    ROLE_DISADVANTAGE,
    ROLE_EXAMPLE,
    ROLE_MERKMAL,
    ROLE_PLAIN,
    ROLE_TASK,
)

from .statement_spec import S, ST, T, U

OSI = (
    T(
        "OSI-Modell",
        (
            ST(
                "Die sieben Schichten",
                (
                    U(
                        "Anwendungsschicht",
                        [
                            S("Die %%Anwendungsschicht%% ist die oberste Schicht des OSI-Modells.", ROLE_DEFINITION),
                            S("Im Englischen wird Schicht 7 Application Layer genannt.", ROLE_MERKMAL, key="Englisch"),
                            S("Im OSI-Modell trägt die oberste Schicht die Nummer 7.", ROLE_MERKMAL, key="Schicht"),
                            S("Schicht 7 stellt Protokolle wie FTP und SMTP für die Kommunikation zwischen Anwendungen bereit.", ROLE_TASK, key="Aufgabe"),
                            S("Die Anwendungen selbst gehören nicht zu Schicht 7, sondern nutzen ihre Dienste.", ROLE_MERKMAL, key="Aufgabe"),
                            S("Typische Beispiele für Schicht 7 sind HTTP, SMTP und DNS.", ROLE_EXAMPLE, key="Beispiel"),
                        ],
                    ),
                    U(
                        "Darstellungsschicht",
                        [
                            S("Die %%Darstellungsschicht%% sorgt für ein einheitliches Datenformat zwischen den Rechnern.", ROLE_DEFINITION),
                            S("Im Englischen wird Schicht 6 Presentation Layer genannt.", ROLE_MERKMAL, key="Englisch"),
                            S("Im OSI-Modell trägt die zweitoberste Schicht die Nummer 6.", ROLE_MERKMAL, key="Schicht"),
                            S("Schicht 6 wandelt unterschiedliche Datenformate in ein einheitliches Format um.", ROLE_TASK, key="Aufgabe"),
                            S("Verschlüsselung und Kompression gehören zu den Aufgaben von Schicht 6.", ROLE_TASK, key="Aufgabe"),
                            S("Typische Beispiele für Schicht 6 sind TLS für die Verschlüsselung und JPEG für Bilder.", ROLE_EXAMPLE, key="Beispiel"),
                        ],
                    ),
                    U(
                        "Sitzungsschicht",
                        [
                            S("Die %%Sitzungsschicht%% verwaltet und steuert die Kommunikation zwischen den Teilnehmern.", ROLE_DEFINITION),
                            S("Im Englischen wird Schicht 5 Session Layer genannt.", ROLE_MERKMAL, key="Englisch"),
                            S("Im OSI-Modell trägt die dritte Schicht von oben die Nummer 5.", ROLE_MERKMAL, key="Schicht"),
                            S("Schicht 5 baut Verbindungen zwischen den Kommunikationsteilnehmern auf und beendet sie wieder.", ROLE_TASK, key="Aufgabe"),
                            S("Schicht 5 sorgt dafür, dass eine unterbrochene Sitzung fortgesetzt werden kann.", ROLE_MERKMAL, key="Aufgabe"),
                            S("Ein typisches Beispiel für Schicht 5 ist RPC für entfernte Prozeduraufrufe.", ROLE_EXAMPLE, key="Beispiel"),
                        ],
                    ),
                    U(
                        "Transportschicht",
                        [
                            S("Die %%Transportschicht%% sorgt für die zuverlässige und geordnete Übertragung der Daten.", ROLE_DEFINITION),
                            S("Im Englischen wird Schicht 4 Transport Layer genannt.", ROLE_MERKMAL, key="Englisch"),
                            S("Im OSI-Modell trägt die mittlere Schicht die Nummer 4.", ROLE_MERKMAL, key="Schicht"),
                            S("Schicht 4 erkennt verlorene Pakete und fordert sie erneut an.", ROLE_TASK, key="Aufgabe"),
                            S("Schicht 4 passt die Übertragung durch Datenkontrollalgorithmen an die Netzwerkauslastung an.", ROLE_TASK, key="Aufgabe"),
                            S("Ein typisches Beispiel für Schicht 4 ist TCP für die zuverlässige Übertragung.", ROLE_EXAMPLE, key="Beispiel"),
                        ],
                    ),
                    U(
                        "Vermittlungsschicht",
                        [
                            S("Die %%Vermittlungsschicht%% leitet Pakete über logische Adressen und Routing zum Ziel.", ROLE_DEFINITION),
                            S("Im Englischen wird Schicht 3 Network Layer genannt.", ROLE_MERKMAL, key="Englisch"),
                            S("Im OSI-Modell trägt die dritte Schicht von unten die Nummer 3.", ROLE_MERKMAL, key="Schicht"),
                            S("Schicht 3 wählt anhand verschiedener Kriterien einen geeigneten Weg durch das Netz.", ROLE_TASK, key="Aufgabe"),
                            S("Schicht 3 verbindet unterschiedliche Netzwerke und leitet Pakete zwischen ihnen weiter.", ROLE_TASK, key="Aufgabe"),
                            S("Ein typisches Beispiel für Schicht 3 ist der Router, der Pakete weiterleitet.", ROLE_EXAMPLE, key="Beispiel"),
                        ],
                    ),
                    U(
                        "Sicherungsschicht",
                        [
                            S("Die %%Sicherungsschicht%% gruppiert den übertragenen Bitstrom in logische Einheiten.", ROLE_DEFINITION),
                            S("Im Englischen wird Schicht 2 Data Link Layer genannt.", ROLE_MERKMAL, key="Englisch"),
                            S("Im OSI-Modell trägt die zweitunterste Schicht die Nummer 2.", ROLE_MERKMAL, key="Schicht"),
                            S("Schicht 2 erkennt Übertragungsfehler und sichert die Daten für den nächsten Schritt.", ROLE_TASK, key="Aufgabe"),
                            S("Schicht 2 verwendet MAC-Adressen, um Geräte im lokalen Netz zu adressieren.", ROLE_TASK, key="Aufgabe"),
                            S("Typische Beispiele für Schicht 2 sind MAC-Adressen zur Identifikation von Geräten.", ROLE_EXAMPLE, key="Beispiel"),
                        ],
                    ),
                    U(
                        "Bitübertragungsschicht",
                        [
                            S("Die %%Bitübertragungsschicht%% stellt die physikalische Verbindung und deren Betrieb bereit.", ROLE_DEFINITION),
                            S("Im Englischen wird Schicht 1 Physical Layer genannt.", ROLE_MERKMAL, key="Englisch"),
                            S("Im OSI-Modell trägt die unterste Schicht die Nummer 1.", ROLE_MERKMAL, key="Schicht"),
                            S("Schicht 1 überträgt die Bits als elektrische, optische oder funkbasierte Signale.", ROLE_TASK, key="Aufgabe"),
                            S("Schicht 1 hält die Verbindung während der gesamten Übertragung betriebsbereit.", ROLE_TASK, key="Aufgabe"),
                            S("Ein typisches Beispiel für Schicht 1 ist das Ethernet-Kabel als Übertragungsmedium.", ROLE_EXAMPLE, key="Beispiel"),
                        ],
                    ),
                ),
            ),
            ST(
                "Schicht 8",
                (
                    U(
                        "Schicht 8",
                        [
                            S("Die %%Schicht 8%% ist keine offizielle Schicht des OSI-Modells.", ROLE_DEFINITION),
                            S("Umgangssprachlich wird der Benutzer als achte Schicht bezeichnet.", ROLE_MERKMAL),
                            S("Der Benutzer liefert die Eingaben und beurteilt das Ergebnis der Kommunikation.", ROLE_TASK, key="Aufgabe"),
                            S("Die achte Schicht liefert die Eingaben für die Anwendung.", ROLE_TASK, key="Aufgabe"),
                            S("Ohne den Benutzer entsteht keine sinnvolle Kommunikation zwischen Anwendungen.", ROLE_PLAIN),
                        ],
                    ),
                ),
            ),
            ST(
                "Aufbau und Zweck",
                (
                    U(
                        "OSI-Modell",
                        [
                            S("Das %%OSI-Modell%% ist ein Referenzmodell für die Kommunikation in Netzwerken.", ROLE_DEFINITION),
                            S("Die Abkürzung OSI steht für Open Systems Interconnection.", ROLE_MERKMAL),
                            S("Die Aufteilung in Schichten macht die Kommunikation übersichtlicher und einfacher.", ROLE_ADVANTAGE, key="Vorteil"),
                            S("Die Aufteilung verringert Fehler, weil jede Schicht eine klar begrenzte Aufgabe hat.", ROLE_ADVANTAGE, key="Vorteil"),
                            S("Einzelne Schichten lassen sich weiterentwickeln, ohne die anderen zu verändern.", ROLE_ADVANTAGE, key="Vorteil"),
                            S("Veränderungen an einer Schicht bleiben isoliert und wirken sich nicht auf andere aus.", ROLE_ADVANTAGE, key="Vorteil"),
                            S("Klare Schnittstellen vereinfachen die Implementation und die Wartung.", ROLE_ADVANTAGE, key="Vorteil"),
                            S("Für jede Schicht kann passende und günstige Technik eingesetzt werden.", ROLE_ADVANTAGE, key="Vorteil"),
                            S("Die Schichten 1 bis 4 gelten als transportorientiert.", ROLE_MERKMAL, key="Gruppe"),
                            S("Die Schichten 5 bis 7 gelten als anwendungsorientiert.", ROLE_MERKMAL, key="Gruppe"),
                            S("Der Merksatz \"Please do not throw salami pizza away\" hilft beim Merken der Schichtenfolge.", ROLE_EXAMPLE),
                            S("Der Merksatz beginnt bei Schicht 1 und endet bei Schicht 7.", ROLE_MERKMAL),
                            S("Bei jeder Kommunikation gibt es einen Sender und einen Empfänger.", ROLE_PLAIN),
                            S("Der Netzwerkverkehr wird als Folge aufeinander aufbauender Schichten dargestellt.", ROLE_TASK, position=1),
                            S("Am Sender durchläuft die Nachricht die Schichten von oben nach unten.", ROLE_TASK, position=2),
                            S("Jede Schicht bereitet die Nachricht für die Übertragung weiter vor.", ROLE_TASK, position=3),
                            S("Über das Übertragungsmedium gelangt die Nachricht zum Empfänger.", ROLE_TASK, position=4),
                            S("Beim Empfänger werden die Schichten von unten nach oben durchlaufen.", ROLE_TASK, position=5),
                        ],
                        abbreviation="OSI",
                        spelled_out="Open Systems Interconnection",
                    ),
                    U(
                        "Header",
                        [
                            S("Ein %%Header%% enthält Steuerinformationen für die nächste Schicht.", ROLE_DEFINITION),
                            S("Jede Schicht außer Schicht 1 stellt den Daten einen eigenen Header voran.", ROLE_TASK, key="Aufgabe"),
                            S("Der Empfänger interpretiert den Header und entfernt ihn wieder.", ROLE_TASK, key="Aufgabe"),
                            S("Der Header ermöglicht die virtuelle Kommunikation zwischen den Instanzen derselben Schicht.", ROLE_MERKMAL, key="Aufgabe"),
                            S("Die zusätzlichen Header verringern den Datendurchsatz, weil Steuerinformationen Overhead erzeugen.", ROLE_DISADVANTAGE, key="Nachteil"),
                            S("Jede Schicht schreibt ihren eigenen Header, wodurch weiterer Overhead entsteht.", ROLE_DISADVANTAGE, key="Nachteil"),
                        ],
                    ),
                ),
            ),
            ST(
                "Adressen und Protokolle",
                (
                    U(
                        "MAC-Adresse",
                        [
                            S("Die %%MAC-Adresse%% identifiziert ein Gerät eindeutig innerhalb eines lokalen Netzes.", ROLE_DEFINITION),
                            S("Die Adresse der Netzwerkkarte ist fest mit ihr verbunden und ändert sich normalerweise nicht.", ROLE_MERKMAL, key="Eigenschaft"),
                            S("Die Hardware-Adresse beantwortet die Frage, welches Gerät die Daten senden oder empfangen soll.", ROLE_TASK, key="Frage"),
                            S("Die Hardware-Adresse arbeitet auf Schicht 2 des OSI-Modells.", ROLE_MERKMAL, key="Schicht"),
                            S("Eine Hardware-Adresse wird als sechs Byte in hexadezimaler Schreibweise dargestellt.", ROLE_EXAMPLE),
                        ],
                        abbreviation="MAC",
                        spelled_out="Media Access Control",
                    ),
                    U(
                        "IP-Adresse",
                        [
                            S("Die %%IP-Adresse%% gibt an, wo ein Gerät innerhalb eines Netzes erreichbar ist.", ROLE_DEFINITION),
                            S("Die logische Adresse kann dynamisch vergeben werden und sich beim Wechsel des Netzes ändern.", ROLE_MERKMAL, key="Eigenschaft"),
                            S("Die logische Adresse beantwortet die Frage, wohin die Daten gesendet werden sollen.", ROLE_TASK, key="Frage"),
                            S("Ein Router leitet Pakete zwischen Netzen mit unterschiedlichen Adressen weiter.", ROLE_EXAMPLE),
                            S("Die logische Adresse arbeitet auf Schicht 3 des OSI-Modells.", ROLE_MERKMAL, key="Schicht"),
                        ],
                    ),
                    U(
                        "TCP",
                        [
                            S("Das %%Transmission Control Protocol%% sorgt dafür, dass Daten vollständig und in der richtigen Reihenfolge ankommen.", ROLE_DEFINITION),
                            S("Das zuverlässige Transportprotokoll bestätigt den Empfang und sendet verlorene Pakete erneut.", ROLE_TASK, key="Aufgabe"),
                            S("Das zuverlässige Transportprotokoll beantwortet die Frage, wie die Daten vollständig und richtig ankommen.", ROLE_TASK, key="Frage"),
                            S("Das zuverlässige Transportprotokoll arbeitet auf Schicht 4 des OSI-Modells.", ROLE_MERKMAL, key="Schicht"),
                        ],
                        abbreviation="TCP",
                        spelled_out="Transmission Control Protocol",
                    ),
                    U(
                        "Internet Protocol",
                        [
                            S("Das %%Internet Protocol%% ist für die Adressierung und Weiterleitung von Paketen zuständig.", ROLE_DEFINITION),
                            S("Das Adressierungsprotokoll bestimmt, wohin die Daten gesendet werden, aber nicht, ob sie vollständig ankommen.", ROLE_TASK, key="Frage"),
                            S("Das Adressierungsprotokoll arbeitet auf Schicht 3 des OSI-Modells.", ROLE_MERKMAL, key="Schicht"),
                            S("Die verbreitete Version 4 nutzt 32-Bit-Adressen für die Adressierung im Netz.", ROLE_MERKMAL, key="Version"),
                        ],
                        abbreviation="IP",
                        spelled_out="Internet Protocol",
                    ),
                    U(
                        "Ethernet",
                        [
                            S("Das %%Ethernet%% beschreibt die Verkabelung und den Zugriff auf das Übertragungsmedium.", ROLE_DEFINITION),
                            S("Der Standard für lokalen Netzzugriff arbeitet auf Schicht 1 und 2 des OSI-Modells.", ROLE_MERKMAL, key="Schicht"),
                            S("Der Standard für lokalen Netzzugriff legt fest, wie Geräte im lokalen Netz Datenrahmen austauschen.", ROLE_TASK),
                        ],
                    ),
                    U(
                        "ICMP",
                        [
                            S("Das %%ICMP%% meldet Fehler bei der Übertragung von IP-Paketen.", ROLE_DEFINITION),
                            S("Das Diagnoseprotokoll arbeitet auf Schicht 3 des OSI-Modells.", ROLE_MERKMAL, key="Schicht"),
                            S("Das Diagnoseprotokoll wird zur Fehlerdiagnose mit Werkzeugen wie Ping verwendet.", ROLE_TASK),
                        ],
                        abbreviation="ICMP",
                        spelled_out="Internet Control Message Protocol",
                    ),
                    U(
                        "ARP",
                        [
                            S("Das %%ARP%% ordnet einer IP-Adresse die zugehörige MAC-Adresse zu.", ROLE_DEFINITION),
                            S("Das Adressauflösungsprotokoll arbeitet auf Schicht 2 des OSI-Modells.", ROLE_MERKMAL, key="Schicht"),
                            S("Das Adressauflösungsprotokoll wird benötigt, um Geräte im lokalen Netz anhand ihrer MAC-Adresse zu erreichen.", ROLE_TASK),
                        ],
                        abbreviation="ARP",
                        spelled_out="Address Resolution Protocol",
                    ),
                ),
            ),
        ),
        pool=3,
    ),
)
