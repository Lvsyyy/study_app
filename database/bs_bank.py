"""The BS course notes, shared by the Information page and the statement bank.

Every German sentence is taken from the course notes unchanged. The statement
bank turns these claims into activities, so a fact can never appear in a
statement and differently on the information page.
"""

BOOT = "Bootvorgang"
FIRMWARE = "BIOS und UEFI"
BIOS_UPDATE = "BIOS-Update"
FILESYSTEMS = "Dateisysteme"
NTFS_STRUCTURE = "NTFS-Struktur"
HDD = "Festplatten"
PARTITIONING = "Partitionierung"
VIRTUALISATION = "Virtualisierung"
USERS = "Benutzerkonten und Benutzergruppen"
PROFILES = "Benutzerprofile"

BS_TOPICS = (
    BOOT,
    FIRMWARE,
    BIOS_UPDATE,
    FILESYSTEMS,
    NTFS_STRUCTURE,
    HDD,
    PARTITIONING,
    VIRTUALISATION,
    USERS,
    PROFILES,
)

POST_DEF = (
    "Der Power-On Self-Test (POST) ist ein Selbsttest, der nach dem Einschalten des PCs durchgeführt wird. "
    "Beim Hochfahren wird überprüft, ob die grundlegenden Komponenten des Gerätes funktionsfähig sind."
)

POST_COMPONENTS = (
    "Die Funktionsfähigkeit der CPU wird während des POST überprüft.",
    "CPU-nahe Bausteine werden während des POST auf ihre Funktionsfähigkeit überprüft.",
    "Das CMOS-RAM wird während des POST auf seine Funktionsfähigkeit überprüft.",
    "Der CPU-nahe Cache-Speicher wird während des POST auf seine Funktionsfähigkeit überprüft.",
    "Die ersten 64 Kilobyte des Arbeitsspeichers werden während des POST überprüft.",
    "Der Grafikspeicher und die Grafik-Ausgabe werden während des POST überprüft.",
)

POST_ERRORS = (
    "Fehler werden häufig durch akustische oder visuelle Signale gemeldet.",
    "Ein visuelles Signal kann beispielsweise durch eine Kontrollleuchte am Mainboard angezeigt werden.",
    "Wenn das Grafiksystem bereits überprüft wurde, können Fehlermeldungen auf dem Bildschirm angezeigt werden.",
)

BOOT_STEPS = (
    "Zuerst wird der PC eingeschaltet, um den Bootvorgang zu starten.",
    "Anschließend wird das BIOS geladen.",
    "Danach wird der Selbsttest (POST) durchgeführt.",
    "Wenn die Hardware nicht funktionsfähig ist, wird eine Fehlermeldung ausgegeben.",
    "Nach einer Fehlermeldung (Hardware) wird eine Fehlerbeseitigung durchgeführt und der PC ausgeschaltet.",
    "Wenn die Hardware funktionsfähig ist, wird das CMOS gelesen.",
    "Anschließend wird die Grundkonfiguration der Komponenten eingelesen.",
    "Danach wird überprüft, ob ein Betriebssystem vorhanden ist.",
    "Wenn kein Betriebssystem vorhanden ist, wird eine Fehlermeldung ausgegeben.",
    "Nach einer Fehlermeldung (kein Betriebssystem) wird eine Fehlerbeseitigung durchgeführt und der PC ausgeschaltet.",
    "Wenn ein Betriebssystem vorhanden ist, wird dieses gestartet.",
    "Der Bootvorgang endet, sobald das Betriebssystem vollständig geladen wurde.",
)

BIOS_UPDATE_STEPS = (
    "Zuerst müssen das Mainboard und die installierte BIOS- beziehungsweise UEFI-Version identifiziert werden.",
    "Anschließend müssen die passenden Update-Dateien gefunden und heruntergeladen werden.",
    "Vor dem BIOS-Update sollte ein Datenbackup wichtiger Dateien erstellt werden.",
    "Danach muss die geeignete Update-Methode ausgewählt werden.",
    "Mögliche Update-Methoden sind Windows, das Flash-Menü des BIOS oder DOS bei älteren Hauptplatinen.",
    "Vor dem Update muss das BIOS vorbereitet und gegebenenfalls der Schreibschutz deaktiviert werden.",
    "Vor dem Update sollten die BIOS-Einstellungen gespeichert werden.",
    "Anschließend wird das BIOS-Update durchgeführt.",
    "Nach dem Update wird das CMOS gelöscht und die Stromversorgung getrennt.",
    "Bei Problemen kann versucht werden, das alte BIOS wiederherzustellen.",
)

ADMIN_ACCOUNT_STEPS = (
    "Öffnen Sie die Computerverwaltung und wechseln Sie zu Systemwerkzeuge.",
    "Öffnen Sie Lokale Benutzer und Gruppen und wählen Sie anschließend Benutzer aus.",
    "Öffnen Sie über einen Rechtsklick die Eigenschaften des gewünschten Benutzerkontos.",
    "Wechseln Sie zum Register „Mitglied von“ und wählen Sie „Hinzufügen“ aus.",
    "Fügen Sie die Gruppe Administratoren hinzu, damit das Benutzerkonto Administratorrechte erhält.",
)

NTFS = "NTFS"
FAT = "FAT"



def _bullets(items):
    return "\n".join(f"• {item}" for item in items)


ABBREVIATIONS_BOOT = (
    "BIOS = Basic Input/Output System",
    "CMOS = Complementary Metal Oxide Semiconductor",
    "CPU = Central Processing Unit",
    "POST = Power On Self Test",
)

ABBREVIATIONS_FIRMWARE = (
    "MBR = Master Boot Record",
    "GPT = GUID Partition Table",
    "UEFI = Unified Extensible Firmware Interface",
    "EFI = Extensible Firmware Interface",
)

ABBREVIATIONS_FILESYSTEMS = (
    "NTFS = New Technology File System",
    "FAT = File Allocation Table",
    "EFS = Encrypting File System",
)

ABBREVIATIONS_NTFS = ("MFT = Master File Table",)

BS_INFOS = (
    # --- Bootvorgang ---------------------------------------------------------
    ("BS", BOOT, "POST", _bullets((
        "Der Power-On Self-Test (POST) ist ein Selbsttest, der nach dem Einschalten des PCs durchgeführt wird.",
        "Beim Hochfahren wird überprüft, ob die grundlegenden Komponenten des Gerätes funktionsfähig sind.",
    ))),
    ("BS", BOOT, "Ablauf des POST", _bullets(POST_COMPONENTS)),
    ("BS", BOOT, "Fehlererkennung und Fehlermeldungen", _bullets(POST_ERRORS)),
    ("BS", BOOT, "Ablauf des Bootvorgangs", _bullets(BOOT_STEPS)),
    ("BS", BOOT, "Abkürzungen", _bullets(ABBREVIATIONS_BOOT)),

    # --- BIOS und UEFI -------------------------------------------------------
    ("BS", FIRMWARE, "Speicherstrukturen", _bullets((
        "Das BIOS verwendet den Master Boot Record (MBR) als Speicherstruktur für die Partitionierung.",
        "UEFI verwendet die GUID Partition Table (GPT) als Speicherstruktur für die Partitionierung.",
    ))),
    ("BS", FIRMWARE, "BIOS und UEFI Grundlagen", _bullets((
        "BIOS steht für Basic Input/Output System und ermöglicht die Steuerung der Eingaben und Ausgaben des "
        "Systems.",
        "UEFI steht für Unified Extensible Firmware Interface und stellt eine erweiterbare "
        "Firmware-Schnittstelle mit grafischer Bedienoberfläche bereit.",
        "BIOS und UEFI bereiten die Hardware für den Start des Betriebssystems vor.",
        "BIOS und UEFI übernehmen die grundlegende Hardwarekonfiguration vor dem Start des Betriebssystems.",
    ))),
    ("BS", FIRMWARE, "Aufgaben beim Booten", _bullets((
        "BIOS und UEFI führen den POST zur Überprüfung der grundlegenden Hardwarekomponenten durch.",
        "BIOS und UEFI initialisieren die Hardwarekomponenten während des Bootvorgangs.",
        "BIOS und UEFI laden den Bootloader, damit das Betriebssystem gestartet werden kann.",
        "BIOS und UEFI übernehmen die Systemkonfiguration während des Bootvorgangs.",
    ))),
    ("BS", FIRMWARE, "BIOS vs. UEFI", _bullets((
        "UEFI bietet mit Secure Boot eine zusätzliche Sicherheitsfunktion für den Startvorgang.",
        "UEFI bietet bessere Sicherheitsmöglichkeiten gegenüber dem klassischen BIOS.",
        "UEFI ermöglicht schnellere Bootzeiten gegenüber dem klassischen BIOS.",
        "UEFI bietet eine umfangreichere Unterstützung moderner Hardware.",
        "UEFI bietet eine bessere Kompatibilität mit modernen Systemen.",
        "EFI war ursprünglich eine herstellerspezifische Firmware-Schnittstelle für die "
        "64-Bit-Itanium-Architektur.",
        "UEFI ist eine standardisierte Weiterentwicklung der EFI-Spezifikation.",
    ))),
    ("BS", FIRMWARE, "Secure Boot", _bullets((
        "Secure Boot überprüft digitale Signaturen, um sicherzustellen, dass nur vertrauenswürdige Software "
        "gestartet wird.",
        "Veraltete Firmware kann Probleme mit der Unterstützung von Secure Boot verursachen.",
    ))),
    ("BS", FIRMWARE, "Bootreihenfolge", _bullets((
        "Die Bootreihenfolge kann im Boot Priority Menü des BIOS beziehungsweise UEFI verändert werden.",
    ))),
    ("BS", FIRMWARE, "Abkürzungen", _bullets(ABBREVIATIONS_FIRMWARE)),

    # --- BIOS-Update ---------------------------------------------------------
    ("BS", BIOS_UPDATE, "BIOS-Version identifizieren", _bullets((
        "Die installierte BIOS-Version kann unter Windows über die Systeminformationen mit dem Befehl "
        "MsInfo32 identifiziert werden.",
    ))),
    ("BS", BIOS_UPDATE, "Vorbereitung und Durchführung", _bullets(BIOS_UPDATE_STEPS)),
    ("BS", BIOS_UPDATE, "Backup und Wiederherstellung", _bullets((
        "Ein Datenbackup sollte erstellt werden, wenn wichtige Daten vorhanden sind, die nicht verloren gehen "
        "dürfen.",
        "Nach einem fehlgeschlagenen BIOS-Update kann es passieren, dass der PC nicht mehr funktioniert.",
        "Mit einem vorhandenen Datenbackup ist ein sofortiger Zugriff auf die gesicherten Daten möglich, "
        "beispielsweise über die Festplatte.",
    ))),
    ("BS", BIOS_UPDATE, "Update-Methoden", _bullets((
        "Ein BIOS-Update kann direkt über Windows durchgeführt werden.",
        "Ein BIOS-Update kann direkt über das UEFI durchgeführt werden.",
        "Ein BIOS-Update kann unter DOS durchgeführt werden.",
    ))),

    # --- Dateisysteme --------------------------------------------------------
    ("BS", FILESYSTEMS, "Grundlagen", _bullets((
        "Dateisysteme ermöglichen das sinnvolle Ablegen und Ordnen von Dateien auf einem Speichermedium.",
        "Dateisysteme setzen die Speicherung von Nullen und Einsen in eine strukturierte Verwaltung von Dateien "
        "und Dateinamen um.",
        "Die beiden wichtigsten Dateisysteme in der Windows-Welt sind NTFS und FAT.",
    ))),
    ("BS", FILESYSTEMS, "NTFS und FAT", _bullets((
        "NTFS unterstützt laut den vorliegenden Lernunterlagen eine maximale Dateigröße von bis zu 16 TByte.",
        "FAT unterstützt laut den vorliegenden Lernunterlagen eine maximale Dateigröße von 4 GB.",
        "NTFS unterstützt laut den vorliegenden Lernunterlagen Partitionsgrößen von bis zu 256 TByte.",
        "FAT unterstützt laut den vorliegenden Lernunterlagen Partitionsgrößen von bis zu 32 GB.",
    ))),
    ("BS", FILESYSTEMS, "Speicherplatz und Cluster", _bullets((
        "FAT verwendet teilweise größere Cluster als NTFS, wodurch kleine Dateien mehr Speicherplatz belegen "
        "können.",
        "Bei FAT wird immer ein vollständiger Cluster für eine Datei belegt, auch wenn die Datei kleiner als "
        "der Cluster ist.",
    ))),
    ("BS", FILESYSTEMS, "Dateiattribute und Sicherheit", _bullets((
        "Der PC verwendet NTFS, da die Information über die Herkunft einer Datei zu den Dateiattributen gehört.",
        "NTFS ermöglicht die Verschlüsselung von Dateien mithilfe des Encrypting File System (EFS).",
        "NTFS ermöglicht die Einstellung von Zugriffsrechten für bestimmte Benutzer und Benutzergruppen.",
    ))),
    ("BS", FILESYSTEMS, "Abkürzungen", _bullets(ABBREVIATIONS_FILESYSTEMS)),

    # --- NTFS-Struktur -------------------------------------------------------
    ("BS", NTFS_STRUCTURE, "Wiederherstellung gelöschter Dateien", _bullets((
        "Gelöschte Dateien werden häufig nur als gelöscht markiert und bleiben so lange vorhanden, bis ihre "
        "Speicherbereiche überschrieben werden.",
    ))),
    ("BS", NTFS_STRUCTURE, "Master File Table (MFT)", _bullets((
        "Die Master File Table enthält Einträge zu Dateien und deren zugehörigen Attributen.",
        "Kleine Dateien können direkt in der MFT gespeichert werden, sofern sie ungefähr 800 Bytes nicht "
        "überschreiten.",
        "Bei größeren Dateien enthält die MFT einen Verweis auf die Cluster, in denen die Datei gespeichert ist.",
        "Die MFT enthält unter anderem den Dateinamen und weitere Attribute wie Berechtigungen und "
        "Erstellungsdatum.",
        "Wenn eine Datei zu groß für die direkte Speicherung in der MFT ist, wird dort ein Cluster-Zeiger "
        "angelegt.",
    ))),
    ("BS", NTFS_STRUCTURE, "Cluster-Zeiger", _bullets((
        "Ein Cluster-Zeiger verweist auf das Start-Cluster einer Datei und gibt die Anzahl der von der Datei "
        "belegten Cluster an.",
        "Bei fragmentierten Dateien wird für jedes Fragment ein eigener Cluster-Zeiger angelegt.",
    ))),
    ("BS", NTFS_STRUCTURE, "Abkürzungen", _bullets(ABBREVIATIONS_NTFS)),

    # --- Festplatten ---------------------------------------------------------
    ("BS", HDD, "Aufbau einer Festplatte", _bullets((
        "Eine Festplatte besteht aus mehreren mechanischen und elektronischen Komponenten.",
        "Zu den Komponenten einer Festplatte gehören die Platter und die Spindel.",
        "Zu den Komponenten einer Festplatte gehören der Aktorarm und die Schreib-/Leseköpfe.",
        "Zu den Komponenten einer Festplatte gehören der Aktor und die Aktorachse.",
        "Zu den Komponenten einer Festplatte gehören die Schnittstelle, das Jumperfeld und die Stromversorgung.",
    ))),
    ("BS", HDD, "Spuren, Sektoren, Zylinder und Köpfe", _bullets((
        "Spuren sind schmale, ringförmige Streifen auf jeder Plattenseite einer Festplatte.",
        "Die Spur 0 befindet sich immer am äußeren Rand der Platte.",
        "Die Spur mit der höchsten Nummer befindet sich an der Achse der Platte.",
        "Jede Spur einer Festplatte ist in Abschnitte unterteilt, in denen später Daten gespeichert werden.",
        "Diese Abschnitte werden als Sektoren beziehungsweise Blöcke bezeichnet.",
        "Ein Zylinder besteht aus den Spuren aller Plattenseiten, die jeweils dieselbe Spurnummer besitzen.",
        "Zum Zylinder 0 gehören die Spuren 0 auf den Ober- und Unterseiten aller vorhandenen Platten.",
        "Die Elektronik des Laufwerks wählt einen Schreib-/Lesekopf aus und interagiert nur mit diesem "
        "ausgewählten Kopf.",
        "Alle anderen Tracks des jeweiligen Zylinders werden währenddessen ignoriert.",
    ))),
    ("BS", HDD, "Cluster", _bullets((
        "Ein oder mehrere Sektoren werden zu sogenannten Clustern zusammengefasst.",
        "Ein Cluster ist der kleinste Speicherbereich, der von einem Dateisystem genutzt werden kann.",
        "Cluster sind Verbünde aus mehreren Sektoren mit einer festgelegten Größe.",
        "Moderne Betriebssysteme verwenden beispielsweise Clustergrößen von 4 oder 8 kB.",
        "Cluster bilden die kleinste Zuordnungseinheit eines Dateisystems.",
    ))),
    ("BS", HDD, "Zugriffszeit und Festplattengeschwindigkeit", _bullets((
        "Festplatten bestehen aus beweglichen Teilen, deren Geschwindigkeit durch physikalische und materielle "
        "Grenzen eingeschränkt wird.",
        "Diese physikalischen und materiellen Grenzen müssen bei der Leistungssteigerung einer Festplatte "
        "berücksichtigt werden.",
        "Die Suchzeit (Average Seek Time) beeinflusst die Zugriffszeit einer Festplatte.",
        "Die Zugriffsverzögerung durch Umdrehung (Average Rotational Latency Time) beeinflusst ebenfalls die "
        "Zugriffszeit einer Festplatte.",
        "Die Suchzeit beschreibt die Zeit, die der Schwungarm benötigt, um die gewünschte Spur zu erreichen.",
        "Die Zugriffsverzögerung durch Umdrehung beschreibt die Wartezeit, bis der Schreib-/Lesekopf den "
        "gewünschten Block erreicht.",
        "Die Zugriffsverzögerung durch Umdrehung hängt ausschließlich von der Drehgeschwindigkeit der Scheiben ab.",
    ))),
    ("BS", HDD, "Kapazitätsberechnung", _bullets((
        "Zur Berechnung der Kapazität einer Scheibe werden alle relevanten Werte außer der Anzahl der Köpfe "
        "miteinander multipliziert.",
        "Anschließend wird das Ergebnis mit 512 Byte pro Sektor multipliziert.",
        "Die Größe einer Spur wird berechnet, indem die 63 Sektoren pro Spur mit 512 Byte pro Sektor "
        "multipliziert werden.",
        "Zur Berechnung der Gesamtkapazität werden alle relevanten Werte einschließlich der Anzahl der Köpfe "
        "miteinander multipliziert.",
        "Die Anzahl der Sektoren wird dabei mit jeweils 512 Byte pro Sektor berücksichtigt.",
    ))),

    # --- Partitionierung -----------------------------------------------------
    ("BS", PARTITIONING, "Primäre und aktive Partitionen", _bullets((
        "Eine primäre Partition ist ein abgegrenzter Bereich einer Festplatte, von dem ein Betriebssystem "
        "gestartet beziehungsweise gebootet werden kann.",
        "Bei einer MBR-partitionierten Festplatte sind maximal vier primäre Partitionen möglich.",
        "Eine aktive Partition enthält die Startdateien des Betriebssystems.",
        "Die aktive Partition ermöglicht das Starten des PCs.",
        "Bei einer MBR-partitionierten Festplatte kann eine primäre Partition als aktiv gekennzeichnet sein.",
    ))),
    ("BS", PARTITIONING, "Erweiterte und logische Partitionen", _bullets((
        "Eine erweiterte Partition ist nur bei der Partitionierung mit MBR vorgesehen.",
        "Eine erweiterte Partition wird benötigt, wenn eine Festplatte in mehr als vier Partitionen aufgeteilt "
        "werden soll.",
        "Eine erweiterte Partition kann in mehrere logische Partitionen aufgeteilt werden.",
        "Die erweiterte Partition selbst ist nicht bootfähig.",
        "Die erweiterte Partition dient als Container für logische Partitionen und wird nicht wie eine normale "
        "Datenpartition verwendet.",
        "Eine logische Partition ist ein eigener Bereich innerhalb einer erweiterten Partition und kann ein "
        "eigenes Laufwerk bilden.",
        "Eine logische Partition ist bei der hier behandelten MBR-Partitionierung nicht direkt bootfähig.",
    ))),
    ("BS", PARTITIONING, "Weitere Partitionstypen", _bullets((
        "Die Systempartition enthält die Dateien, die zum Starten des Betriebssystems benötigt werden.",
        "Der Bootloader befindet sich auf der Systempartition.",
        "Die Startpartition ist die Partition, auf der das Betriebssystem installiert ist.",
    ))),
    ("BS", PARTITIONING, "MBR und GPT", _bullets((
        "MBR steht für Master Boot Record und unterstützt maximal vier primäre Partitionen.",
        "MBR unterstützt in der hier behandelten Standarddarstellung Festplatten mit einer Größe von bis zu 2 TB.",
        "MBR wird typischerweise zusammen mit BIOS verwendet.",
        "GPT steht für GUID Partition Table und unterstützt unter Windows maximal 128 Partitionen.",
        "GPT unterstützt in der hier behandelten Lernunterlage Festplatten mit einer Größe von bis zu 18 EB.",
        "GPT wird typischerweise zusammen mit UEFI verwendet.",
        "GPT ist zuverlässiger als MBR.",
    ))),

    # --- Virtualisierung -----------------------------------------------------
    ("BS", VIRTUALISATION, "Virtuelle PCs und Vorteile", _bullets((
        "Ein virtueller PC ist ein softwarebasierter Computer, der innerhalb einer Virtualisierungssoftware "
        "ausgeführt wird.",
        "Für einen virtuellen PC ist kein zusätzlicher physischer Computer erforderlich.",
        "Durch Virtualisierung können Hardwarekosten eingespart werden, da mehrere virtuelle Server auf einer "
        "physischen Hardware betrieben werden können.",
        "Die Hardwarekonfiguration einer virtuellen Maschine kann einfach geändert werden, ohne das "
        "Betriebssystem vollständig neu installieren zu müssen.",
        "Ältere Betriebssysteme und Programme können mithilfe virtueller Maschinen auf neuer Hardware "
        "betrieben werden.",
    ))),
    ("BS", VIRTUALISATION, "Virtualisierungsplattformen", _bullets((
        "VirtualBox ist eine Virtualisierungsplattform zur Erstellung und Ausführung virtueller Maschinen.",
        "VMware ist eine Virtualisierungsplattform zur Erstellung und Ausführung virtueller Maschinen.",
        "Hyper-V ist eine Virtualisierungsplattform von Microsoft zur Erstellung und Ausführung virtueller "
        "Maschinen.",
    ))),
    ("BS", VIRTUALISATION, "VirtualBox-Funktionen", _bullets((
        "VirtualBox unterstützt das Erstellen und Wiederherstellen von Snapshots virtueller Maschinen.",
        "VirtualBox unterstützt Drag-and-drop zwischen Host und Gast.",
        "VirtualBox unterstützt eine gemeinsame Zwischenablage zwischen Host und Gast.",
        "VirtualBox unterstützt gemeinsam genutzte Ordner zwischen Host und Gast.",
        "VirtualBox unterstützt das Einbinden von USB-Geräten in virtuelle Maschinen.",
        "Ein Snapshot speichert den aktuellen Zustand einer virtuellen Maschine, sodass dieser Zustand später "
        "wiederhergestellt werden kann.",
        "Shared Folders sind gemeinsam genutzte Ordner, über die Daten zwischen dem Host OS und dem Guest OS "
        "ausgetauscht werden können.",
    ))),
    ("BS", VIRTUALISATION, "VMware und Hyper-V", _bullets((
        "VMware Workstation Player verzichtet im Vergleich zu VMware Workstation Pro auf die Snapshot-Funktion.",
        "Bei Hyper-V ist kein flüssiger Wechsel des Mauszeigers zwischen dem Hauptbetriebssystem und der "
        "virtuellen Maschine möglich.",
        "Ältere Betriebssysteme können Schwierigkeiten mit der von Hyper-V emulierten Hardware haben.",
        "Hyper-V unterstützt eine dynamische Arbeitsspeicherverwaltung für virtuelle Maschinen.",
        "Hyper-V bietet Skalierbarkeit und ermöglicht den parallelen Betrieb mehrerer virtueller Maschinen.",
    ))),
    ("BS", VIRTUALISATION, "Host OS und Guest OS", _bullets((
        "Das Host OS ist das Betriebssystem, das direkt auf der physischen Hardware läuft.",
        "Das Guest OS ist das Betriebssystem, das innerhalb einer virtuellen Maschine auf der emulierten "
        "beziehungsweise virtualisierten Hardware läuft.",
        "Gasterweiterungen (Guest Additions) sind zusätzliche Softwarekomponenten, die die Leistung und "
        "Integration einer virtuellen Maschine mit dem Host OS verbessern.",
        "Gasterweiterungen werden innerhalb des Guest OS einer virtuellen Maschine installiert.",
        "Shared Folders ermöglichen den gemeinsamen Zugriff auf Ordner zwischen Host und Guest OS.",
        "Shared Clipboard ermöglicht die gemeinsame Nutzung der Zwischenablage zwischen Host und Guest OS.",
    ))),
    ("BS", VIRTUALISATION, "VM-Arbeitsspeicher und virtuelle Festplatten", _bullets((
        "Der einer virtuellen Maschine zugewiesene Arbeitsspeicher steht dem Host OS während des Betriebs des "
        "Guest OS nicht zur Verfügung.",
        "Eine feste virtuelle Festplatte ist etwas schneller als eine dynamisch allozierte virtuelle Festplatte.",
        "Bei einer festen virtuellen Festplatte ist keine nachträgliche Vergrößerung der ursprünglich "
        "festgelegten Größe erforderlich.",
        "Eine feste virtuelle Festplatte benötigt sofort den gesamten festgelegten Speicherplatz.",
        "Eine dynamisch allozierte virtuelle Festplatte benötigt zunächst nur wenig Speicherplatz.",
        "Eine dynamisch allozierte virtuelle Festplatte wächst mit dem tatsächlichen Speicherbedarf.",
        "Eine dynamisch allozierte virtuelle Festplatte ist etwas langsamer als eine feste virtuelle Festplatte.",
        "Der benötigte Speicherplatz einer dynamisch allozierten virtuellen Festplatte kann im Laufe der Zeit "
        "stark anwachsen.",
        "Eine dynamisch allozierte virtuelle Festplatte wird bei geringerem Datenbestand nicht automatisch "
        "verkleinert.",
    ))),
    ("BS", VIRTUALISATION, "VM-Dateien und Festplattenformate", _bullets((
        "Virtual Disk Image (VDI) ist das virtuelle Festplattenformat von VirtualBox.",
        "Virtual Machine Disk (VMDK) ist ein virtuelles Festplattenformat von VMware.",
        "Virtual Hard Disk (VHD) ist ein virtuelles Festplattenformat von Microsoft Hyper-V.",
        "Die Datei mit der Endung .vbox enthält die Einstellungen des virtuellen PCs beziehungsweise des "
        "Gast-Systems.",
        "Die Datei mit der Endung .vbox-prev enthält eine vorherige Version der zugehörigen .vbox-Datei.",
        "Die Datei mit der Endung .vdi enthält die virtuelle Festplatte des virtuellen PCs.",
    ))),

    # --- Benutzerkonten und Benutzergruppen ----------------------------------
    ("BS", USERS, "Lokale Benutzerkonten", _bullets((
        "Ein lokales Benutzerkonto kann über die Systemsteuerung unter Benutzerkonten hinzugefügt werden.",
        "Ein lokales Benutzerkonto kann über die Computerverwaltung unter System, Lokale Benutzer und Gruppen "
        "und Benutzer hinzugefügt werden.",
        "Ein lokales Benutzerkonto kann über die Windows-Einstellungen unter Konten hinzugefügt werden.",
    ))),
    ("BS", USERS, "Kontotypen", _bullets((
        "Ein Standardbenutzer kann die meisten Programme verwenden und Einstellungen ändern, die sich nur auf "
        "das eigene Benutzerkonto auswirken.",
        "Ein Administrator besitzt weitreichende Verwaltungsrechte und kann die Einstellungen des gesamten "
        "Computers ändern.",
        "Ein Administrator kann auf Dateien und Apps zugreifen, die auf dem PC gespeichert sind.",
    ))),
    ("BS", USERS, "Benutzerkontensteuerung", _bullets((
        "Die Benutzerkontensteuerung sorgt dafür, dass administrative Änderungen nur mit den entsprechenden "
        "Rechten durchgeführt werden können.",
        "Die Ausführung administrativer Aktionen muss über ein Dialogfeld bestätigt werden.",
        "Administrative Aktionen können dadurch nicht unbemerkt im Hintergrund ausgeführt werden.",
        "Ältere Programme sind möglicherweise nicht entsprechend gekennzeichnet und werden deshalb von der "
        "Benutzerkontensteuerung nicht als Programme erkannt, die Administratorrechte benötigen.",
        "Solche Programme werden dadurch möglicherweise nur mit Standardrechten ausgeführt.",
        "Das Programm kann über einen Rechtsklick und die Auswahl von „Als Administrator ausführen“ mit "
        "Administratorrechten gestartet werden.",
        "„Always notify me when“ benachrichtigt den Benutzer, wenn Apps versuchen, Software zu installieren "
        "oder Änderungen am Computer vorzunehmen.",
        "„Always notify me when“ benachrichtigt den Benutzer auch, wenn er selbst Änderungen an den "
        "Windows-Einstellungen vornimmt.",
        "„Notify me only when apps try to make changes to my computer (default)“ benachrichtigt den Benutzer "
        "nur, wenn Apps Änderungen am Computer vornehmen möchten.",
        "Bei der Standardeinstellung wird der Benutzer nicht benachrichtigt, wenn er selbst Änderungen an den "
        "Windows-Einstellungen vornimmt.",
        "„Notify me only when apps try to make changes to my computer (do not dim my desktop)“ benachrichtigt "
        "den Benutzer nur bei Änderungsversuchen durch Apps, ohne den Desktop abzudunkeln.",
        "„Never notify me when“ deaktiviert Benachrichtigungen, wenn Apps Software installieren oder Änderungen "
        "am Computer vornehmen möchten.",
        "Bei „Never notify me when“ erfolgen auch bei eigenen Änderungen an den Windows-Einstellungen keine "
        "Benachrichtigungen.",
    ))),
    ("BS", USERS, "Benutzergruppen", _bullets((
        "Benutzergruppen dienen dazu, Rechte, Zugriffsberechtigungen und die Zugehörigkeit von Benutzern zu "
        "Gruppen zu verwalten.",
        "Berechtigungen können mehreren Benutzern gleichzeitig über eine Benutzergruppe zugewiesen werden.",
        "Benutzergruppen vereinfachen die Verwaltung von Benutzern und deren Berechtigungen.",
        "Lokale Gruppen sind Benutzergruppen, die nur auf einem bestimmten Computer existieren.",
        "Lokale Gruppen haben keine Auswirkungen auf andere Computer.",
        "Lokale Gruppen können nicht exportiert oder importiert werden.",
        "Windows verfügt auf jedem Computer über lokale Gruppen.",
        "Mitglieder der Gruppe Administratoren besitzen umfassende Verwaltungsrechte auf dem Computer.",
        "Die Gruppe Administratoren verfügt über die höchsten regulären Verwaltungsrechte in Windows.",
        "Administratoren können auf dem Computer grundsätzlich auch auf geschützte Daten zugreifen.",
        "Ein lokaler oder Domänenbenutzer wird bei seiner Erstellung automatisch der Gruppe Benutzer "
        "zugeordnet.",
    ))),
    ("BS", USERS, "Access-Token", _bullets((
        "Ein Access-Token enthält die SID des Benutzers sowie die SIDs der Benutzergruppen, denen der Benutzer "
        "angehört.",
        "Das Access-Token enthält Informationen über die Berechtigungen, die dem angemeldeten Benutzer "
        "zugeordnet sind.",
        "Das Access-Token wird beim Anmelden eines Benutzers erstellt.",
    ))),

    # --- Benutzerprofile -----------------------------------------------------
    ("BS", PROFILES, "Grundlagen des Benutzerprofils", _bullets((
        "Ein Benutzerprofil ist die individuelle Konfiguration und Benutzerumgebung eines Benutzerkontos.",
        "Jeder Benutzer, der sich an einem Rechner anmeldet, besitzt eine eigene Benutzerumgebung.",
        "Die Benutzerumgebung umfasst unter anderem den Desktop, das Hintergrundbild und die eigenen Dateien.",
        "Zur Benutzerumgebung gehören außerdem Favoriten, das Aussehen der Fenster und der Bildschirmschoner.",
        "Auch Einstellungen für E-Mailsoftware und weitere benutzerspezifische Konfigurationen gehören zum "
        "Benutzerprofil.",
        "Der Sinn eines Benutzerprofils besteht darin, dass jeder Benutzer seine Umgebung nach den eigenen "
        "Bedürfnissen konfigurieren kann.",
        "Änderungen eines Benutzers wirken sich nur auf dessen eigenes Benutzerprofil aus.",
        "Andere Benutzerprofile bleiben von den Änderungen eines Benutzers unberührt.",
        "Benutzer können grundsätzlich nur auf Dateien und E-Mails zugreifen, für die sie die entsprechenden "
        "Berechtigungen besitzen.",
        "Ein Benutzerprofil wird bei der ersten Anmeldung des Benutzers am Rechner erstellt.",
    ))),
    ("BS", PROFILES, "Lokale Benutzerprofile", _bullets((
        "Lokale Benutzerprofile werden standardmäßig im Verzeichnis C:\\Users\\{Benutzername} gespeichert.",
        "Der Ordner Desktop enthält die Dateien und Verknüpfungen des Benutzerdesktops.",
        "Der Ordner Documents enthält die persönlichen Dokumente des Benutzers.",
        "Der Ordner Downloads enthält heruntergeladene Dateien des Benutzers.",
        "Der Ordner Pictures enthält die Bilder des Benutzers.",
        "Der Ordner Videos enthält die Videos des Benutzers.",
        "Der Ordner Music enthält die Musikdateien des Benutzers.",
        "Der Ordner AppData enthält anwendungsbezogene und benutzerspezifische Einstellungen und Daten.",
        "Der Ordner OneDrive kann die lokal eingebundenen beziehungsweise synchronisierten OneDrive-Dateien "
        "enthalten.",
        "C:\\Users\\Public ist ein öffentliches Benutzerverzeichnis, das mehreren Benutzern zur Verfügung steht.",
        "Die Umgebungsvariable %USERPROFILE% verweist auf das Profilverzeichnis des aktuell angemeldeten "
        "Benutzers.",
        "Die Umgebungsvariable %APPDATA% verweist standardmäßig auf den Roaming-Unterordner AppData des "
        "Benutzerprofils.",
        "Die Umgebungsvariable %LOCALAPPDATA% verweist auf den Local-Unterordner AppData des Benutzerprofils.",
        "Die Umgebungsvariable %TEMP% verweist auf das temporäre Verzeichnis des Benutzers.",
    ))),
    ("BS", PROFILES, "Servergespeicherte Benutzerprofile", _bullets((
        "Servergespeicherte Benutzerprofile werden auch als Roamingbenutzerprofile bezeichnet.",
        "Das Benutzerprofil wird auf einem Server gespeichert.",
        "Bei der Anmeldung wird das servergespeicherte Benutzerprofil auf den Computer heruntergeladen.",
        "Änderungen am Benutzerprofil werden beim Abmelden mit dem Server synchronisiert.",
        "Benutzer benötigen auf jedem Computer kein vollständig neues Benutzerprofil.",
        "Ein servergespeichertes Benutzerprofil kann auf mehreren Computern verwendet werden.",
        "Änderungen am Benutzerprofil werden beim Abmelden automatisch mit dem Server synchronisiert.",
    ))),
)


