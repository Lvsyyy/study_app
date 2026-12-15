"""Reference information shown by the Information page.

The German text is the NT course notes, only split into headings and bullet
lists. It is the same wording the NT question bank is built from, so a fact can
never appear in a question and differently in the information view.
"""
from .bs_bank import BS_INFOS
from .deutsch_bank import DEUTSCH_INFOS
from .vocab_bank import vocab_info_sections
from .nt_bank import (
    ADDR,
    ANYCAST,
    ANYCAST_DESC,
    ARCH,
    BAN,
    BANDWIDTH_DESC,
    BASE,
    BAUM_ANWENDUNG,
    BAUM_AUFBAU,
    BUS_ANWENDUNG,
    BUS_AUFBAU,
    BUS_CON,
    BUS_PRO,
    CAN,
    CLOUD_CON,
    CLOUD_DESC,
    CLOUD_PRO,
    CS_CON,
    CS_DESC,
    CS_PRO,
    DUPLEX,
    DUPLEX_DESC,
    FIREWALL,
    GERAETE,
    GOODPUT_DESC,
    HALF_DUPLEX,
    HALF_DUPLEX_DESC,
    IAAS,
    IAAS_DESC,
    INFRA_DESC,
    KOMM,
    LAN,
    LINK_LOCAL_DESC,
    LINK_LOCAL_RANGE,
    LOOPBACK_DESC,
    LOOPBACK_RANGE,
    MAN,
    MASCHEN_ANWENDUNG,
    MASCHEN_AUFBAU,
    MEDIA_DESC,
    MULTICAST,
    MULTICAST_DESC,
    NODE_DESC,
    NW_DEF,
    NW_NEEDED,
    NW_PRO,
    NW_TROUBLE,
    NW_WATCH,
    P2P_CON,
    P2P_DESC,
    P2P_PRO,
    PAAS,
    PAAS_DESC,
    PAN,
    PRIVATE_DESC,
    PRIVATE_RANGE,
    PRIVATE_RANGE_172,
    PRIVATE_RANGE_192,
    PROTOCOL_DESC,
    PROXY,
    RING_ANWENDUNG,
    RING_AUFBAU,
    RING_CON,
    RING_PRO,
    ROUTER,
    SAAS,
    SAAS_DESC,
    SCOPE,
    SIMPLEX,
    SIMPLEX_DESC,
    STERN_ANWENDUNG,
    STERN_AUFBAU,
    STERN_CON,
    STERN_PRO,
    STERN_STERN_ANWENDUNG,
    STERN_STERN_AUFBAU,
    SWITCH,
    THROUGHPUT_DESC,
    TOPO,
    UNICAST,
    UNICAST_DESC,
    WAN,
)


def _bullets(items):
    return "\n".join(f"• {item}" for item in items)


def _block(heading, lines):
    return "\n".join(lines)


PUG_INFOS = (
    # --- PuG · Arbeitszeitgesetz -------------------------------------------
    ("PuG", "Arbeitszeitgesetz", "Tägliche Arbeitszeit", _bullets((
        "Die werktägliche Arbeitszeit darf acht Stunden nicht überschreiten.",
        "Eine Verlängerung auf zehn Stunden ist zulässig, wenn innerhalb von sechs Kalendermonaten oder 24 Wochen durchschnittlich acht Stunden erreicht werden.",
        "Bei fünf Tagen mit zehn Stunden ist ein Ausgleich deshalb zwingend.",
        "Pausen zählen nicht zur täglichen Arbeitszeit.",
    ))),
    ("PuG", "Arbeitszeitgesetz", "Ruhepausen", _bullets((
        "Nach mehr als sechs Stunden Arbeit ist eine Pause von mindestens 30 Minuten vorgeschrieben.",
        "Bei mehr als neun Stunden Arbeitszeit beträgt die Pause mindestens 45 Minuten.",
        "Beispiel: 8,5 Stunden Arbeitszeit enthalten 30 Minuten Pause; der Aufenthalt im Betrieb beträgt mindestens 9 Stunden.",
    ))),
    ("PuG", "Arbeitszeitgesetz", "Ruhezeit", _bullets((
        "Zwischen Arbeitsende und Arbeitsbeginn müssen mindestens elf Stunden Ruhezeit liegen.",
        "In Ausnahmefällen kann die Ruhezeit auf zehn Stunden verkürzt werden.",
        "Der Arbeitsweg liegt innerhalb dieser Zeitspanne.",
    ))),
    ("PuG", "Arbeitszeitgesetz", "Nacht- und Schichtarbeit", _bullets((
        "Nachtarbeit findet zwischen 23 und 6 Uhr statt.",
        "Für Nachtarbeit ist ein Ausgleich durch freie Tage oder Zuschläge zu gewähren.",
        "Wer regelmäßig nachts arbeitet, hat Anspruch auf eine arbeitsmedizinische Untersuchung.",
        "Der Schichtplan muss die Ruhezeiten zwischen den Schichten einhalten.",
    ))),
    ("PuG", "Arbeitszeitgesetz", "Teilzeit", _bullets((
        "In Betrieben mit mehr als 15 Arbeitnehmern besteht ein Anspruch auf Verkürzung der Arbeitszeit.",
        "Der Antrag muss drei Monate vor dem gewünschten Beginn gestellt werden.",
        "Der Arbeitgeber kann den Antrag nur aus betrieblichen Gründen ablehnen.",
        "Wer von acht auf sechs Stunden reduziert, arbeitet 25 Prozent weniger; das Gehalt darf höchstens im gleichen Verhältnis sinken.",
    ))),
    ("PuG", "Arbeitszeitgesetz", "Sonn- und Feiertagsarbeit", _bullets((
        "Sonntage und gesetzliche Feiertage sind grundsätzlich arbeitsfrei.",
        "Ausnahmen gelten für bestimmte Branchen und erfordern einen Ausgleichstag.",
        "Beispiele: Not- und Rettungsdienste, Krankenhäuser, Landwirtschaft, Seeleute, Gastronomie und Transportgewerbe.",
    ))),

    # --- PuG · Arbeitsvertrag ----------------------------------------------
    ("PuG", "Arbeitsvertrag", "Inhalte des Arbeitsvertrags", _bullets((
        "Name und Anschrift beider Vertragsparteien.",
        "Beginn und Ende des Arbeitsverhältnisses.",
        "Beschreibung der Tätigkeit und Arbeitsort.",
        "Arbeitszeit, Urlaub und Probezeit.",
        "Gehalt oder Gehaltsgruppe.",
        "Sondervereinbarungen und Betriebsvereinbarungen.",
        "Die Angaben werden spätestens einen Monat nach Arbeitsbeginn schriftlich festgehalten.",
    ))),
    ("PuG", "Arbeitsvertrag", "Formen des Arbeitsvertrags", _bullets((
        "Unbefristeter Vertrag: zeitlich nicht begrenzt, endet nicht durch Zeitablauf.",
        "Befristeter Vertrag: endet mit dem im Vertrag genannten Datum.",
        "Bei einer Neueinstellung ist eine sachgrundlose Befristung bis zu zwei Jahren zulässig.",
        "Eine Befristung aus besonderem Grund ist etwa eine Schwangerschaftsvertretung.",
    ))),
    ("PuG", "Arbeitsvertrag", "Probezeit", _bullets((
        "Die Probezeit dient dazu, dass beide Seiten die Zusammenarbeit prüfen können.",
        "Sie beträgt in der Regel zwischen einem und sechs Monaten.",
        "Während der Probezeit gilt eine verkürzte Kündigungsfrist von zwei Wochen.",
    ))),
    ("PuG", "Arbeitsvertrag", "Kündigung", _bullets((
        "Das Kündigungsschutzgesetz schützt vor grundloser, fristloser und sozial ungerechtfertigter Kündigung.",
        "Änderungskündigung: Die Arbeitsbedingungen werden geändert, der Arbeitnehmer bleibt weiterbeschäftigt.",
        "Ordentliche Kündigung: Das Arbeitsverhältnis endet zum Ende der Kündigungsfrist.",
        "Außerordentliche Kündigung: Sie ist nur aus wichtigem Grund zulässig und beendet das Arbeitsverhältnis sofort.",
        "Der wichtige Grund muss auf Verlangen schriftlich angegeben werden.",
    ))),
    ("PuG", "Arbeitsvertrag", "Kündigungsfristen", _bullets((
        "Für Arbeitnehmer gilt eine gesetzliche Kündigungsfrist von 28 Tagen.",
        "Für Arbeitgeber hängt die Frist von der Dauer der Beschäftigung ab.",
        "Tarifverträge können eigene Fristen festlegen.",
        "Wird der Arbeitsvertrag nicht eingehalten, kann Schadensersatz fällig werden.",
    ))),
)

CS_INFOS = (
    # --- CS · IT-Systeme und ihre Arten ------------------------------------
    ("CS", "IT-Systeme und ihre Arten", "Arten von IT-Systemen", _bullets((
        "Server: stellt Rechenleistung und Dienste für andere Rechner im Netzwerk bereit.",
        "Tablets und Handys: kleine, mobile IT-Systeme mit einem schlanken Betriebssystem.",
        "Embedded System: fest in ein technisches Gerät eingebauter Rechner mit genau zugeschnittenem Funktionsumfang.",
        "PC-Komplettsysteme und Notebooks: Standard-PC-Systeme für den täglichen Einsatz.",
        "Thin Client (Mini-PC): schlanker Rechner mit schlankem Betriebssystem, der mit einem Server verbunden ist.",
        "Office- und Bürocomputer: Geräte für die alltägliche Büroarbeit.",
        "Workstation: Rechner für anspruchsvolle Fachaufgaben mit aufgabenbezogenem Funktionsumfang.",
        "Gaming-PC: Rechner mit starker Grafikleistung für Spiele.",
        "Bild- und Videobearbeitung: Systeme mit hoher Rechen- und Grafikleistung für die Medienarbeit.",
    ))),
    ("CS", "IT-Systeme und ihre Arten", "Eigenschaften der Systemarten", _block("Eigenschaften der Systemarten", (
        "Office-PC / Laptop:",
        _bullets((
            "arbeitsergonomisch",
            "gängige Schnittstellen",
            "energiesparend",
            "platzsparend",
        )),
        "",
        "Embedded System:",
        _bullets((
            "ressourcensparend",
            "geringe Kosten",
            "energiesparend",
            "echtzeitfähig",
            "aufgabenbezogener Funktionsumfang",
            "platzsparend",
        )),
        "",
        "Workstation:",
        _bullets((
            "hohe Rechenleistung",
            "Kompatibilität über spezielle Treiber und Schnittstellen",
            "aufgabenbezogener Funktionsumfang",
        )),
        "",
        "Hardware-Server:",
        _bullets((
            "aufgabenbezogener Funktionsumfang",
            "spezialisiert",
            "redundante Ausstattung",
            "kosteneffizient",
            "physisch robust",
            "hohe Ausfallsicherheit",
            "Datensicherheit",
            "Erreichbarkeit (Hochverfügbarkeit)",
            "Rechenleistung",
        )),
    ))),
    ("CS", "IT-Systeme und ihre Arten", "Business und Consumer", _block("Business und Consumer", (
        "Business (Geschäftskunden):",
        _bullets((
            "alltägliche Büroarbeit",
            "große Leistungs- und Kostenspanne vom Office-PC bis zur Workstation",
            "robuster gebaut, größere Akkus und mehr Schnittstellen",
            "hochwertige matte Displays",
        )),
        "",
        "Consumer (Privatkunde):",
        _bullets((
            "Windows-Versionen, die nicht für Firmennetzwerke geeignet sind",
            "gute Grafikleistung",
            "spiegelndes Display",
        )),
    ))),
    ("CS", "IT-Systeme und ihre Arten", "Gebrauchte Geräte und Neuware", _block("Gebrauchte Geräte und Neuware", (
        "Gebrauchte Geräte:",
        _bullets((
            "günstiger in der Anschaffung",
            "nachhaltiger, weil die Nutzungsdauer verlängert wird",
            "Defekte sind aufgrund von Alter und Abnutzung möglich",
        )),
        "",
        "Neuware:",
        _bullets((
            "Herstellergarantie",
            "aktueller Zustand",
            "Langlebigkeit",
        )),
    ))),

    # --- CS · EVA-Prinzip ---------------------------------------------------
    ("CS", "EVA-Prinzip", "Eingabe, Verarbeitung, Ausgabe", _block("Eingabe, Verarbeitung, Ausgabe", (
        "EVA steht für Eingabe, Verarbeitung und Ausgabe.",
        "Das EVA-Prinzip ist das fundamentale Grundprinzip der Datenverarbeitung.",
        "Die meisten technischen Fragestellungen gehen primär darauf zurück.",
        "Grundsätzlich hat jedes IT-System die sinnhaft gleichen Komponenten, aber in unterschiedlichen Ausprägungen.",
        "",
        "Eingabe:",
        _bullets((
            "Daten werden dem System von außen zugeführt und maschinenlesbar gemacht.",
            "Beispiele: Tastatur, Maus, Scanner.",
        )),
        "",
        "Verarbeitung:",
        _bullets((
            "Der Prozessor führt nach den Befehlen des Programms die Rechenarbeit aus.",
            "Aus Rohdaten entstehen neue Informationen.",
        )),
        "",
        "Ausgabe:",
        _bullets((
            "Ergebnisse werden an den Benutzer weitergegeben.",
            "Beispiele: Monitor, Drucker, Lautsprecher.",
        )),
    ))),

    # --- CS · PC-Komponenten ------------------------------------------------
    ("CS", "PC-Komponenten", "Aufgaben der Komponenten", _bullets((
        "CPU: übernimmt die zentralen Berechnungen.",
        "Mainboard / Motherboard: verbindet die Komponenten miteinander.",
        "Wärmeleitpaste: stellt die thermische Verbindung zwischen CPU und Kühler sicher.",
        "CPU-Kühler: stellt sicher, dass die CPU nicht überhitzt.",
        "Grafikkarte: berechnet grafikintensive Programme und die Pixel auf dem Bildschirm.",
        "HDD: persistenter Speicher, auf dem die Dateien gespeichert werden.",
        "Arbeitsspeicher / RAM: speichert die von Anwendungen benötigten Daten zwischen.",
        "Netzteil: versorgt den PC mit Strom.",
        "Lüfter: befördert Luft in das Gehäuse und aus dem Gehäuse.",
    ))),
    ("CS", "PC-Komponenten", "Stromversorgung und Kabel", _bullets((
        "EPS 12V: verleiht der CPU zusätzliche Leistung.",
        "20/24 ATX: verleiht Leistung an das Mainboard und eine Erweiterungskarte, zum Beispiel eine Grafikkarte.",
        "PCIe-Kabel: bietet zusätzliche Leistung für High-Performance-Grafikkarten.",
        "SATA-Kabel: überträgt Daten zwischen dem Mainboard und anderen Geräten, mit Hot-Swapping-Funktion.",
        "SATA-Power-Kabel: verleiht Leistung an HDDs und SSDs.",
    ))),
    ("CS", "PC-Komponenten", "Kühlung und Wärmeabfuhr", _bullets((
        "Die Wärmeleitpaste füllt die Unebenheiten zwischen CPU und Kühler und stellt die thermische Verbindung her.",
        "Der CPU-Kühler führt die Wärme über einen Kühlkörper an die Luft ab.",
        "Der Lüfter sorgt für den Luftstrom, der die warme Luft aus dem Gehäuse befördert.",
        "Ohne funktionierende Kühlung wird der Prozessor langsamer, um sich vor Überhitzung zu schützen.",
    ))),

    # --- CS · Mainboard und Chipsatz ---------------------------------------
    ("CS", "Mainboard und Chipsatz", "Aufgaben des Mainboards", _bullets((
        "Verbindet die Hardwarekomponenten miteinander – über Leiterbahnen elektrisch und mechanisch über die Aufnahme der Bauteile.",
        "Ermöglicht den Datenaustausch zwischen den Komponenten.",
        "Legt den Funktionsumfang des Systems fest.",
        "Stellt Firmware und weitere Systemkomponenten bereit, zum Beispiel BIOS und Chipsatz.",
        "Übernimmt die Stromversorgung und die Stromverteilung.",
    ))),
    ("CS", "Mainboard und Chipsatz", "Formfaktoren", _block("Formfaktoren", (
        "Der Formfaktor beschreibt:",
        _bullets((
            "die Größe",
            "die Anzahl und Anordnung der Bauteile",
            "die Anzahl der Steckplätze, vor allem PCIe und RAM",
            "die Position der Verschraubung",
            "die Kompatibilität mit anderen Bauteilen, zum Beispiel CPU-Kühler mit RAM",
        )),
        "",
        "Formfaktoren von Mainboards: BTX, E-ATX, ATX, Micro-ATX, Mini-ITX, Nano-ITX.",
    ))),
    ("CS", "Mainboard und Chipsatz", "Multilayer-PCB", _block("Multilayer-PCB", (
        "Multilayer bedeutet mehrere Schichten; PCB steht für Printed Circuit Board und damit für Leiterplatte.",
        "",
        "Gründe für Multilayer:",
        _bullets((
            "mehr Strom",
            "weniger Signalstörungen",
            "mehr Verbindungen",
        )),
    ))),
    ("CS", "Mainboard und Chipsatz", "Chipsatzarchitektur", _block("Chipsatzarchitektur", (
        "Die klassische Chipsatzarchitektur besteht aus zwei Bausteinen.",
        "",
        "Northbridge:",
        _bullets((
            "Verbindet Arbeitsspeicher (RAM), Prozessor und Grafikkarte (AGP / PCIe).",
            "Hat eine eigene Verbindung zur CPU.",
            "Hat eine Verbindung zur Southbridge.",
        )),
        "",
        "Southbridge:",
        _bullets((
            "Verbindet alle anderen Komponenten über den DMI-Bus mit dem Hauptsystem an der Northbridge.",
            "Verantwortet USB-Anschlüsse, SATA (Festplatten, SSDs), BIOS / UEFI und die PCI-Steckplätze.",
        )),
        "",
        "Moderne Chipsätze:",
        _bullets((
            "Bei Intel heißt der verbleibende Chipsatz PCH (Platform Controller Hub).",
            "Bei AMD heißt er FCH (Fusion Controller Hub).",
            "Die Aufgaben der Northbridge übernimmt heute die CPU.",
            "Die Aufgaben der Southbridge übernimmt der Plattform-Chipsatz.",
        )),
    ))),

    # --- CS · Von-Neumann-Architektur --------------------------------------
    ("CS", "Von-Neumann-Architektur", "Universalrechner und Komponenten", _block("Universalrechner und Komponenten", (
        "Das Konzept des Universalrechners wurde 1946 erstmals vorgeschlagen.",
        "",
        "Elemente der Von-Neumann-Architektur:",
        _bullets((
            "Rechenwerk",
            "Speicherwerk",
            "Steuerwerk",
            "Bussystem",
            "Kommunikationseinheit",
        )),
        "",
        "Aufgaben der einzelnen Komponenten:",
        _bullets((
            "Rechenwerk: Ausführung arithmetischer und logischer Operationen.",
            "Speicherwerk: Speichern von Programmen und Daten.",
            "Steuerwerk: Steuerung der Programme durch Senden von Steuersignalen an die betreffenden Komponenten.",
            "Kommunikationseinheit: Eingabe und Ausgabe von Daten.",
        )),
        "",
        "Als Central Processing Unit wird die Rechen- und Steuereinheit bezeichnet.",
    ))),
    ("CS", "Von-Neumann-Architektur", "Regeln des Von-Neumann-Rechners", _bullets((
        "Die Struktur darf nicht verändert werden; sie ist unabhängig von der Problemstellung.",
        "Programme und Daten werden im selben Speicher gespeichert, ohne räumliche Trennung.",
        "Programme und Daten werden von außen eingegeben.",
        "Der Speicher ist in gleich große, eindeutig adressierte Speichereinheiten unterteilt; jede Speicherzelle muss sofort erreichbar sein.",
        "Daten und Programme müssen in binär codierter Form im Rechner gespeichert sein.",
    ))),
    ("CS", "Von-Neumann-Architektur", "Speicher und Befehlsfolge", _bullets((
        "Sequentielle Bearbeitung: Aufeinanderfolgende Befehle eines Programms liegen in aufeinanderfolgenden Speicherzellen.",
        "Ein Programm ist eine Abfolge von Anweisungen.",
        "Einzige Ausnahme sind Sprungbefehle und bedingte Sprungbefehle, die Wiederholungen und Entscheidungen ermöglichen.",
    ))),
    ("CS", "Von-Neumann-Architektur", "Bussystem", _block("Bussystem", (
        "Datenbus:",
        _bullets((
            "Überträgt Daten zwischen Prozessor, Speicher und Peripheriegeräten.",
            "Die Busbreite legt fest, wie viele Informationen gleichzeitig übermittelt werden können.",
            "Die Taktfrequenz legt fest, wie viele Informationen in einer bestimmten Zeit übermittelt werden können.",
            "Arbeitet bidirektional.",
        )),
        "",
        "Adressbus:",
        _bullets((
            "Signalisiert einer Baugruppe, dass diese angesprochen wird.",
            "Arbeitet unidirektional.",
        )),
        "",
        "Steuerbus:",
        _bullets((
            "Regelt den Informationsfluss des Systembus.",
            "Arbeitet unidirektional.",
        )),
        "",
        "Steckplätze dienen der Erweiterung um verschiedene Controller.",
    ))),

    # --- CS · BIOS, CMOS und UEFI ------------------------------------------
    ("CS", "BIOS, CMOS und UEFI", "BIOS", _bullets((
        "Das BIOS ist eine Firmware.",
        "Es verwaltet und steuert das System.",
        "Es legt die Bootreihenfolge fest.",
        "Das BIOS-Setup ist beim Systemstart über eine Tastenkombination erreichbar.",
    ))),
    ("CS", "BIOS, CMOS und UEFI", "CMOS und CMOS-RAM", _bullets((
        "Der CMOS-Speicher benötigt dauerhaft Stromversorgung, um Informationen zu speichern; sonst gehen diese verloren.",
        "Das CMOS-RAM speichert Systeminformationen: Bootreihenfolge, Uhrzeit, Energieeinstellung und CPU-Taktraten.",
        "Eine Batterie auf dem Mainboard versorgt den Speicher auch ohne Netzstrom.",
    ))),
    ("CS", "BIOS, CMOS und UEFI", "UEFI", _bullets((
        "UEFI ist der Nachfolger des BIOS.",
        "Es bietet eine moderne, grafische Oberfläche.",
        "Es verkürzt den Bootvorgang.",
        "Es unterstützt mehr Speicher, mehr Partitionen und mehr RAM.",
        "Sicherheitsfunktionen, zum Beispiel ein RAM-Test, sind enthalten.",
        "Es stellt Standardtreiber für die Netzwerkkarte bereit, sodass deren Grundfunktionen sofort verfügbar sind.",
        "Dadurch kann der PC auch über das Netzwerk gebootet werden.",
    ))),

    # --- CS · ESD-Schutz ----------------------------------------------------
    ("CS", "ESD-Schutz", "Elektrostatische Entladung", _block("Elektrostatische Entladung", (
        "ESD steht für Electrostatic Discharge, also elektrostatische Entladung.",
        _bullets((
            "Durch große Potenzialunterschiede entstehen Spannungsüberschläge und infolgedessen Spannungsdurchschläge.",
            "Ein Symbol weist auf Bauteile hin, die durch ESD gefährdet sind.",
        )),
        "",
        "Schutzmaßnahmen:",
        _bullets((
            "Ohne Verpackung muss immer ein Erdungsarmband getragen werden; es stellt den Potenzialausgleich zwischen Hand (Körper) und Erde her.",
            "Die elektronischen Bauteile müssen auf ESD-Matten liegen, die die Bauteile erden.",
        )),
    ))),
)

# --- CS_P · Elektrotechnik ---------------------------------------------------
# The reference chapter of the practical course. The wordings here are the
# learner's own notes for the quantities, prefixes, formulas and circuits, so
# the page and the practice bank describe the same facts.
CS_P_INFOS = (
    ("CS_P", "Elektrische Grundbasis", "Größen und Vorsätze", _block("Größen und Vorsätze", (
        "Vorsätze:",
        _bullets((
            "M: Mega",
            "k: Kilo",
            "m: Milli",
            "µ: Mikro",
        )),
        "",
        "Elektrische Größen und ihre Einheiten:",
        _bullets((
            "I: Stromstärke in Ampere (A)",
            "U: Spannung in Volt (V)",
            "R: Widerstand in Ohm (Ω)",
            "P: Leistung in Watt (W)",
        )),
    ))),
    ("CS_P", "Elektrische Grundbasis", "Wechselstrom und Gleichstrom", _block("Wechselstrom und Gleichstrom", (
        "AC:",
        _bullets((
            "Steht für Alternating current, auf Deutsch Wechselstrom.",
            "Beschreibung: Ein stationärer elektrischer Strom, der seine Richtung periodisch ändert.",
            "Einsatzgebiete: Energieversorgung, rotierende elektrische Maschinen, Beleuchtung und Steckdose.",
        )),
        "",
        "DC:",
        _bullets((
            "Steht für Direct current, auf Deutsch Gleichstrom.",
            "Beschreibung: Ein elektrischer Strom, dessen Stromstärke sich zeitlich nicht ändert.",
            "Einsatzgebiete: Computer, Audio- und Videogeräte, Netzteile, Gewinn von Metall durch Elektrolyse, Galvanotechnik zum Ablösen von Rost und öffentlicher Verkehr.",
        )),
    ))),

    ("CS_P", "Ohmsches Gesetz", "Der Zusammenhang der Größen", _block("Der Zusammenhang der Größen", (
        "Grundformel des Ohmschen Gesetzes:",
        _bullets((
            "U = R · I",
            "R = U / I",
            "I = U / R",
        )),
        "",
        "Bei gleichbleibendem Widerstand steigen Spannung und Stromstärke im gleichen Verhältnis.",
        "Bei gleichbleibender Spannung halbiert ein doppelt so großer Widerstand die Stromstärke.",
    ))),
    ("CS_P", "Ohmsches Gesetz", "Leistungsformeln", _block("Leistungsformeln", (
        "Aus Spannung und Stromstärke:",
        _bullets((
            "P = U · I",
            "U = P / I",
            "I = P / U",
        )),
        "",
        "Aus Spannung und Widerstand:",
        _bullets((
            "P = U² / R",
            "R = U² / P",
            "U = √(P · R)",
        )),
        "",
        "Aus Stromstärke und Widerstand:",
        _bullets((
            "P = I² · R",
            "R = P / I²",
            "I = √(P / R)",
        )),
        "",
        "Das Quadrat der Spannung wird durch den Widerstand geteilt; mit dem Widerstand multipliziert ist die Formel falsch.",
    ))),
    ("CS_P", "Ohmsches Gesetz", "Formelübersicht", _block("Formelübersicht", (
        "Gesucht ist die Spannung:",
        _bullets((
            "U = R · I",
            "U = P / I",
            "U = √(P · R)",
        )),
        "",
        "Gesucht ist die Stromstärke:",
        _bullets((
            "I = U / R",
            "I = P / U",
            "I = √(P / R)",
        )),
        "",
        "Gesucht ist der Widerstand:",
        _bullets((
            "R = U / I",
            "R = U² / P",
            "R = P / I²",
        )),
        "",
        "Gesucht ist die Leistung:",
        _bullets((
            "P = U · I",
            "P = U² / R",
            "P = I² · R",
        )),
    ))),

    ("CS_P", "Logikgatter", "Grundgatter", _block("Grundgatter", (
        "Die Grundgatter der Digitaltechnik sind:",
        _bullets((
            "NOT",
            "AND",
            "OR",
            "NAND",
            "NOR",
        )),
    ))),
    ("CS_P", "Logikgatter", "Wahrheitstabellen", _block("Wahrheitstabellen", (
        "NOT:",
        _bullets((
            "0 wird zu 1",
            "1 wird zu 0",
        )),
        "",
        "AND:",
        _bullets((
            "Der Ausgang ist nur bei 1 und 1 eine Eins.",
            "Sobald ein Eingang eine Null führt, ist der Ausgang Null.",
        )),
        "",
        "OR:",
        _bullets((
            "Der Ausgang ist eine Eins, sobald ein Eingang eine Eins führt.",
            "Nur bei 0 und 0 ist der Ausgang Null.",
        )),
        "",
        "NAND:",
        _bullets((
            "Der Ausgang ist nur bei 1 und 1 eine Null.",
            "In allen anderen Fällen ist der Ausgang eine Eins.",
        )),
        "",
        "NOR:",
        _bullets((
            "Der Ausgang ist nur bei 0 und 0 eine Eins.",
            "In allen anderen Fällen ist der Ausgang eine Null.",
        )),
    ))),

    ("CS_P", "Strom-, Spannungs- und Widerstandsmessung", "Messgeräte und Anschluss", _block("Messgeräte und Anschluss", (
        "Strommessung:",
        _bullets((
            "Das Amperemeter wird in Reihe zum Verbraucher geschaltet.",
            "Der Stromkreis wird dafür aufgetrennt und das Messgerät dazwischengesetzt.",
            "Ein parallel angeschlossenes Amperemeter verursacht einen Kurzschluss.",
        )),
        "",
        "Spannungsmessung:",
        _bullets((
            "Das Voltmeter wird parallel zum Bauteil angeschlossen.",
            "Gemessen wird immer der Unterschied zwischen zwei Punkten.",
        )),
        "",
        "Widerstandsmessung:",
        _bullets((
            "Gemessen wird am stromlosen, vom Kreis getrennten Bauteil.",
            "Alternativ lässt sich der Widerstand aus Spannung und Stromstärke berechnen.",
        )),
        "",
        "Multimeter und Messbereich:",
        _bullets((
            "Ein Multimeter vereint Strom-, Spannungs- und Widerstandsmessung.",
            "Der Messbereich wird vor der Messung größer als der erwartete Wert eingestellt.",
            "Ein zu kleiner Messbereich kann das Gerät beschädigen.",
        )),
    ))),

    ("CS_P", "Reihenschaltung", "Regeln der Reihenschaltung", _block("Regeln der Reihenschaltung", (
        "Stromstärke:",
        _bullets((
            "Iges = I1 = I2 = I3",
            "Die Stromstärke ist an jeder Stelle gleich groß.",
        )),
        "",
        "Spannung:",
        _bullets((
            "Uges = U1 + U2 + U3",
            "Die Teilspannungen addieren sich zur Gesamtspannung.",
        )),
        "",
        "Ersatzwiderstand:",
        _bullets((
            "Rges = R1 + R2 + R3",
            "Der Gesamtwiderstand ist die Summe der Einzelwiderstände.",
        )),
        "",
        "Ein unterbrochenes Bauteil unterbricht den gesamten Stromkreis.",
    ))),
    ("CS_P", "Parallelschaltung", "Regeln der Parallelschaltung", _block("Regeln der Parallelschaltung", (
        "Stromstärke:",
        _bullets((
            "Iges = I1 + I2 + I3",
            "Die Teilströme addieren sich zum Gesamtstrom.",
        )),
        "",
        "Spannung:",
        _bullets((
            "Uges = U1 = U2 = U3",
            "Die Spannung ist an allen Zweigen gleich groß.",
        )),
        "",
        "Ersatzwiderstand:",
        _bullets((
            "1/Rges = 1/R1 + 1/R2 + 1/R3",
            "Der Gesamtwiderstand ist kleiner als der kleinste Einzelwiderstand.",
        )),
        "",
        "Jeder Zweig arbeitet unabhängig von den anderen Zweigen.",
    ))),
)


INFO_BANK = (
    # --- NT · Architekturen --------------------------------------------------
    ("NT", ARCH, "Architekturtypen", _bullets((
        "Peer-to-Peer",
        "Client/Server-Architekturen",
        "Monolithische Anwendungssysteme",
        "Cloud Computing",
    ))),
    ("NT", ARCH, "Peer-to-Peer", _block("Peer-to-Peer", (
        "Beschreibung:",
        P2P_DESC,
        "",
        "Vorteile:",
        _bullets(P2P_PRO),
        "",
        "Nachteile:",
        _bullets(P2P_CON),
    ))),
    ("NT", ARCH, "Client/Server-Architekturen", _block("Client/Server-Architekturen", (
        "Beschreibung:",
        CS_DESC,
        "",
        "Vorteile:",
        _bullets(CS_PRO),
        "",
        "Nachteile:",
        _bullets(CS_CON),
    ))),
    ("NT", ARCH, "Cloud Computing", _block("Cloud Computing", (
        "Beschreibung:",
        CLOUD_DESC,
        "",
        "Vorteile:",
        _bullets(CLOUD_PRO),
        "",
        "Nachteile:",
        _bullets(CLOUD_CON),
    ))),
    ("NT", ARCH, "Servicearten", _bullets((
        f"{IAAS}: {IAAS_DESC}.",
        f"{PAAS}: {PAAS_DESC}.",
        f"{SAAS}: {SAAS_DESC}.",
    ))),
    ("NT", ARCH, "Cloud-Arten", _bullets((
        "Public Cloud",
        "Private Cloud",
    ))),

    # --- NT · Topologien -----------------------------------------------------
    ("NT", TOPO, "Bus", _bullets((
        f"Aufbau: {BUS_AUFBAU}",
        f"Anwendung: {BUS_ANWENDUNG}",
        f"Vorteile: {BUS_PRO}",
        f"Nachteile: {BUS_CON}",
    ))),
    ("NT", TOPO, "Stern", _bullets((
        f"Aufbau: {STERN_AUFBAU}",
        f"Anwendung: {STERN_ANWENDUNG}",
        f"Vorteile: {STERN_PRO}",
        f"Nachteile: {STERN_CON}",
    ))),
    ("NT", TOPO, "Ring", _bullets((
        f"Aufbau: {RING_AUFBAU}",
        f"Anwendung: {RING_ANWENDUNG}",
        f"Vorteile: {RING_PRO}",
        f"Nachteile: {RING_CON}",
    ))),
    ("NT", TOPO, "Begriffe", _bullets((
        "Shared Medium: Wenn Knoten sich ein Übertragungsmedium teilen.",
        "Single Point of Failure: Die Stelle im Netz, die den Netzverkehr steuert.",
    ))),
    ("NT", TOPO, "Mischformen", _block("Mischformen", (
        "Stern-Stern:",
        _bullets((
            f"Aufbau: {STERN_STERN_AUFBAU}",
            f"Anwendung: {STERN_STERN_ANWENDUNG}",
        )),
        "",
        "Baum-Topologie:",
        _bullets((
            f"Aufbau: {BAUM_AUFBAU}",
            f"Anwendung: {BAUM_ANWENDUNG}",
        )),
        "",
        "Maschennetz:",
        _bullets((
            f"Aufbau: {MASCHEN_AUFBAU}",
            f"Anwendung: {MASCHEN_ANWENDUNG}",
        )),
    ))),

    # --- NT · Grundbasis -----------------------------------------------------
    ("NT", BASE, "Netzwerktechnik", _block("Netzwerktechnik", (
        "Was ist Netzwerktechnik?",
        NW_DEF,
        "",
        "Was sind die Vorteile eines Netzwerkes?",
        NW_PRO,
        "",
        "Was benötigen Sie, um IT-Netzwerke einrichten zu können?",
        NW_NEEDED,
        "",
        "Was ist bei der Einrichtung von Netzwerken zu beachten?",
        NW_WATCH,
        "",
        "Welche Schwierigkeiten können bei der Einrichtung eines Netzwerkes auftreten?",
        NW_TROUBLE,
    ))),
    ("NT", BASE, "Komponenten", _bullets((
        f"Rechner oder Knoten: {NODE_DESC}",
        f"Infrastrukturkomponenten: {INFRA_DESC}",
        f"Verkabelung und Übertragungsmedien: {MEDIA_DESC}",
        f"Protokoll: {PROTOCOL_DESC}",
    ))),
    ("NT", BASE, "Bandbreite, Durchsatz, Goodput", _bullets((
        f"Bandbreite: {BANDWIDTH_DESC}",
        f"Durchsatz: {THROUGHPUT_DESC}",
        f"Goodput: {GOODPUT_DESC}",
    ))),
    ("NT", BASE, "IP-Paket", _block("IP-Paket", (
        "Welche Informationen stehen auf einem IP-Paket?",
        _bullets(("IP-Header", "Empfänger", "Absender", "Proxy Server Adresse", "Pakettyp")),
    ))),

    # --- NT · Kommunikationsteilnehmer --------------------------------------
    ("NT", KOMM, "Kommunikationsrichtungen", _bullets((
        f"{SIMPLEX}: {SIMPLEX_DESC}",
        f"{HALF_DUPLEX}: {HALF_DUPLEX_DESC}",
        f"{DUPLEX}: {DUPLEX_DESC}",
    ))),
    ("NT", KOMM, "Kommunikationsteilnehmer", _bullets((
        f"{UNICAST}: {UNICAST_DESC}",
        f"{ANYCAST}: {ANYCAST_DESC}",
        f"{MULTICAST}: {MULTICAST_DESC}",
    ))),
    ("NT", GERAETE, "Netzwerkgeräte", _bullets((
        f"Router: {ROUTER}",
        f"Switch: {SWITCH}",
        f"Proxy: {PROXY}",
        f"Firewall: {FIREWALL}",
    ))),
    ("NT", GERAETE, "Ports", _block("Ports", (
        "Firewall-Eingänge heißen in der Fachsprache Ports.",
        "",
        _bullets((
            "Port 80: HTTP für Datenpakete.",
            "Port 25: SMTP für E-Mails.",
        )),
        "",
        "Datenpakete, die nicht ankommen, werden erneut angefordert.",
    ))),

    # --- NT · Ausdehnungen ---------------------------------------------------
    ("NT", SCOPE, "Netzwerktypen", _bullets((
        f"WAN: {WAN}",
        f"MAN: {MAN}",
        f"LAN: {LAN}",
        f"PAN: {PAN}",
        f"CAN: {CAN}",
        f"BAN: {BAN}",
    ))),

    # --- NT · Adressbereiche -------------------------------------------------
    ("NT", ADDR, "Private Adressbereiche", _block("Private Adressbereiche", (
        _bullets((PRIVATE_RANGE, PRIVATE_RANGE_172, PRIVATE_RANGE_192)),
        "",
        PRIVATE_DESC,
    ))),
    ("NT", ADDR, "Loopback-Adressen", _block("Loopback-Adressen", (
        _bullets((LOOPBACK_RANGE,)),
        "",
        LOOPBACK_DESC,
    ))),
    ("NT", ADDR, "Link-lokale Adressen", _block("Link-lokale Adressen", (
        _bullets((LINK_LOCAL_RANGE,)),
        "",
        LINK_LOCAL_DESC,
    ))),
    ("NT", ADDR, "Netzklassen", _bullets((
        "Die Netzklassen A bis E sind für die Adressierung nicht mehr relevant.",
        "Als Begriff geblieben ist das Classful Routing, also das Routing anhand der Netzklasse.",
    ))),

    # --- NT · OSI-Modell -----------------------------------------------------
    ("NT", "OSI-Modell", "Die sieben Schichten", _bullets((
        "7 · Anwendung (Application): stellt Protokolle wie FTP und SMTP für die Kommunikation zwischen Anwendungen bereit; die Anwendungen selbst gehören nicht zu dieser Schicht. Beispiele: HTTP, SMTP, DNS.",
        "6 · Darstellung (Presentation): wandelt unterschiedliche Datenformate in ein einheitliches Format um. Beispiele: TLS, JPEG.",
        "5 · Sitzung (Session): verwaltet und steuert die Kommunikation der Teilnehmer. Beispiel: RPC.",
        "4 · Transport (Transport): sorgt für zuverlässige, geordnete und fehlerfreie Übertragung und passt die Datenrate an die Netzwerkauslastung an. Beispiel: TCP.",
        "3 · Vermittlung (Network): leitet Pakete durch logische Adressierung und Routing vom Quell- zum Zielrechner. Beispiel: Router.",
        "2 · Sicherung (Data Link): gruppiert den Bitstrom in logische Einheiten und adressiert Geräte im lokalen Netz. Beispiel: MAC-Adressen.",
        "1 · Bitübertragung (Physical): stellt die physikalische Verbindung bereit und hält sie betriebsbereit. Beispiel: Ethernet-Kabel.",
    ))),
    ("NT", "OSI-Modell", "Schicht 8 (Benutzer)", _bullets((
        "Schicht 8 ist keine offizielle Schicht des OSI-Modells.",
        "Umgangssprachlich ist damit der Benutzer gemeint, der die Anwendung bedient.",
        "Der Benutzer liefert die Eingaben und beurteilt das Ergebnis der Kommunikation.",
        "Ohne den Benutzer entsteht keine sinnvolle Kommunikation zwischen Anwendungen.",
    ))),
    ("NT", "OSI-Modell", "Aufbau und Zweck", _block("Aufbau und Zweck", (
        "Warum ist die Kommunikation in Schichten aufgeteilt?",
        _bullets((
            "Die Kommunikation wird übersichtlicher, einfacher und weniger fehleranfällig.",
            "Einzelne Schichten lassen sich weiterentwickeln, ohne die anderen zu verändern.",
            "Jede Schicht hat eine klar begrenzte Aufgabe.",
        )),
        "",
        "Funktionsprinzip:",
        _bullets((
            "Der Netzwerkverkehr wird als Folge aufeinander aufbauender Schichten dargestellt.",
            "Am Sender durchläuft die Nachricht die Schichten von oben nach unten.",
            "Jede Schicht bereitet die Nachricht für die Übertragung weiter vor.",
            "Über das Übertragungsmedium gelangt die Nachricht zum Empfänger.",
            "Beim Empfänger werden die Schichten von unten nach oben durchlaufen.",
            "Es gibt dabei immer einen Sender und einen Empfänger.",
        )),
    ))),
    ("NT", "OSI-Modell", "Aufgabenbereiche", _bullets((
        "Schichten 1–2: physische Übertragung im lokalen Netzwerk.",
        "Schicht 3: Vermittlung zwischen Netzwerken.",
        "Schicht 4: zuverlässiger Datentransport.",
        "Schichten 5–7: Kommunikation zwischen Anwendungen und Benutzerschnittstelle.",
        "Schichten 1–4: transportorientiert.",
        "Schichten 5–7: anwendungsorientiert.",
    ))),
    ("NT", "OSI-Modell", "MAC-Adresse und IP-Adresse", _bullets((
        "MAC-Adresse: Wer ist das Gerät? Sie ist fest mit der Netzwerkkarte verbunden und ändert sich normalerweise nicht.",
        "IP-Adresse: Wo befindet sich das Gerät? Sie kann dynamisch vergeben werden und ändert sich beim Wechsel des Netzes.",
        "Die MAC-Adresse arbeitet auf Schicht 2, die IP-Adresse auf Schicht 3.",
    ))),
    ("NT", "OSI-Modell", "Switch und Router", _bullets((
        "Switch: verbindet Knoten und steuert den Datenverkehr; arbeitet hauptsächlich auf Schicht 2 (Sicherungsschicht).",
        "Switch mit Routingfunktion: arbeitet zusätzlich auf Schicht 3 (Vermittlungsschicht).",
        "Router: verbindet Netzwerke und sucht den Weg für Datenpakete; arbeitet auf Schicht 3 (Vermittlungsschicht).",
    ))),
    ("NT", "OSI-Modell", "TCP und IP", _bullets((
        "TCP: Wie kommen die Daten vollständig und richtig an? Es bestätigt den Empfang und sendet verlorene Pakete erneut.",
        "IP: Wohin müssen die Daten gesendet werden? Es übernimmt die Adressierung und Weiterleitung, nicht die Vollständigkeitskontrolle.",
        "TCP arbeitet auf Schicht 4, IP auf Schicht 3.",
    ))),
    ("NT", "OSI-Modell", "Protokolle im OSI-Modell", _bullets((
        "IPv4 – Schicht 3 (Vermittlungsschicht).",
        "Ethernet – Schicht 1 und 2 (Bitübertragung und Sicherung).",
        "ICMP – Schicht 3 (Vermittlungsschicht); meldet Fehler bei der Übertragung von IP-Paketen.",
        "ARP – Schicht 2 (Sicherungsschicht); ordnet einer IP-Adresse die MAC-Adresse zu.",
    ))),
    ("NT", "OSI-Modell", "Header", _block("Header", (
        "Ein Header enthält Steuerinformationen für die nächste Schicht.",
        "Jede Schicht außer Schicht 1 stellt den Daten einen eigenen Header voran.",
        "Der Empfänger interpretiert den Header und entfernt ihn wieder.",
        "Header ermöglichen die virtuelle Kommunikation zwischen den Instanzen derselben Schicht.",
        "",
        "Nachteil:",
        _bullets((
            "Die Header erzeugen Overhead aus Steuerinformationen.",
            "Der Datendurchsatz sinkt, weil jede Schicht ihren eigenen Header schreibt.",
        )),
    ))),
    ("NT", "OSI-Modell", "Vorteile des OSI-Modells", _bullets((
        "Flexibilität: Änderungen einer Schicht bleiben isoliert und verändern die anderen Schichten nicht.",
        "Unabhängigkeit: Die Schichten lassen sich getrennt voneinander entwickeln.",
        "Einfache Wartung: Klar definierte Schnittstellen vereinfachen Implementation und Wartung.",
        "Physikalische Trennung: Für jede Schicht kann passende und günstige Technik eingesetzt werden.",
    ))),
    ("NT", "OSI-Modell", "Abkürzung und Merksatz", _bullets((
        "OSI steht für Open Systems Interconnection.",
        "Merksatz für die Schichten 1 bis 7: Please do not throw salami pizza away.",
    ))),
) + PUG_INFOS + BS_INFOS + CS_INFOS + CS_P_INFOS + DEUTSCH_INFOS + tuple(vocab_info_sections())


def seed_infos(connection):
    """Insert every info section that is not stored yet; re-running is a no-op."""
    stored = {
        (subject, topic, heading)
        for subject, topic, heading in connection.execute(
            """SELECT s.name, t.name, i.heading
               FROM infos i
               JOIN topics t ON t.id = i.topic_id
               JOIN subjects s ON s.id = t.subject_id"""
        )
    }
    missing = [
        (position, entry)
        for position, entry in enumerate(INFO_BANK)
        if (entry[0], entry[1], entry[2]) not in stored
    ]
    if not missing:
        return

    connection.executemany(
        """INSERT INTO infos(topic_id, heading, body, position)
           SELECT t.id, ?, ?, ?
           FROM topics t JOIN subjects s ON s.id = t.subject_id
           WHERE s.name = ? AND t.name = ?
             AND NOT EXISTS (
                 SELECT 1 FROM infos i
                 WHERE i.topic_id = t.id AND i.heading = ?
             )""",
        [
            (heading, body, position, subject, topic, heading)
            for position, (subject, topic, heading, body) in missing
        ],
    )
