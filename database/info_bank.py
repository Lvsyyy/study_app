"""Reference information shown by the Information page.

The German text is the NT course notes, only split into headings and bullet
lists. It is the same wording the NT question bank is built from, so a fact can
never appear in a question and differently in the information view.
"""
from .bs_bank import BS_INFOS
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
        "In Betrieben ab 15 Arbeitnehmern besteht ein Anspruch auf Verkürzung der Arbeitszeit.",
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
        "Markt\u00fcbliche IT-Systeme: PC-Komplettsysteme und Notebooks, Thin Clients, Standard-PC-Systeme, Office- und B\u00fcrocomputer, Workstations, Gaming-PCs sowie Systeme f\u00fcr Bild- und Videobearbeitung.",
        "Thin Client (Mini-PC): schlanker Rechner mit schlankem Betriebssystem, der mit einem Server verbunden ist.",
    ))),
    ("CS", "IT-Systeme und ihre Arten", "Eigenschaften der Systemarten", _block("Eigenschaften der Systemarten", (
        "Office-PC / Laptop = arbeitsergonomisch, g\u00e4ngige Schnittstellen, energiesparend, platzsparend",
        "Embedded System = ressourcensparend, geringe Kosten, energiesparend, echtzeitf\u00e4hig, aufgabenbezogener Funktionsumfang, platzsparend",
        "Workstation = hohe Rechenleistung, Kompatibilit\u00e4t \u00fcber spezielle Treiber und Schnittstellen, aufgabenbezogener Funktionsumfang",
        "Hardware-Server = aufgabenbezogener Funktionsumfang, spezialisiert, redundante Ausstattung, kosteneffizient, physisch robust, hohe Ausfallsicherheit, Datensicherheit, Erreichbarkeit (Hochverf\u00fcgbarkeit), Rechenleistung",
    ))),
    ("CS", "IT-Systeme und ihre Arten", "Business und Consumer", _block("Business und Consumer", (
        "Business = Gesch\u00e4ftskunden",
        _bullets((
            "Allt\u00e4gliche B\u00fcroarbeit.",
            "Gro\u00dfe Leistungs- und Kostenspanne vom Office-PC bis zur Workstation.",
            "Robuster gebaut, gr\u00f6\u00dfere Akkus und mehr Schnittstellen.",
            "Hochwertige matte Displays.",
        )),
        "",
        "Consumer = Privatkunde",
        _bullets((
            "Windows-Versionen, die nicht f\u00fcr Firmennetzwerke geeignet sind.",
            "Gute Grafikleistung.",
            "Spiegelndes Display.",
        )),
    ))),
    ("CS", "IT-Systeme und ihre Arten", "Gebrauchte Ger\u00e4te und Neuware", _block("Gebrauchte Ger\u00e4te und Neuware", (
        "Gebrauchte Ger\u00e4te:",
        _bullets((
            "G\u00fcnstiger in der Anschaffung.",
            "Nachhaltiger, weil die Nutzungsdauer verl\u00e4ngert wird.",
            "Defekte sind aufgrund von Alter und Abnutzung m\u00f6glich.",
        )),
        "",
        "Neuware:",
        _bullets((
            "Herstellergarantie.",
            "Aktueller Zustand.",
            "Langlebigkeit.",
        )),
    ))),

    # --- CS \u00b7 EVA-Prinzip ----------------------------------------------------
    ("CS", "EVA-Prinzip", "Eingabe, Verarbeitung, Ausgabe", _block("Eingabe, Verarbeitung, Ausgabe", (
        "EVA steht f\u00fcr Eingabe, Verarbeitung und Ausgabe.",
        "Das EVA-Prinzip ist das fundamentale Grundprinzip der Datenverarbeitung.",
        "Die meisten technischen Fragestellungen gehen prim\u00e4r darauf zur\u00fcck.",
        "Grunds\u00e4tzlich hat jedes IT-System die sinnhaft gleichen Komponenten, aber in unterschiedlichen Auspr\u00e4gungen.",
        "",
        "Eingabe:",
        _bullets((
            "Daten werden dem System von au\u00dfen zugef\u00fchrt und maschinenlesbar gemacht.",
            "Beispiele: Tastatur, Maus, Scanner.",
        )),
        "",
        "Verarbeitung:",
        _bullets((
            "Der Prozessor f\u00fchrt nach den Befehlen des Programms die Rechenarbeit aus.",
            "Aus Rohdaten entstehen neue Informationen.",
        )),
        "",
        "Ausgabe:",
        _bullets((
            "Ergebnisse werden an den Benutzer weitergegeben.",
            "Beispiele: Monitor, Drucker, Lautsprecher.",
        )),
    ))),

    # --- CS \u00b7 PC-Komponenten -------------------------------------------------
    ("CS", "PC-Komponenten", "Aufgaben der Komponenten", _block("Aufgaben der Komponenten", (
        "CPU = \u00fcbernimmt die zentralen Berechnungen",
        "Mainboard / Motherboard = verbindet die Komponenten miteinander",
        "W\u00e4rmeleitpaste = stellt die thermische Verbindung zwischen CPU und K\u00fchler sicher",
        "CPU-K\u00fchler = stellt sicher, dass die CPU nicht \u00fcberhitzt",
        "Grafikkarte = berechnet grafikintensive Programme und die Pixel auf dem Bildschirm",
        "HDD = persistenter Speicher, auf dem die Dateien gespeichert werden",
        "Arbeitsspeicher / RAM = speichert die von Anwendungen ben\u00f6tigten Daten zwischen",
        "Netzteil = versorgt den PC mit Strom",
        "L\u00fcfter = bef\u00f6rdert Luft in das Geh\u00e4use und aus dem Geh\u00e4use",
    ))),
    ("CS", "PC-Komponenten", "Stromversorgung und Kabel", _block("Stromversorgung und Kabel", (
        "EPS 12V = verleiht der CPU zus\u00e4tzliche Leistung",
        "20/24 ATX = verleiht Leistung an das Mainboard und eine Erweiterungskarte, zum Beispiel eine Grafikkarte",
        "PCIe-Kabel = bietet zus\u00e4tzliche Leistung f\u00fcr High-Performance-Grafikkarten",
        "SATA-Kabel = \u00fcbertr\u00e4gt Daten zwischen dem Mainboard und anderen Ger\u00e4ten, mit Hot-Swapping-Funktion",
        "SATA-Power-Kabel = verleiht Leistung an HDDs und SSDs",
    ))),
    ("CS", "PC-Komponenten", "K\u00fchlung und W\u00e4rmeabfuhr", _bullets((
        "Die W\u00e4rmeleitpaste f\u00fcllt die Unebenheiten zwischen CPU und K\u00fchler und stellt die thermische Verbindung her.",
        "Der CPU-K\u00fchler f\u00fchrt die W\u00e4rme \u00fcber einen K\u00fchlk\u00f6rper an die Luft ab.",
        "Der L\u00fcfter sorgt f\u00fcr den Luftstrom, der die warme Luft aus dem Geh\u00e4use bef\u00f6rdert.",
        "Ohne funktionierende K\u00fchlung wird der Prozessor langsamer, um sich vor \u00dcberhitzung zu sch\u00fctzen.",
    ))),

    # --- CS \u00b7 Mainboard und Chipsatz -----------------------------------------
    ("CS", "Mainboard und Chipsatz", "Aufgaben des Mainboards", _bullets((
        "Verbindet die Hardwarekomponenten miteinander \u2013 \u00fcber Leiterbahnen elektrisch und mechanisch \u00fcber die Aufnahme der Bauteile.",
        "Erm\u00f6glicht den Datenaustausch zwischen den Komponenten.",
        "Legt den Funktionsumfang des Systems fest.",
        "Stellt Firmware und weitere Systemkomponenten bereit, zum Beispiel BIOS und Chipsatz.",
        "\u00dcbernimmt die Stromversorgung und die Stromverteilung.",
    ))),
    ("CS", "Mainboard und Chipsatz", "Formfaktoren", _block("Formfaktoren", (
        "Der Formfaktor beschreibt:",
        _bullets((
            "die Gr\u00f6\u00dfe,",
            "die Anzahl und Anordnung der Bauteile,",
            "die Anzahl der Steckpl\u00e4tze, vor allem PCIe und RAM,",
            "die Position der Verschraubung,",
            "die Kompatibilit\u00e4t mit anderen Bauteilen, zum Beispiel CPU-K\u00fchler mit RAM.",
        )),
        "",
        "Formfaktoren von Mainboards: BTX, E-ATX, ATX, Micro-ATX, Mini-ITX, Nano-ITX.",
    ))),
    ("CS", "Mainboard und Chipsatz", "Multilayer-PCB", _block("Multilayer-PCB", (
        "Multilayer bedeutet mehrere Schichten; PCB steht f\u00fcr Printed Circuit Board und damit f\u00fcr Leiterplatte.",
        "",
        "Warum Multilayer?",
        _bullets((
            "Mehr Strom.",
            "Weniger Signalst\u00f6rungen.",
            "Mehr Verbindungen.",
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
            "Verbindet alle anderen Komponenten \u00fcber den DMI-Bus mit dem Hauptsystem an der Northbridge.",
            "Verantwortet USB-Anschl\u00fcsse, SATA (Festplatten, SSDs), BIOS / UEFI und die PCI-Steckpl\u00e4tze.",
        )),
    ))),

    # --- CS \u00b7 Von-Neumann-Architektur ---------------------------------------
    ("CS", "Von-Neumann-Architektur", "Universalrechner und Komponenten", _block("Universalrechner und Komponenten", (
        "Das Konzept des Universalrechners wurde 1946 erstmals vorgeschlagen.",
        "",
        "Elemente der Von-Neumann-Architektur: Rechenwerk, Speicherwerk, Steuerwerk, Bussystem und Kommunikationseinheit.",
        "",
        "Aufgaben der einzelnen Komponenten:",
        "Rechenwerk = Ausf\u00fchrung arithmetischer und logischer Operationen",
        "Speicherwerk = Speichern von Programmen und Daten",
        "Steuerwerk = Steuerung der Programme durch Senden von Steuersignalen an die betreffenden Komponenten",
        "Kommunikationseinheit = Eingabe und Ausgabe von Daten",
        "",
        "Als Central Processing Unit wird die Rechen- und Steuereinheit bezeichnet.",
    ))),
    ("CS", "Von-Neumann-Architektur", "Regeln des Von-Neumann-Rechners", _bullets((
        "Die Struktur darf nicht ver\u00e4ndert werden; sie ist unabh\u00e4ngig von der Problemstellung.",
        "Programme und Daten werden im selben Speicher gespeichert, ohne r\u00e4umliche Trennung.",
        "Programme und Daten werden von au\u00dfen eingegeben.",
        "Der Speicher ist in gleich gro\u00dfe, eindeutig adressierte Speichereinheiten unterteilt; jede Speicherzelle muss sofort erreichbar sein.",
        "Daten und Programme m\u00fcssen in bin\u00e4r codierter Form im Rechner gespeichert sein.",
    ))),
    ("CS", "Von-Neumann-Architektur", "Speicher und Befehlsfolge", _bullets((
        "Sequentielle Bearbeitung: Aufeinanderfolgende Befehle eines Programms liegen in aufeinanderfolgenden Speicherzellen.",
        "Ein Programm ist eine Abfolge von Anweisungen.",
        "Einzige Ausnahme sind Sprungbefehle und bedingte Sprungbefehle, die Wiederholungen und Entscheidungen erm\u00f6glichen.",
    ))),
    ("CS", "Von-Neumann-Architektur", "Bussystem", _block("Bussystem", (
        "Datenbus:",
        _bullets((
            "\u00dcbertr\u00e4gt Daten zwischen Prozessor, Speicher und Peripherieger\u00e4ten.",
            "Die Busbreite legt fest, wie viele Informationen gleichzeitig \u00fcbermittelt werden k\u00f6nnen.",
            "Die Taktfrequenz legt fest, wie viele Informationen in einer bestimmten Zeit \u00fcbermittelt werden k\u00f6nnen.",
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
        "Steckpl\u00e4tze dienen der Erweiterung um verschiedene Controller.",
    ))),

    # --- CS \u00b7 BIOS, CMOS und UEFI --------------------------------------------
    ("CS", "BIOS, CMOS und UEFI", "BIOS", _bullets((
        "Das BIOS ist eine Firmware.",
        "Es verwaltet und steuert das System.",
        "Es legt die Bootreihenfolge fest.",
        "Das BIOS-Setup ist beim Systemstart \u00fcber eine Tastenkombination erreichbar.",
    ))),
    ("CS", "BIOS, CMOS und UEFI", "CMOS und CMOS-RAM", _bullets((
        "Der CMOS-Speicher ben\u00f6tigt dauerhaft Stromversorgung, um Informationen zu speichern; sonst gehen diese verloren.",
        "Das CMOS-RAM speichert Systeminformationen: Bootreihenfolge, Uhrzeit, Energieeinstellung und CPU-Taktraten.",
        "Eine Batterie auf dem Mainboard versorgt den Speicher auch ohne Netzstrom.",
    ))),
    ("CS", "BIOS, CMOS und UEFI", "UEFI", _bullets((
        "UEFI ist der Nachfolger des BIOS.",
        "Es bietet eine moderne, grafische Oberfl\u00e4che.",
        "Es verk\u00fcrzt den Bootvorgang.",
        "Es unterst\u00fctzt mehr Speicher, mehr Partitionen und mehr RAM.",
        "Sicherheitsfunktionen, zum Beispiel ein RAM-Test, sind enthalten.",
        "Es stellt Standardtreiber f\u00fcr die Netzwerkkarte bereit, sodass deren Grundfunktionen sofort verf\u00fcgbar sind.",
    ))),

    # --- CS \u00b7 ESD-Schutz ------------------------------------------------------
    ("CS", "ESD-Schutz", "Elektrostatische Entladung", _block("Elektrostatische Entladung", (
        "ESD steht f\u00fcr Electrostatic Discharge, also elektrostatische Entladung.",
        _bullets((
            "Durch gro\u00dfe Potenzialunterschiede entstehen Spannungs\u00fcberschl\u00e4ge und infolgedessen Spannungsdurchschl\u00e4ge.",
            "Ein Symbol weist auf Bauteile hin, die durch ESD gef\u00e4hrdet sind.",
        )),
        "",
        "Schutzma\u00dfnahmen:",
        _bullets((
            "Ohne Verpackung muss immer ein Erdungsarmband getragen werden; es stellt den Potenzialausgleich zwischen Hand (K\u00f6rper) und Erde her.",
            "Die elektronischen Bauteile m\u00fcssen auf ESD-Matten liegen, die die Bauteile erden.",
        )),
    ))),
)

INFO_BANK = (
    # --- NT · Architekturen --------------------------------------------------
    ("NT", ARCH, "Architekturtypen", _block("Architekturtypen", (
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
    ("NT", ARCH, "Servicearten", _block("Servicearten", (
        f"{IAAS} = {IAAS_DESC}",
        f"{PAAS} = {PAAS_DESC}",
        f"{SAAS} = {SAAS_DESC}",
    ))),
    ("NT", ARCH, "Cloud-Arten", _block("Cloud-Arten", (
        "Public Cloud",
        "Private Cloud",
    ))),

    # --- NT · Topologien -----------------------------------------------------
    ("NT", TOPO, "Bus", _block("Bus", (
        f"Aufbau: {BUS_AUFBAU}",
        f"Anwendung: {BUS_ANWENDUNG}",
        f"Vorteile: {BUS_PRO}",
        f"Nachteile: {BUS_CON}",
    ))),
    ("NT", TOPO, "Stern", _block("Stern", (
        f"Aufbau: {STERN_AUFBAU}",
        f"Anwendung: {STERN_ANWENDUNG}",
        f"Vorteile: {STERN_PRO}",
        f"Nachteile: {STERN_CON}",
    ))),
    ("NT", TOPO, "Ring", _block("Ring", (
        f"Aufbau: {RING_AUFBAU}",
        f"Anwendung: {RING_ANWENDUNG}",
        f"Vorteile: {RING_PRO}",
        f"Nachteile: {RING_CON}",
    ))),
    ("NT", TOPO, "Begriffe", _block("Begriffe", (
        "Shared Medium: Wenn Knoten sich ein Übertragungsmedium teilen",
        "",
        "Single Point of Failure: Die Stelle im Netz die den Netzverkehr steuert",
    ))),
    ("NT", TOPO, "Mischformen", _block("Mischformen", (
        "Stern-Stern",
        f"Aufbau: {STERN_STERN_AUFBAU}",
        f"Anwendung: {STERN_STERN_ANWENDUNG}",
        "",
        "Baum-Topologie",
        f"Aufbau: {BAUM_AUFBAU}",
        f"Anwendung: {BAUM_ANWENDUNG}",
        "",
        "Maschennetz",
        f"Aufbau: {MASCHEN_AUFBAU}",
        f"Anwendung: {MASCHEN_ANWENDUNG}",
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
    ("NT", BASE, "Komponenten", _block("Komponenten", (
        f"Rechnern oder Knoten: {NODE_DESC}",
        f"Infrastrukturkomponenten: {INFRA_DESC}",
        f"Verkabelung / Übertragungsmedien: {MEDIA_DESC}",
        f"Protokoll: {PROTOCOL_DESC}",
    ))),
    ("NT", BASE, "Bandbreite, Durchsatz, Goodput", _block("Bandbreite, Durchsatz, Goodput", (
        f"Bandbreite: {BANDWIDTH_DESC}",
        f"Durchsatz: {THROUGHPUT_DESC}",
        f"Goodput: {GOODPUT_DESC}",
    ))),
    ("NT", BASE, "IP-Paket", _block("IP-Paket", (
        "Welche Informationen stehen auf einem IP-Paket?",
        _bullets(("IP-Header", "Empfänger", "Absender", "Proxy Server Adresse", "Pakettyp")),
    ))),

    # --- NT · Kommunikationsteilnehmer --------------------------------------
    ("NT", KOMM, "Kommunikationsrichtungen", _block("Kommunikationsrichtungen", (
        f"{SIMPLEX}: {SIMPLEX_DESC}",
        f"{HALF_DUPLEX}: {HALF_DUPLEX_DESC}",
        f"{DUPLEX}: {DUPLEX_DESC}",
    ))),
    ("NT", KOMM, "Kommunikationsteilnehmer", _block("Kommunikationsteilnehmer", (
        f"{UNICAST}: {UNICAST_DESC}",
        f"{ANYCAST}: {ANYCAST_DESC}",
        f"{MULTICAST}: {MULTICAST_DESC}",
    ))),
    ("NT", KOMM, "Netzwerkgeräte", _block("Netzwerkgeräte", (
        f"Router: {ROUTER}",
        f"Switch: {SWITCH}",
        f"Proxy: {PROXY}",
        f"Firewall: {FIREWALL}",
    ))),
    ("NT", KOMM, "Ports", _block("Ports", (
        "Firewall-Eingänge heißen in der Fachsprache Ports.",
        "",
        "80 für Datenpakete (HTTP)",
        "25 für E-Mails (SMTP)",
        "",
        "Datenpakete, die nicht ankommen: Ein Ersatzpaket wird geschickt.",
    ))),

    # --- NT · Ausdehnungen ---------------------------------------------------
    ("NT", SCOPE, "Netzwerktypen", _block("Netzwerktypen", (
        f"WAN: {WAN}",
        f"MAN: {MAN}",
        f"LAN: {LAN}",
        f"PAN: {PAN}",
        f"CAN: {CAN}",
        f"BAN: {BAN}",
    ))),

    # --- NT · Adressbereiche -------------------------------------------------
    ("NT", ADDR, "Private Adressbereiche", _block("Private Adressbereiche", (
        PRIVATE_RANGE,
        PRIVATE_RANGE_172,
        PRIVATE_RANGE_192,
        "",
        PRIVATE_DESC,
    ))),
    ("NT", ADDR, "Loopback-Adressen", _block("Loopback-Adressen", (
        LOOPBACK_RANGE,
        "",
        LOOPBACK_DESC,
    ))),
    ("NT", ADDR, "Link-lokale Adressen", _block("Link-lokale Adressen", (
        LINK_LOCAL_RANGE,
        "",
        LINK_LOCAL_DESC,
    ))),
    ("NT", ADDR, "Netzklassen", _block("Netzklassen", (
        "Netzklassen A-E sind nicht mehr relevant.",
        "",
        "Relevant ist noch: Class-full Routing",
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
) + PUG_INFOS + BS_INFOS + CS_INFOS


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
