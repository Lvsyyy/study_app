"""The CS content: IT systems, the EVA principle, PC hardware and firmware.

Written from the CS notes on IT systems and their types. Each entry is a claim
about a unit, never a question; a gap is marked with %%markers%% and stored as
its own field.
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

CS = (
    T(
        "IT-Systeme und ihre Arten",
        (
            ST(
                "Systemarten",
                (
                    U(
                        "Office-PC",
                        [
                            S("Der %%Office-PC%% ist auf ergonomisches Arbeiten im Büro ausgelegt.", ROLE_DEFINITION),
                            S("Ein Bürorechner bietet die gängigen Schnittstellen für Monitor, Tastatur und Netzwerk.", ROLE_TASK, key="Aufbau"),
                            S("Ein Bürorechner verbraucht im Betrieb vergleichsweise wenig elektrische Energie.", ROLE_MERKMAL, key="Energiebedarf"),
                            S("Durch den kompakten Aufbau braucht das Gerät nur wenig Platz auf dem Schreibtisch.", ROLE_MERKMAL, key="Platzbedarf"),
                            S("Ein Bürorechner kostet weniger als ein Gerät für anspruchsvolle Rechenaufgaben.", ROLE_MERKMAL, key="Kosten"),
                        ],
                        accepted=("Büro-PC", "Bürocomputer"),
                    ),
                    U(
                        "Thin Client",
                        [
                            S("Ein %%Thin Client%% ist ein kleiner Rechner mit einem besonders schlanken Betriebssystem.", ROLE_DEFINITION),
                            S("Die eigentliche Rechenarbeit übernimmt ein entfernter Server im Netzwerk.", ROLE_TASK),
                            S("Auf dem Gerät selbst läuft nur eine minimale Ausstattung an Software.", ROLE_MERKMAL),
                            S("Die Anschaffung ist günstiger als bei einem vollwertigen Arbeitsplatzrechner.", ROLE_ADVANTAGE, key="Kosten"),
                        ],
                        accepted=("Thin-Client", "Mini-PC"),
                    ),
                    U(
                        "Embedded System",
                        [
                            S("Ein %%Embedded System%% ist ein Rechner, der fest in ein technisches Gerät eingebaut ist.", ROLE_DEFINITION),
                            S("Der Funktionsumfang ist genau auf die eine Aufgabe des Geräts zugeschnitten.", ROLE_TASK, key="Aufgabe"),
                            S("Die Baugruppe benötigt nur wenig elektrische Leistung für ihren Betrieb.", ROLE_MERKMAL, key="Energiebedarf"),
                            S("Die Herstellung ist wegen der geringen Ausstattung sehr günstig.", ROLE_MERKMAL, key="Kosten"),
                            S("Das System reagiert innerhalb einer festen Zeitspanne auf Eingaben.", ROLE_MERKMAL, key="Echtzeit"),
                            S("Die Baugruppe ist klein genug für den Einbau in enge Gehäuse.", ROLE_MERKMAL, key="Platzbedarf"),
                        ],
                        accepted=("Embedded-System",),
                    ),
                    U(
                        "Workstation",
                        [
                            S("Eine %%Workstation%% ist ein leistungsfähiger Einzelplatzrechner für anspruchsvolle Fachaufgaben.", ROLE_DEFINITION),
                            S("Die Ausstattung ist auf hohe Rechenleistung für rechenintensive Programme ausgelegt.", ROLE_TASK, key="Rechenleistung"),
                            S("Spezielle Treiber und Schnittstellen ermöglichen den Anschluss berufsspezifischer Geräte.", ROLE_MERKMAL, key="Kompatibilität"),
                            S("Der Funktionsumfang richtet sich nach der Aufgabe im Fachbereich.", ROLE_MERKMAL, key="Aufgabe"),
                        ],
                        accepted=("Arbeitsplatzrechner",),
                    ),
                    U(
                        "Hardware-Server",
                        [
                            S("Ein %%Hardware-Server%% stellt seine Rechenleistung anderen Rechnern im Netzwerk bereit.", ROLE_DEFINITION),
                            S("Die Ausstattung ist auf viele gleichzeitige Anfragen ausgelegt.", ROLE_TASK, key="Rechenleistung"),
                            S("Wichtige Bauteile sind doppelt vorhanden, damit ein Defekt den Betrieb nicht stoppt.", ROLE_MERKMAL, key="Verfügbarkeit"),
                            S("Die Systeme sind auf einen dauerhaften Betrieb rund um die Uhr ausgelegt.", ROLE_MERKMAL, key="Verfügbarkeit"),
                            S("Zugriffe werden so verwaltet, dass Daten auch bei einem Ausfall verfügbar bleiben.", ROLE_MERKMAL, key="Datensicherheit"),
                            S("Die Geräte stehen in speziellen Räumen mit gesicherter Stromversorgung.", ROLE_MERKMAL),
                        ],
                        accepted=("Server",),
                    ),
                ),
            ),
            ST(
                "Kaufvarianten",
                (
                    U(
                        "Business-Gerät",
                        [
                            S("Ein %%Business-Gerät%% ist für geschäftliche Nutzer und den täglichen Büroeinsatz gedacht.", ROLE_DEFINITION),
                            S("Die Gehäuse sind robuster gebaut als bei Geräten für Privatkunden.", ROLE_MERKMAL, key="Verarbeitung"),
                            S("Die Akkus fallen größer aus, damit ein Arbeitstag ohne Steckdose möglich ist.", ROLE_MERKMAL, key="Ausstattung"),
                            S("Zusätzliche Schnittstellen erleichtern den Anschluss von Dockingstation und Beamer.", ROLE_MERKMAL, key="Ausstattung"),
                            S("Matte Displays verhindern störende Spiegelungen durch Lampen und Fenster.", ROLE_MERKMAL, key="Display"),
                            S("Die Preisspanne reicht von einfachen Bürorechnern bis zu teuren Facharbeitsplätzen.", ROLE_MERKMAL, key="Kosten"),
                        ],
                        accepted=("Businessgerät",),
                    ),
                    U(
                        "Consumer-Gerät",
                        [
                            S("Ein %%Consumer-Gerät%% ist für Privatkunden und den Einsatz zu Hause bestimmt.", ROLE_DEFINITION),
                            S("Die vorinstallierten Windows-Versionen eignen sich nicht für Firmennetzwerke.", ROLE_TASK),
                            S("Die Grafikleistung ist auf Spiele und Multimedia im Alltag ausgelegt.", ROLE_MERKMAL, key="Ausstattung"),
                            S("Glänzende Displays wirken kräftiger, spiegeln aber Lampen und Fenster.", ROLE_MERKMAL, key="Display"),
                        ],
                        accepted=("Consumer", "Privatgerät"),
                    ),
                    U(
                        "Gebrauchtgerät",
                        [
                            S("Ein %%Gebrauchtgerät%% ist ein bereits benutztes Gerät aus einem früheren Einsatz.", ROLE_DEFINITION),
                            S("Der Kaufpreis liegt deutlich unter dem Preis für ein neues Gerät.", ROLE_MERKMAL, key="Kosten"),
                            S("Die weitere Nutzung schont Ressourcen und vermeidet Elektroschrott.", ROLE_MERKMAL, key="Nachhaltigkeit"),
                            S("Alter und Abnutzung können zu Defekten führen, die vorher nicht sichtbar sind.", ROLE_DISADVANTAGE, key="Zustand"),
                        ],
                        accepted=("Gebrauchtgeräte",),
                    ),
                    U(
                        "Neugerät",
                        [
                            S("Ein %%Neugerät%% ist ein unbenutztes Gerät direkt aus der Herstellung.", ROLE_DEFINITION),
                            S("Der Hersteller übernimmt für einen festen Zeitraum die Garantie.", ROLE_MERKMAL, key="Garantie"),
                            S("Der Zustand entspricht dem aktuellen Stand der Technik.", ROLE_MERKMAL, key="Zustand"),
                            S("Die erwartete Nutzungsdauer ist länger als bei einem bereits benutzten Gerät.", ROLE_MERKMAL, key="Lebensdauer"),
                        ],
                        accepted=("Neuware",),
                    ),
                ),
            ),
        ),
    ),
    T(
        "EVA-Prinzip",
        (
            ST(
                "Grundprinzip",
                (
                    U(
                        "EVA-Prinzip",
                        [
                            S("Das %%EVA-Prinzip%% beschreibt die Datenverarbeitung als Folge von Eingabe, Verarbeitung und Ausgabe.", ROLE_DEFINITION),
                            S("Es gilt als grundlegendes Prinzip der gesamten elektronischen Datenverarbeitung.", ROLE_MERKMAL),
                            S("Die meisten technischen Fragestellungen der Datenverarbeitung gehen darauf zurück.", ROLE_MERKMAL),
                            S("Jedes IT-System besteht deshalb aus sinnhaft gleichen Komponenten.", ROLE_MERKMAL),
                            S("Die Ausprägung dieser Komponenten unterscheidet sich je nach System deutlich.", ROLE_MERKMAL),
                        ],
                        abbreviation="EVA",
                        spelled_out="Eingabe, Verarbeitung, Ausgabe",
                    ),
                    U(
                        "Eingabe",
                        [
                            S("Die %%Eingabe%% führt dem System Daten von außen zu.", ROLE_DEFINITION),
                            S("Tastatur, Maus und Scanner sind typische Geräte für diesen Schritt.", ROLE_TASK),
                            S("Die Daten werden dabei in eine maschinenlesbare Form gebracht.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Verarbeitung",
                        [
                            S("Die %%Verarbeitung%% führt mit den eingegebenen Daten die eigentliche Rechenarbeit aus.", ROLE_DEFINITION),
                            S("Der Prozessor rechnet dabei nach den Befehlen des geladenen Programms.", ROLE_TASK),
                            S("Aus den Rohdaten entstehen dabei neue Informationen für die Ausgabe.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Ausgabe",
                        [
                            S("Die %%Ausgabe%% gibt die Ergebnisse der Verarbeitung an den Benutzer weiter.", ROLE_DEFINITION),
                            S("Monitor, Drucker und Lautsprecher sind typische Geräte für den letzten Schritt.", ROLE_TASK),
                            S("Das Ergebnis wird dabei in einer für Menschen lesbaren Form dargestellt.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
        ),
    ),
    T(
        "PC-Komponenten",
        (
            ST(
                "Kernkomponenten",
                (
                    U(
                        "CPU",
                        [
                            S("Die %%CPU%% übernimmt die zentralen Berechnungen des Rechners.", ROLE_DEFINITION),
                            S("Ihre Rechen- und Steuereinheit arbeitet die Befehle eines Programms nacheinander ab.", ROLE_TASK),
                            S("Auf dem Bauteil sitzen mehrere Rechenkerne für die gleichzeitige Bearbeitung von Aufgaben.", ROLE_MERKMAL),
                            S("Die Taktrate gibt an, wie viele Arbeitsschritte pro Sekunde möglich sind.", ROLE_MERKMAL),
                        ],
                        abbreviation="CPU",
                        spelled_out="Central Processing Unit",
                    ),
                    U(
                        "Arbeitsspeicher",
                        [
                            S("Der %%Arbeitsspeicher%% hält die Daten bereit, die eine Anwendung gerade benötigt.", ROLE_DEFINITION),
                            S("Die Bausteine stecken in Steckplätzen auf der Hauptplatine.", ROLE_MERKMAL),
                            S("Sein Inhalt geht beim Ausschalten verloren, weil dann der Strom fehlt.", ROLE_MERKMAL),
                        ],
                        abbreviation="RAM",
                        spelled_out="Random Access Memory",
                    ),
                    U(
                        "Grafikkarte",
                        [
                            S("Die %%Grafikkarte%% berechnet die Bildpunkte für den angeschlossenen Monitor.", ROLE_DEFINITION),
                            S("Sie übernimmt die Berechnung grafikintensiver Programme und Spiele.", ROLE_TASK),
                            S("Für die Bildausgabe bringt sie einen eigenen schnellen Speicher mit.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "HDD",
                        [
                            S("Die %%HDD%% speichert Dateien dauerhaft auf rotierenden Magnetscheiben.", ROLE_DEFINITION),
                            S("Die gespeicherten Daten bleiben auch nach dem Ausschalten erhalten.", ROLE_MERKMAL),
                            S("Ein beweglicher Schreib- und Lesekopf findet die Daten auf den Scheiben.", ROLE_MERKMAL),
                        ],
                        abbreviation="HDD",
                        spelled_out="Hard Disk Drive",
                    ),
                    U(
                        "Netzteil",
                        [
                            S("Das %%Netzteil%% versorgt den Rechner mit Strom aus der Steckdose.", ROLE_DEFINITION),
                            S("Es wandelt die Netzspannung in die niedrigen Spannungen der Bauteile um.", ROLE_TASK),
                            S("Die abgegebene Leistung muss für Prozessor und Grafikkarte ausreichen.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Kühlung",
                (
                    U(
                        "Wärmeleitpaste",
                        [
                            S("Die %%Wärmeleitpaste%% stellt die thermische Verbindung zwischen Prozessor und Kühler her.", ROLE_DEFINITION),
                            S("Sie füllt die feinen Unebenheiten der beiden Metallflächen aus.", ROLE_TASK),
                            S("Ohne sie staut sich die Wärme am Prozessor und die Kühlung wirkt schlechter.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "CPU-Kühler",
                        [
                            S("Der %%CPU-Kühler%% führt die Wärme des Prozessors an die Luft ab.", ROLE_DEFINITION),
                            S("Er verhindert, dass der Prozessor durch Überhitzung langsamer wird.", ROLE_TASK),
                            S("Ein Kühlkörper aus Metall und ein Lüfter arbeiten dabei zusammen.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Lüfter",
                        [
                            S("Der %%Lüfter%% befördert Luft in das Gehäuse und wieder hinaus.", ROLE_DEFINITION),
                            S("Er sorgt für den Luftstrom, der die warme Luft aus dem Gehäuse abführt.", ROLE_TASK),
                            S("Die Drehzahl lässt sich je nach Temperatur im Gehäuse regeln.", ROLE_MERKMAL),
                            S("Ein defekter Lüfter lässt die Temperaturen im Gehäuse schnell steigen.", ROLE_DISADVANTAGE),
                        ],
                    ),
                ),
            ),
            ST(
                "Anschlüsse und Kabel",
                (
                    U(
                        "EPS 12V",
                        [
                            S("Der %%EPS 12V%%-Anschluss liefert dem Prozessor zusätzliche Leistung.", ROLE_DEFINITION),
                            S("Das Kabel wird direkt auf das Mainboard gesteckt und versorgt die Spannungswandler.", ROLE_TASK),
                            S("Ohne diese Zusatzversorgung kann der Prozessor seine volle Leistung nicht abrufen.", ROLE_MERKMAL),
                        ],
                        accepted=("EPS-Stecker", "EPS12V"),
                    ),
                    U(
                        "ATX-Stecker",
                        [
                            S("Der %%ATX-Stecker%% versorgt das Mainboard mit Strom aus dem Netzteil.", ROLE_DEFINITION),
                            S("Über ihn läuft auch die Versorgung einer eingesteckten Erweiterungskarte.", ROLE_TASK),
                            S("Der breite Stecker belegt zwanzig oder vierundzwanzig Pins auf der Hauptplatine.", ROLE_MERKMAL),
                        ],
                        accepted=("ATX-Kabel", "24-Pin-Stecker"),
                    ),
                    U(
                        "PCIe-Stromkabel",
                        [
                            S("Das %%PCIe-Stromkabel%% liefert zusätzliche Leistung für leistungsstarke Grafikkarten.", ROLE_DEFINITION),
                            S("Es wird direkt an die Erweiterungskarte im Gehäuse angeschlossen.", ROLE_TASK),
                            S("Ohne diese Leitung erreicht die Karte im Betrieb nicht ihre volle Leistung.", ROLE_MERKMAL),
                        ],
                        accepted=("PCI-E-Kabel", "PCIe-Kabel"),
                    ),
                    U(
                        "SATA-Kabel",
                        [
                            S("Das %%SATA-Kabel%% überträgt Daten zwischen der Hauptplatine und Laufwerken.", ROLE_DEFINITION),
                            S("Laufwerke lassen sich damit im laufenden Betrieb austauschen.", ROLE_TASK),
                            S("Für die Verbindung werden schmale, flache Stecker verwendet.", ROLE_MERKMAL),
                        ],
                        abbreviation="SATA",
                        spelled_out="Serial ATA",
                    ),
                    U(
                        "SATA-Stromkabel",
                        [
                            S("Das %%SATA-Stromkabel%% versorgt Festplatten und SSDs mit elektrischer Leistung.", ROLE_DEFINITION),
                            S("Es kommt aus dem Netzteil und endet in einem breiten Stecker am Laufwerk.", ROLE_TASK),
                            S("Ohne diese Versorgung dreht sich keine Scheibe und keine SSD arbeitet.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
        ),
    ),
    T(
        "Mainboard und Chipsatz",
        (
            ST(
                "Hauptplatine",
                (
                    U(
                        "Mainboard",
                        [
                            S("Das %%Mainboard%% verbindet die Hardwarekomponenten eines Rechners miteinander.", ROLE_DEFINITION),
                            S("Leiterbahnen stellen die elektrischen Verbindungen zwischen den Bauteilen her.", ROLE_TASK),
                            S("Die Platine nimmt die Bauteile mechanisch auf und hält sie an ihrem Platz.", ROLE_TASK),
                            S("Sie stellt Firmware und Chipsatz für den Betrieb des Systems bereit.", ROLE_MERKMAL),
                            S("Der Formfaktor legt fest, welche Gehäuse und Netzteile dazu passen.", ROLE_MERKMAL),
                        ],
                        accepted=("Hauptplatine", "Motherboard"),
                    ),
                    U(
                        "Formfaktor",
                        [
                            S("Der %%Formfaktor%% beschreibt Größe und Anordnung der Bauteile einer Hauptplatine.", ROLE_DEFINITION),
                            S("Er legt die Anzahl der Steckplätze für Erweiterungen und Arbeitsspeicher fest.", ROLE_TASK),
                            S("Auch die Position der Schraublöcher wird dadurch festgelegt.", ROLE_MERKMAL),
                            S("Er entscheidet mit, welche Kühler und welches Gehäuse zusammenpassen.", ROLE_MERKMAL),
                            S("Gängige Bauformen heißen ATX, Micro-ATX, Mini-ITX, Nano-ITX und BTX.", ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Multilayer-PCB",
                        [
                            S("Ein %%Multilayer-PCB%% ist eine Leiterplatte aus mehreren übereinanderliegenden Schichten.", ROLE_DEFINITION),
                            S("PCB steht für Printed Circuit Board und bedeutet übersetzt Leiterplatte.", ROLE_MERKMAL),
                            S("Mehrere Schichten erlauben eine höhere Strombelastung der Platine.", ROLE_MERKMAL),
                            S("Die zusätzlichen Schichten verringern Signalstörungen zwischen den parallelen Leitungen.", ROLE_MERKMAL),
                            S("Auf mehreren Ebenen lassen sich deutlich mehr Verbindungen unterbringen.", ROLE_MERKMAL),
                        ],
                        abbreviation="PCB",
                        spelled_out="Printed Circuit Board",
                    ),
                ),
            ),
            ST(
                "Chipsatzarchitektur",
                (
                    U(
                        "Chipsatz",
                        [
                            S("Der %%Chipsatz%% verbindet den Prozessor mit den übrigen Bausteinen der Hauptplatine.", ROLE_DEFINITION),
                            S("Er besteht aus zwei Bausteinen mit unterschiedlichen Aufgaben.", ROLE_MERKMAL),
                            S("Er übernimmt die Steuerung des Datenverkehrs zwischen den Komponenten.", ROLE_TASK),
                        ],
                    ),
                    U(
                        "Northbridge",
                        [
                            S("Die %%Northbridge%% verbindet den Prozessor mit Arbeitsspeicher und Grafikkarte.", ROLE_DEFINITION),
                            S("Sie ist der schnellere der beiden klassischen Bausteine des Chipsatzes.", ROLE_MERKMAL),
                            S("Von ihr führt eine eigene Verbindung zur Southbridge.", ROLE_TASK),
                        ],
                    ),
                    U(
                        "Southbridge",
                        [
                            S("Die %%Southbridge%% verbindet die übrigen Komponenten mit dem Hauptsystem.", ROLE_DEFINITION),
                            S("An ihr hängen USB-Anschlüsse, SATA-Ports und die PCI-Steckplätze.", ROLE_TASK),
                            S("Sie erreicht die Northbridge über den DMI-Bus des Chipsatzes.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
        ),
    ),
    T(
        "Von-Neumann-Architektur",
        (
            ST(
                "Architektur und Komponenten",
                (
                    U(
                        "Von-Neumann-Architektur",
                        [
                            S("Die %%Von-Neumann-Architektur%% beschreibt den Aufbau eines Universalrechners aus festen Bausteinen.", ROLE_DEFINITION),
                            S("Das Konzept wurde im Jahr 1946 erstmals vorgeschlagen.", ROLE_MERKMAL),
                            S("Die Struktur des Rechners ist unabhängig von der gestellten Problemstellung.", ROLE_MERKMAL),
                            S("Programme und Daten liegen im selben Speicher ohne räumliche Trennung.", ROLE_MERKMAL),
                            S("Programme und Daten werden von außen in den Rechner eingegeben.", ROLE_MERKMAL),
                            S("Alle Daten und Programme liegen im Rechner in binär codierter Form vor.", ROLE_MERKMAL),
                        ],
                        accepted=("Von-Neumann-Rechner",),
                    ),
                    U(
                        "Rechenwerk",
                        [
                            S("Das %%Rechenwerk%% führt die arithmetischen und logischen Operationen aus.", ROLE_DEFINITION),
                            S("Es verarbeitet die Werte, die im Speicher bereitstehen.", ROLE_TASK),
                            S("Addition und Vergleich sind typische Operationen dieses Bausteins.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Speicherwerk",
                        [
                            S("Das %%Speicherwerk%% speichert die Programme und die zugehörigen Daten.", ROLE_DEFINITION),
                            S("Es hält Befehle und Werte für den Zugriff des Rechenwerks bereit.", ROLE_TASK),
                            S("Es nimmt auch die Ergebnisse der Berechnungen wieder auf.", ROLE_TASK),
                        ],
                    ),
                    U(
                        "Steuerwerk",
                        [
                            S("Das %%Steuerwerk%% steuert den Ablauf der Programme im Rechner.", ROLE_DEFINITION),
                            S("Es sendet Steuersignale an die beteiligten Komponenten des Rechners.", ROLE_TASK),
                            S("Es holt die Befehle aus dem Speicher und sorgt für ihre Ausführung.", ROLE_TASK),
                        ],
                    ),
                    U(
                        "Kommunikationseinheit",
                        [
                            S("Die %%Kommunikationseinheit%% übernimmt die Eingabe und die Ausgabe von Daten.", ROLE_DEFINITION),
                            S("Sie verbindet den Rechner mit Geräten wie Tastatur, Maus und Monitor.", ROLE_TASK),
                            S("Ohne sie bliebe der Rechner von seiner Umgebung vollständig getrennt.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Bussystem",
                (
                    U(
                        "Bussystem",
                        [
                            S("Das %%Bussystem%% verbindet die Bausteine des Rechners untereinander.", ROLE_DEFINITION),
                            S("Es setzt sich aus Datenbus, Adressbus und Steuerbus zusammen.", ROLE_MERKMAL),
                            S("Über die Leitungen laufen Daten, Adressen und Steuersignale zwischen den Teilen.", ROLE_TASK),
                        ],
                    ),
                    U(
                        "Datenbus",
                        [
                            S("Der %%Datenbus%% überträgt Daten zwischen Prozessor, Speicher und Peripheriegeräten.", ROLE_DEFINITION),
                            S("Die Busbreite legt fest, wie viele Informationen gleichzeitig übertragen werden.", ROLE_MERKMAL, key="Busbreite"),
                            S("Die Taktfrequenz bestimmt, wie viele Informationen in einer Zeit übermittelt werden.", ROLE_MERKMAL, key="Taktfrequenz"),
                            S("Er arbeitet in beide Richtungen und transportiert Daten hin und zurück.", ROLE_MERKMAL, key="Richtung"),
                        ],
                    ),
                    U(
                        "Adressbus",
                        [
                            S("Der %%Adressbus%% überträgt die Adresse der Baugruppe, die angesprochen wird.", ROLE_DEFINITION),
                            S("Er signalisiert damit, welcher Baustein als nächstes antworten soll.", ROLE_TASK),
                            S("Seine Signale laufen im Betrieb nur in eine einzige Richtung.", ROLE_MERKMAL, key="Richtung"),
                        ],
                    ),
                    U(
                        "Steuerbus",
                        [
                            S("Der %%Steuerbus%% regelt den Informationsfluss des gesamten Systembus.", ROLE_DEFINITION),
                            S("Er überträgt Signale, die den Ablauf der Übertragung bestimmen.", ROLE_TASK),
                            S("Auch seine Signale laufen nur in eine Richtung.", ROLE_MERKMAL, key="Richtung"),
                        ],
                    ),
                    U(
                        "Steckplatz",
                        [
                            S("Ein %%Steckplatz%% dient der Erweiterung des Rechners um weitere Controller.", ROLE_DEFINITION),
                            S("Dort werden Karten für zusätzliche Schnittstellen direkt eingesteckt.", ROLE_TASK),
                            S("Der Formfaktor der Hauptplatine bestimmt, wie viele davon vorhanden sind.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Speicher und Befehle",
                (
                    U(
                        "Speicherzelle",
                        [
                            S("Eine %%Speicherzelle%% ist die kleinste adressierbare Einheit des Speichers.", ROLE_DEFINITION),
                            S("Alle Zellen eines Speichers sind gleich groß und eindeutig adressiert.", ROLE_MERKMAL),
                            S("Jede Zelle ist vom Prozessor ohne vorheriges Suchen sofort erreichbar.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Programm",
                        [
                            S("Ein %%Programm%% ist eine geordnete Abfolge von Anweisungen.", ROLE_DEFINITION),
                            S("Die Befehle eines Programms liegen in aufeinanderfolgenden Speicherzellen.", ROLE_PLAIN),
                            S("Es bestimmt, welche Befehle der Prozessor in welcher Folge ausführt.", ROLE_TASK),
                            S("Die Anweisungen werden vor dem Start in den Arbeitsspeicher geladen.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Sprungbefehl",
                        [
                            S("Ein %%Sprungbefehl%% unterbricht die sonst fortlaufende Bearbeitung der Befehle.", ROLE_DEFINITION),
                            S("Er lenkt die Ausführung an eine andere Stelle im Programm.", ROLE_TASK),
                            S("Bedingte Sprünge ermöglichen Wiederholungen und Entscheidungen im Ablauf.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
        ),
    ),
    T(
        "BIOS, CMOS und UEFI",
        (
            ST(
                "Firmware und Speicher",
                (
                    U(
                        "BIOS",
                        [
                            S("Das %%BIOS%% ist die Firmware, die den Rechner nach dem Einschalten startet.", ROLE_DEFINITION),
                            S("Es verwaltet und steuert die grundlegenden Funktionen des Systems.", ROLE_TASK),
                            S("Die gespeicherte Bootreihenfolge bestimmt, welches Gerät zuerst gestartet wird.", ROLE_TASK),
                            S("Über eine Tastenkombination beim Start erreicht man das Einrichtungsmenü.", ROLE_MERKMAL),
                        ],
                        abbreviation="BIOS",
                        spelled_out="Basic Input/Output System",
                    ),
                    U(
                        "CMOS",
                        [
                            S("Das %%CMOS%% ist ein kleiner Speicher, der seine Informationen nur mit Strom hält.", ROLE_DEFINITION),
                            S("Ohne dauerhafte Stromversorgung gehen die gespeicherten Einstellungen verloren.", ROLE_TASK),
                            S("Eine Batterie auf der Hauptplatine versorgt den Baustein auch bei ausgeschaltetem Rechner.", ROLE_MERKMAL),
                            S("Darin stehen Uhrzeit, Energieeinstellungen und die Taktraten des Prozessors.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "UEFI",
                        [
                            S("Das %%UEFI%% ist der Nachfolger des klassischen BIOS.", ROLE_DEFINITION),
                            S("Es bietet eine moderne, grafische Oberfläche für die Einstellungen.", ROLE_TASK),
                            S("Der Startvorgang des Rechners wird dadurch deutlich verkürzt.", ROLE_ADVANTAGE, key="Bootzeit"),
                            S("Es unterstützt größere Datenträger, mehr Partitionen und mehr Arbeitsspeicher.", ROLE_MERKMAL),
                            S("Sicherheitsfunktionen prüfen unter anderem den Arbeitsspeicher beim Start.", ROLE_MERKMAL),
                            S("Standardtreiber für die Netzwerkkarte stehen sofort zur Verfügung.", ROLE_MERKMAL),
                        ],
                        abbreviation="UEFI",
                        spelled_out="Unified Extensible Firmware Interface",
                    ),
                ),
            ),
        ),
    ),
    T(
        "ESD-Schutz",
        (
            ST(
                "Elektrostatische Entladung",
                (
                    U(
                        "Elektrostatische Entladung",
                        [
                            S("Eine %%elektrostatische Entladung%% entsteht durch große Unterschiede der elektrischen Ladung.", ROLE_DEFINITION),
                            S("Dabei kommt es zu Spannungsüberschlägen zwischen den beteiligten Körpern.", ROLE_MERKMAL),
                            S("Die Entladung kann in elektronischen Bauteilen einen Spannungsschaden auslösen.", ROLE_TASK),
                            S("Ein eigenes Symbol kennzeichnet Bauteile, die dafür besonders empfindlich sind.", ROLE_MERKMAL),
                        ],
                        abbreviation="ESD",
                        spelled_out="Electrostatic Discharge",
                    ),
                    U(
                        "Erdungsarmband",
                        [
                            S("Das %%Erdungsarmband%% gleicht das elektrische Potenzial von Hand und Erde an.", ROLE_DEFINITION),
                            S("Es wird beim Arbeiten an geöffneten Geräten am Handgelenk getragen.", ROLE_TASK),
                            S("Ohne Verpackung ist es beim Ausbau elektronischer Bauteile vorgeschrieben.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "ESD-Matte",
                        [
                            S("Die %%ESD-Matte%% leitet die Ladung von Bauteilen sicher zur Erde ab.", ROLE_DEFINITION),
                            S("Empfindliche Bauteile werden während der Arbeit darauf abgelegt.", ROLE_TASK),
                            S("Sie erdet die Bauteile und verhindert so eine Aufladung durch Reibung.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
        ),
    ),
)
