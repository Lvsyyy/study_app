"""The BS content: boot, firmware, file systems, disks, partitions, VMs, accounts.

Written from the BS question catalogue. Each entry is a claim about a unit,
never a question; a gap is marked with %%markers%% and stored as its own field.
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
    ROLE_TASK,
)

from .statement_spec import S, ST, T, U

BS = (
    T(
        "Bootvorgang",
        (
            ST(
                "POST",
                (
                    U(
                        "POST",
                        [
                            S("Der %%Power-On Self-Test%% ist ein Selbsttest, der nach dem Einschalten des PCs durchgeführt wird.", ROLE_DEFINITION),
                            S("Beim Hochfahren wird überprüft, ob die grundlegenden Komponenten des Gerätes funktionsfähig sind.", ROLE_TASK),
                            S("Fehler werden häufig durch akustische oder visuelle Signale gemeldet.", ROLE_MERKMAL),
                            S("Ein visuelles Signal kann durch eine Kontrollleuchte am Mainboard angezeigt werden.", ROLE_EXAMPLE),
                        ],
                        abbreviation="POST",
                        spelled_out="Power On Self Test",
                    ),
                    U(
                        "CPU",
                        [
                            S("Die Funktionsfähigkeit der %%CPU%% wird während des POST überprüft.", ROLE_MERKMAL),
                            S("Der Prozessor führt alle Rechenbefehle aus, die ein Programm enthält.", ROLE_DEFINITION),
                            S("Die Recheneinheit und die Steuerung sitzen in einem gemeinsamen Baustein.", ROLE_MERKMAL),
                        ],
                        abbreviation="CPU",
                        spelled_out="Central Processing Unit",
                    ),
                    U(
                        "CMOS",
                        [
                            S("Das %%CMOS%% ist ein kleiner Speicher, der die Grundkonfiguration des Rechners hält.", ROLE_DEFINITION),
                            S("Eine Batterie auf der Hauptplatine versorgt die Bausteine auch ohne Netzstrom.", ROLE_MERKMAL),
                            S("Uhrzeit und Einstellungen bleiben erhalten, solange die Batterie Strom liefert.", ROLE_MERKMAL),
                        ],
                        abbreviation="CMOS",
                        spelled_out="Complementary Metal Oxide Semiconductor",
                    ),
                    U(
                        "Cache",
                        [
                            S("Ein kleiner, sehr schneller Zwischenspeicher hält häufig benötigte Daten für den Prozessor bereit.", ROLE_DEFINITION),
                            S("Der Zwischenspeicher liegt direkt im Prozessor oder auf der Hauptplatine.", ROLE_MERKMAL),
                            S("Der CPU-nahe Zwischenspeicher wird während des POST auf seine Funktionsfähigkeit überprüft.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Arbeitsspeicher",
                        [
                            S("Die ersten 64 Kilobyte des %%Arbeitsspeichers%% werden während des POST überprüft.", ROLE_MERKMAL),
                            S("Die Bausteine stecken in Steckplätzen auf der Hauptplatine und lassen sich austauschen.", ROLE_MERKMAL),
                            S("Gespeicherte Daten gehen beim Ausschalten verloren, weil die Bausteine keinen Strom mehr haben.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Grafiksystem",
                        [
                            S("Das %%Grafiksystem%% erzeugt die Bildausgabe auf dem Monitor.", ROLE_DEFINITION),
                            S("Der Grafikspeicher und die Grafik-Ausgabe werden während des POST überprüft.", ROLE_MERKMAL),
                            S("Für die Ausgabe sorgt ein eigener Baustein mit eigenem Speicher.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Ablauf des Bootvorgangs",
                (
                    U(
                        "Bootvorgang",
                        [
                            S("Der PC wird eingeschaltet, um den Startvorgang zu beginnen.", ROLE_EXAMPLE, position=1),
                            S("Die Firmware wird geladen und übernimmt die grundlegende Hardwarekonfiguration.", ROLE_EXAMPLE, position=2),
                            S("Der Selbsttest prüft die grundlegenden Komponenten auf ihre Funktionsfähigkeit.", ROLE_EXAMPLE, position=3),
                            S("Die gespeicherte Grundkonfiguration wird aus dem batteriegepufferten Speicher gelesen.", ROLE_EXAMPLE, position=4),
                            S("Der Bootloader lädt das Betriebssystem und übergibt die Steuerung an dieses.", ROLE_EXAMPLE, position=5),
                            S("Der Ablauf endet, sobald das Betriebssystem vollständig geladen ist.", ROLE_PLAIN),
                        ],
                    ),
                ),
            ),
            ST(
                "Fehlererkennung und Fehlermeldungen",
                (
                    U(
                        "Signalton",
                        [
                            S("Ein Signalton macht auf einen Fehler aufmerksam, den der Selbsttest gefunden hat.", ROLE_MERKMAL),
                            S("Die Anzahl und die Folge der Töne geben einen Hinweis auf die betroffene Komponente.", ROLE_MERKMAL),
                            S("Ein kurzer Ton bestätigt den erfolgreichen Abschluss des Selbsttests.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Kontrollleuchte",
                        [
                            S("Eine Leuchtdiode auf der Hauptplatine zeigt den Zustand während des Starts an.", ROLE_MERKMAL),
                            S("Dauerhaftes Leuchten kann auf einen Fehler der Hardware hinweisen.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Fehlermeldung",
                        [
                            S("Eine Meldung auf dem Bildschirm nennt die Komponente, die nicht funktionsfähig ist.", ROLE_DEFINITION),
                            S("Eine Anzeige auf dem Bildschirm setzt eine funktionierende Bildausgabe voraus.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
        ),
        pool=2,
    ),
    T(
        "BIOS und UEFI",
        (
            ST(
                "Speicherstrukturen",
                (
                    U(
                        "Master Boot Record",
                        [
                            S("Der %%Master Boot Record%% liegt im ersten Sektor eines Datenträgers.", ROLE_DEFINITION),
                            S("Die Partitionstabelle erlaubt auf einem Datenträger höchstens vier primäre Partitionen.", ROLE_MERKMAL, key="MaxPartitionen"),
                            S("Ältere Systeme unterstützen damit Datenträger bis zu zwei Terabyte.", ROLE_MERKMAL, key="MaxDatenträger"),
                        ],
                        abbreviation="MBR",
                        spelled_out="Master Boot Record",
                    ),
                    U(
                        "GUID Partition Table",
                        [
                            S("Die %%GUID Partition Table%% ist die moderne Struktur für die Partitionierung.", ROLE_DEFINITION),
                            S("Die Struktur unterstützt unter Windows bis zu 128 Partitionen.", ROLE_MERKMAL, key="MaxPartitionen"),
                            S("Datenträger mit bis zu 18 Exabyte werden von dieser Struktur unterstützt.", ROLE_MERKMAL, key="MaxDatenträger"),
                        ],
                        abbreviation="GPT",
                        spelled_out="GUID Partition Table",
                    ),
                ),
            ),
            ST(
                "BIOS und UEFI Grundlagen",
                (
                    U(
                        "BIOS",
                        [
                            S("Das %%BIOS%% ist die Firmware, die den Rechner nach dem Einschalten startet.", ROLE_DEFINITION),
                            S("Die Software liegt in einem Festwertspeicher auf der Hauptplatine.", ROLE_MERKMAL),
                            S("Die Software stellt dem Betriebssystem grundlegende Ein- und Ausgabefunktionen bereit.", ROLE_MERKMAL),
                        ],
                        abbreviation="BIOS",
                        spelled_out="Basic Input/Output System",
                    ),
                    U(
                        "UEFI",
                        [
                            S("Das %%UEFI%% ist eine erweiterbare Firmware-Schnittstelle mit grafischer Bedienoberfläche.", ROLE_DEFINITION),
                            S("Die Oberfläche lässt sich mit Maus und Tastatur bedienen.", ROLE_MERKMAL),
                            S("Die Firmware bereitet die Hardware für den Start des Betriebssystems vor.", ROLE_MERKMAL),
                        ],
                        abbreviation="UEFI",
                        spelled_out="Unified Extensible Firmware Interface",
                    ),
                ),
            ),
            ST(
                "Aufgaben beim Booten",
                (
                    U(
                        "Bootloader",
                        [
                            S("Der %%Bootloader%% lädt den Kernel des Betriebssystems in den Arbeitsspeicher.", ROLE_DEFINITION),
                            S("Ein kleines Programm übernimmt nach der Firmware die weitere Steuerung des Starts.", ROLE_MERKMAL),
                            S("Das Programm wird von der Firmware geladen und führt danach das Betriebssystem aus.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Hardwareinitialisierung",
                        [
                            S("Die %%Hardwareinitialisierung%% legt Adressen und Betriebsarten der angeschlossenen Geräte fest.", ROLE_DEFINITION),
                            S("Vor dem Start des Betriebssystems werden die Komponenten geprüft und eingerichtet.", ROLE_MERKMAL),
                            S("Die Firmware vergibt dabei Adressbereiche und legt die Betriebsart der Geräte fest.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "BIOS vs. UEFI",
                (
                    U(
                        "Extensible Firmware Interface",
                        [
                            S("Die %%Extensible Firmware Interface%% war eine herstellerspezifische Schnittstelle für Itanium-Systeme.", ROLE_DEFINITION),
                            S("Die Schnittstelle wurde später standardisiert und von mehreren Herstellern weiterentwickelt.", ROLE_MERKMAL),
                            S("Die Spezifikation entstand ursprünglich für die 64-Bit-Itanium-Architektur von Intel.", ROLE_MERKMAL),
                        ],
                        abbreviation="EFI",
                        spelled_out="Extensible Firmware Interface",
                    ),
                    U(
                        "Bootzeit",
                        [
                            S("Moderne Firmware startet den Rechner schneller als die klassische Variante.", ROLE_ADVANTAGE),
                            S("Große Datenträger werden ohne zusätzliche Treiber direkt erkannt.", ROLE_ADVANTAGE),
                        ],
                    ),
                    U(
                        "Hardwareunterstützung",
                        [
                            S("Moderne Firmware unterstützt aktuelle Hardware umfangreicher als die klassische Variante.", ROLE_ADVANTAGE),
                            S("Neue Geräte werden ohne zusätzliche Erweiterungen sofort erkannt.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Secure Boot",
                (
                    U(
                        "Secure Boot",
                        [
                            S("%%Secure Boot%% prüft digitale Signaturen, bevor Software gestartet wird.", ROLE_DEFINITION),
                            S("Nur vertrauenswürdige Software erhält die Freigabe zum Start.", ROLE_MERKMAL),
                            S("Veraltete Firmware kann Probleme mit der Unterstützung verursachen.", ROLE_DISADVANTAGE),
                        ],
                    ),
                ),
            ),
            ST(
                "Bootreihenfolge",
                (
                    U(
                        "Bootreihenfolge",
                        [
                            S("Die %%Bootreihenfolge%% legt fest, welches Gerät zuerst nach einem startfähigen System durchsucht wird.", ROLE_DEFINITION),
                            S("Die Reihenfolge lässt sich im Boot-Priority-Menü der Firmware verändern.", ROLE_MERKMAL),
                            S("Ein USB-Stick lässt sich so vor der Festplatte einordnen.", ROLE_EXAMPLE),
                        ],
                    ),
                ),
            ),
        ),
        pool=2,
    ),
    T(
        "BIOS-Update",
        (
            ST(
                "BIOS-Version identifizieren",
                (
                    U(
                        "BIOS-Version",
                        [
                            S("Die %%BIOS-Version%% lässt sich unter Windows über die Systeminformationen anzeigen.", ROLE_DEFINITION),
                            S("Der Befehl MsInfo32 öffnet die passende Übersicht der Systeminformationen.", ROLE_EXAMPLE),
                            S("Die Angabe erscheint beim Start des Rechners auch auf dem Bildschirm.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Vorbereitung und Durchführung",
                (
                    U(
                        "BIOS-Update",
                        [
                            S("Mainboard und installierte Firmware-Version werden vor dem Beginn identifiziert.", ROLE_EXAMPLE, position=1),
                            S("Die passenden Dateien werden auf der Website des Herstellers heruntergeladen.", ROLE_EXAMPLE, position=2),
                            S("Ein Datenbackup wichtiger Dateien wird vor dem Schreiben erstellt.", ROLE_EXAMPLE, position=3),
                            S("Die geeignete Methode wird ausgewählt und der Schreibschutz deaktiviert.", ROLE_EXAMPLE, position=4),
                            S("Nach dem Schreiben wird das CMOS gelöscht und die Stromversorgung getrennt.", ROLE_EXAMPLE, position=5),
                        ],
                    ),
                ),
            ),
            ST(
                "Backup und Wiederherstellung",
                (
                    U(
                        "Datenbackup",
                        [
                            S("Ein %%Datenbackup%% sichert wichtige Dateien auf einem anderen Datenträger.", ROLE_DEFINITION),
                            S("Bei einem fehlgeschlagenen Update kann der Rechner danach nicht mehr starten.", ROLE_JUSTIFICATION),
                            S("Über die gesicherte Festplatte bleibt der sofortige Zugriff auf die Daten möglich.", ROLE_ADVANTAGE),
                            S("Die gesicherten Daten bleiben auch nach einem Ausfall des Rechners verfügbar.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Update-Methoden",
                (
                    U(
                        "Update-Methode",
                        [
                            S("Die %%Update-Methode%% bestimmt, ob das Schreiben aus Windows, aus dem Firmware-Menü oder unter DOS erfolgt.", ROLE_DEFINITION),
                            S("Für ältere Hauptplatinen ist ein startfähiges Medium mit einem einfachen System nötig.", ROLE_MERKMAL),
                            S("Die Datei lässt sich auch auf einem USB-Stick bereitstellen und von dort starten.", ROLE_EXAMPLE),
                        ],
                    ),
                ),
            ),
        ),
        pool=2,
    ),
    T(
        "Dateisysteme",
        (
            ST(
                "Grundlagen",
                (
                    U(
                        "Dateisystem",
                        [
                            S("Ein %%Dateisystem%% legt fest, wie Dateien auf einem Speichermedium abgelegt und geordnet werden.", ROLE_DEFINITION),
                            S("Namen, Ordner und freie Bereiche eines Datenträgers werden dabei verwaltet.", ROLE_MERKMAL),
                            S("Ohne diese Verwaltung ließen sich gespeicherte Daten nicht gezielt wiederfinden.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "NTFS und FAT",
                (
                    U(
                        "New Technology File System",
                        [
                            S("Das %%NTFS%% ist das Standard-Dateisystem für Systemlaufwerke unter Windows.", ROLE_DEFINITION),
                            S("Dateien mit bis zu 16 TByte und Partitionen mit bis zu 256 TByte werden unterstützt.", ROLE_MERKMAL, key="MaxDateigröße"),
                            S("Zugriffsrechte und Verschlüsselung gehören zu den unterstützten Funktionen.", ROLE_MERKMAL, key="Funktionsumfang"),
                        ],
                        abbreviation="NTFS",
                        spelled_out="New Technology File System",
                    ),
                    U(
                        "File Allocation Table",
                        [
                            S("Die %%File Allocation Table%% ist ein älteres Dateisystem für Wechseldatenträger.", ROLE_DEFINITION),
                            S("Dateien mit höchstens vier Gigabyte lassen sich darin speichern.", ROLE_MERKMAL, key="MaxDateigröße"),
                            S("Zugriffsrechte und Besitzerinformationen werden von diesem Format nicht gespeichert.", ROLE_MERKMAL, key="Funktionsumfang"),
                        ],
                        abbreviation="FAT",
                        spelled_out="File Allocation Table",
                    ),
                ),
            ),
            ST(
                "Speicherplatz und Cluster",
                (
                    U(
                        "Cluster",
                        [
                            S("Ein %%Cluster%% ist die kleinste Einheit, die ein Dateisystem auf dem Datenträger belegt.", ROLE_DEFINITION),
                            S("Die Blockgröße entscheidet, wie viel Platz eine kleine Datei mindestens belegt.", ROLE_MERKMAL),
                            S("Bei großen Blöcken verschwenden viele kleine Dateien Speicherplatz.", ROLE_MERKMAL),
                            S("Moderne Systeme verwenden Blockgrößen von vier oder acht Kilobyte.", ROLE_EXAMPLE),
                        ],
                    ),
                ),
            ),
            ST(
                "Dateiattribute und Sicherheit",
                (
                    U(
                        "Dateiattribute",
                        [
                            S("%%Dateiattribute%% speichern zusätzliche Informationen zu einer Datei im Dateisystem.", ROLE_DEFINITION),
                            S("Die Herkunft einer Datei kann dort vermerkt sein.", ROLE_MERKMAL),
                            S("Die Meldung über einen Internetspeicherort stammt aus dieser Angabe.", ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Encrypting File System",
                        [
                            S("Das %%Encrypting File System%% verschlüsselt einzelne Dateien unter Windows.", ROLE_DEFINITION),
                            S("Nur berechtigte Benutzer können verschlüsselte Dateien nach der Anmeldung öffnen.", ROLE_MERKMAL),
                            S("Die Funktion ist fester Bestandteil des NTFS-Dateisystems von Windows.", ROLE_MERKMAL),
                        ],
                        abbreviation="EFS",
                        spelled_out="Encrypting File System",
                    ),
                    U(
                        "Zugriffsrechte",
                        [
                            S("%%Zugriffsrechte%% legen fest, welche Benutzer eine Datei lesen oder ändern dürfen.", ROLE_DEFINITION),
                            S("Berechtigungen lassen sich für einzelne Benutzer und für Gruppen vergeben.", ROLE_MERKMAL),
                            S("Ohne diese Berechtigungen bleibt eine Datei für andere Konten gesperrt.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
        ),
        pool=2,
    ),
    T(
        "NTFS-Struktur",
        (
            ST(
                "Wiederherstellung gelöschter Dateien",
                (
                    U(
                        "Gelöschte Datei",
                        [
                            S("Eine %%gelöschte Datei%% wird häufig nur als gelöscht markiert.", ROLE_DEFINITION),
                            S("Die belegten Speicherbereiche bleiben erhalten, bis sie überschrieben werden.", ROLE_MERKMAL),
                            S("Deshalb lassen sich solche Dateien mit geeigneter Software wiederherstellen.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Master File Table (MFT)",
                (
                    U(
                        "Master File Table",
                        [
                            S("Die %%Master File Table%% enthält Einträge zu Dateien und deren Attributen.", ROLE_DEFINITION),
                            S("Kleine Dateien bis etwa 800 Bytes werden direkt darin gespeichert.", ROLE_MERKMAL),
                            S("Bei größeren Dateien steht dort ein Verweis auf die belegten Cluster.", ROLE_MERKMAL),
                        ],
                        abbreviation="MFT",
                        spelled_out="Master File Table",
                    ),
                ),
            ),
            ST(
                "Cluster-Zeiger",
                (
                    U(
                        "Cluster-Zeiger",
                        [
                            S("Ein %%Cluster-Zeiger%% verweist auf das Start-Cluster einer Datei.", ROLE_DEFINITION),
                            S("Zusätzlich nennt der Eintrag die Anzahl der belegten Cluster.", ROLE_MERKMAL),
                            S("Für jedes Fragment einer Datei wird ein eigener Eintrag angelegt.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
        ),
        pool=2,
    ),
    T(
        "Festplatten",
        (
            ST(
                "Aufbau einer Festplatte",
                (
                    U(
                        "Festplatte",
                        [
                            S("Eine %%Festplatte%% besteht aus mechanischen und elektronischen Komponenten.", ROLE_DEFINITION),
                            S("Platter, Spindel, Aktorarm und Schreib-/Leseköpfe gehören zum Aufbau.", ROLE_MERKMAL),
                            S("Schnittstelle, Jumperfeld und Stromversorgung ergänzen die mechanischen Baugruppen.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Spuren, Sektoren, Zylinder und Köpfe",
                (
                    U(
                        "Spur",
                        [
                            S("Eine %%Spur%% ist ein schmaler, ringförmiger Streifen auf einer Plattenseite.", ROLE_DEFINITION),
                            S("Die äußere Lage am Rand der Scheibe trägt die Nummer null.", ROLE_MERKMAL),
                            S("Die höchste Nummer liegt an der Achse der Scheibe.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Sektor",
                        [
                            S("Ein %%Sektor%% ist ein kleiner Abschnitt einer Spur, in dem Daten gespeichert werden.", ROLE_DEFINITION),
                            S("Mehrere solcher Abschnitte werden zu einem Cluster zusammengefasst.", ROLE_MERKMAL),
                            S("Üblicherweise umfasst ein solcher Abschnitt genau 512 Byte an Nutzdaten.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Zylinder",
                        [
                            S("Ein %%Zylinder%% besteht aus den Spuren aller Plattenseiten mit derselben Spurnummer.", ROLE_DEFINITION),
                            S("Zum nullten gehören die Spuren null aller Plattenseiten.", ROLE_MERKMAL),
                            S("Der Begriff fasst mehrere übereinanderliegende Spuren aller Plattenseiten zusammen.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Schreib-/Lesekopf",
                        [
                            S("Ein %%Schreib-/Lesekopf%% liest die Daten von der Oberfläche einer Platte.", ROLE_DEFINITION),
                            S("Die Elektronik wählt genau einen Kopf aus und arbeitet nur mit diesem.", ROLE_MERKMAL),
                            S("Die übrigen Spuren des Zylinders bleiben währenddessen unberührt.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Zugriffszeit und Geschwindigkeit",
                (
                    U(
                        "Zugriffszeit",
                        [
                            S("Die %%Zugriffszeit%% gibt an, wie lange der Zugriff auf eine Spur dauert.", ROLE_DEFINITION),
                            S("Die Gesamtdauer ergibt sich aus der Suchzeit und der Umdrehungsverzögerung.", ROLE_MERKMAL),
                            S("Ein großer Teil der Zeit entfällt auf das Positionieren des Arms.", ROLE_MERKMAL),
                            S("Bewegliche Teile begrenzen die mögliche Geschwindigkeit des Laufwerks.", ROLE_JUSTIFICATION),
                        ],
                    ),
                    U(
                        "Suchzeit",
                        [
                            S("Die %%Suchzeit%% beschreibt die Zeit, bis der Schwungarm die gewünschte Spur erreicht.", ROLE_DEFINITION),
                            S("Der Weg des Arms über die Scheibe bestimmt die Dauer.", ROLE_MERKMAL),
                            S("Der Wert wird als Average Seek Time angegeben.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Umdrehungsverzögerung",
                        [
                            S("Die %%Umdrehungsverzögerung%% ist die Wartezeit, bis der gewünschte Block unter dem Kopf liegt.", ROLE_DEFINITION),
                            S("Die Drehgeschwindigkeit der Scheiben bestimmt diese Wartezeit allein.", ROLE_MERKMAL),
                            S("Der Wert hängt ausschließlich von der Drehzahl der Scheiben ab.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Kapazitätsberechnung",
                (
                    U(
                        "Kapazität",
                        [
                            S("Die %%Kapazität%% einer Scheibe ergibt sich aus Spuren, Sektoren und Bytes pro Sektor.", ROLE_DEFINITION),
                            S("Bei der Gesamtkapazität wird zusätzlich die Anzahl der Köpfe berücksichtigt.", ROLE_MERKMAL),
                            S("Eine Spur umfasst 63 Abschnitte mit jeweils 512 Byte.", ROLE_EXAMPLE),
                            S("Die Werte werden für die Berechnung miteinander multipliziert.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
        ),
        pool=2,
    ),
    T(
        "Partitionierung",
        (
            ST(
                "Primäre und aktive Partitionen",
                (
                    U(
                        "Primäre Partition",
                        [
                            S("Eine %%primäre Partition%% ist ein abgegrenzter Bereich, von dem ein Betriebssystem gestartet werden kann.", ROLE_DEFINITION),
                            S("Bei der älteren Einteilung sind höchstens vier solcher Bereiche möglich.", ROLE_MERKMAL),
                            S("Jeder Bereich besitzt Anfang und Ende in der Partitionstabelle.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Aktive Partition",
                        [
                            S("Eine %%aktive Partition%% enthält die Startdateien des Betriebssystems.", ROLE_DEFINITION),
                            S("Der Start des PCs ist nur über diesen gekennzeichneten Bereich möglich.", ROLE_MERKMAL),
                            S("Nur eine primäre Partition kann als aktiv gekennzeichnet sein.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Erweiterte und logische Partitionen",
                (
                    U(
                        "Erweiterte Partition",
                        [
                            S("Eine %%erweiterte Partition%% dient als Container für weitere Bereiche.", ROLE_DEFINITION),
                            S("Bei der älteren Einteilung entsteht der Container, wenn mehr als vier Bereiche nötig sind.", ROLE_MERKMAL),
                            S("Der Container selbst ist nicht startfähig und wird nicht als Datenlaufwerk verwendet.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Logische Partition",
                        [
                            S("Eine %%logische Partition%% ist ein eigener Bereich innerhalb des Containers.", ROLE_DEFINITION),
                            S("Der Bereich kann ein eigenes Laufwerk mit eigenem Buchstaben bilden.", ROLE_MERKMAL),
                            S("Ein direkter Start ist bei der älteren Einteilung nicht vorgesehen.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Weitere Partitionstypen",
                (
                    U(
                        "Systempartition",
                        [
                            S("Die %%Systempartition%% enthält die Dateien, die zum Starten des Betriebssystems nötig sind.", ROLE_DEFINITION),
                            S("Der Bootloader liegt auf diesem Bereich der Festplatte.", ROLE_MERKMAL),
                            S("Ohne diesen Bereich kann das System nicht starten.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Startpartition",
                        [
                            S("Die %%Startpartition%% ist der Bereich, auf dem das Betriebssystem installiert ist.", ROLE_DEFINITION),
                            S("Der Bereich kann von der Systempartition getrennt sein.", ROLE_MERKMAL),
                            S("Auf diesem Laufwerk liegen die Programme und Einstellungen des Systems.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
        ),
        pool=2,
    ),
    T(
        "Virtualisierung",
        (
            ST(
                "Virtuelle PCs und Vorteile",
                (
                    U(
                        "Virtueller PC",
                        [
                            S("Ein %%virtueller PC%% ist ein softwarebasierter Computer innerhalb einer Virtualisierungssoftware.", ROLE_DEFINITION),
                            S("Ein zusätzlicher physischer Rechner ist dafür nicht erforderlich.", ROLE_MERKMAL),
                            S("Mehrere Systeme lassen sich auf einer physischen Hardware gleichzeitig betreiben.", ROLE_ADVANTAGE),
                            S("Die Hardwarekonfiguration lässt sich ohne vollständige Neuinstallation ändern.", ROLE_ADVANTAGE),
                        ],
                    ),
                    U(
                        "Altsystem",
                        [
                            S("Ältere Betriebssysteme laufen mithilfe einer virtuellen Maschine auf neuer Hardware.", ROLE_ADVANTAGE),
                            S("Die alte Software muss dafür nicht ersetzt werden.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Virtualisierungsplattformen",
                (
                    U(
                        "VirtualBox",
                        [
                            S("%%VirtualBox%% ist eine Virtualisierungsplattform zur Erstellung virtueller Maschinen.", ROLE_DEFINITION),
                            S("Snapshots, Drag-and-drop und gemeinsame Ordner werden dabei unterstützt.", ROLE_MERKMAL),
                            S("USB-Geräte lassen sich direkt in virtuelle Maschinen einbinden.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "VMware",
                        [
                            S("%%VMware%% ist eine Virtualisierungsplattform zur Erstellung virtueller Maschinen.", ROLE_DEFINITION),
                            S("Die Player-Variante verzichtet im Vergleich zur Pro-Variante auf Snapshots.", ROLE_MERKMAL),
                            S("Das zugehörige virtuelle Festplattenformat trägt die Bezeichnung VMDK.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Hyper-V",
                        [
                            S("%%Hyper-V%% ist eine Virtualisierungsplattform von Microsoft für Windows.", ROLE_DEFINITION),
                            S("Eine dynamische Arbeitsspeicherverwaltung wird für virtuelle Maschinen unterstützt.", ROLE_ADVANTAGE),
                            S("Der Wechsel des Mauszeigers zwischen Wirt und Gast ist nicht flüssig möglich.", ROLE_DISADVANTAGE),
                        ],
                    ),
                ),
            ),
            ST(
                "Snapshots und Shared Folders",
                (
                    U(
                        "Snapshot",
                        [
                            S("Ein %%Snapshot%% speichert den aktuellen Zustand einer virtuellen Maschine.", ROLE_DEFINITION),
                            S("Der gespeicherte Zustand lässt sich jederzeit vollständig wiederherstellen.", ROLE_MERKMAL),
                            S("Eine Sicherung auf einem anderen Datenträger wird dadurch nicht ersetzt.", ROLE_DISADVANTAGE),
                        ],
                    ),
                    U(
                        "Shared Folders",
                        [
                            S("%%Shared Folders%% sind gemeinsam genutzte Ordner zwischen Wirt und Gast.", ROLE_DEFINITION),
                            S("Daten lassen sich darüber zwischen beiden Systemen austauschen.", ROLE_MERKMAL),
                            S("Der Ordner erscheint in beiden Systemen unter einem gemeinsamen Namen.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Shared Clipboard",
                        [
                            S("%%Shared Clipboard%% ist die gemeinsame Zwischenablage von Wirt und Gast.", ROLE_DEFINITION),
                            S("Kopierte Inhalte stehen in beiden Systemen zur Verfügung.", ROLE_MERKMAL),
                            S("Text lässt sich damit zwischen Wirt und Gast einfügen.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Host OS und Guest OS",
                (
                    U(
                        "Host OS",
                        [
                            S("Das %%Host OS%% ist das Betriebssystem, das direkt auf der physischen Hardware läuft.", ROLE_DEFINITION),
                            S("Die Installation stellt den virtuellen Maschinen Prozessorzeit und Speicher bereit.", ROLE_MERKMAL),
                            S("Die physische Hardware wird von diesem System verwaltet.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Guest OS",
                        [
                            S("Das %%Guest OS%% läuft innerhalb einer virtuellen Maschine auf emulierter Hardware.", ROLE_DEFINITION),
                            S("Die Gasterweiterungen werden innerhalb dieses Systems nachträglich nachinstalliert.", ROLE_MERKMAL),
                            S("Das System greift über die emulierte Hardware auf den Wirt zu.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Gasterweiterungen",
                        [
                            S("%%Gasterweiterungen%% verbessern die Leistung und Integration einer virtuellen Maschine.", ROLE_DEFINITION),
                            S("Die Zusatzsoftware wird innerhalb des laufenden Gast-Betriebssystems installiert.", ROLE_MERKMAL),
                            S("Die Zusatzsoftware ermöglicht gemeinsame Ordner und eine gemeinsame Zwischenablage.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "VM-Speicher und virtuelle Festplatten",
                (
                    U(
                        "VM-Arbeitsspeicher",
                        [
                            S("Der zugewiesene %%VM-Arbeitsspeicher%% steht dem Wirtssystem während des Betriebs nicht zur Verfügung.", ROLE_DEFINITION),
                            S("Die Größe wird beim Anlegen der virtuellen Maschine festgelegt.", ROLE_MERKMAL),
                            S("Der Wert muss kleiner bleiben als der Arbeitsspeicher des Wirtsrechners.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Virtuelle Festplatte",
                        [
                            S("Eine feste %%virtuelle Festplatte%% belegt sofort den gesamten festgelegten Speicherplatz.", ROLE_DEFINITION),
                            S("Eine dynamisch allozierte Variante wächst mit dem tatsächlichen Speicherbedarf.", ROLE_MERKMAL),
                            S("Die feste Variante ist etwas schneller als die dynamisch wachsende.", ROLE_ADVANTAGE),
                            S("Bei geringerem Datenbestand wird die wachsende Variante nicht automatisch kleiner.", ROLE_DISADVANTAGE),
                        ],
                    ),
                    U(
                        "Virtuelles Festplattenformat",
                        [
                            S("Das %%Virtual Disk Image%% ist das Festplattenformat von VirtualBox.", ROLE_DEFINITION),
                            S("Alle Dateien dieses Formats tragen die Endung .vdi.", ROLE_MERKMAL),
                            S("Virtual Machine Disk ist das Festplattenformat von VMware mit der Endung .vmdk.", ROLE_MERKMAL),
                            S("Virtual Hard Disk ist das Festplattenformat von Hyper-V mit der Endung .vhd.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "VM-Dateien",
                (
                    U(
                        "VM-Dateien",
                        [
                            S("Die Datei mit der Endung .vbox enthält die Einstellungen der virtuellen Maschine.", ROLE_DEFINITION),
                            S("Die Datei mit der Endung .vbox-prev enthält eine vorherige Version der Konfiguration.", ROLE_DEFINITION),
                            S("Die Datei mit der Endung .vdi enthält die virtuelle Festplatte des Systems.", ROLE_DEFINITION),
                        ],
                    ),
                ),
            ),
        ),
        pool=2,
    ),
    T(
        "Benutzerkonten und Benutzergruppen",
        (
            ST(
                "Lokale Benutzerkonten",
                (
                    U(
                        "Lokales Benutzerkonto",
                        [
                            S("Ein %%lokales Benutzerkonto%% existiert nur auf dem jeweiligen Computer.", ROLE_DEFINITION),
                            S("Angelegt wird es über Systemsteuerung, Computerverwaltung oder Windows-Einstellungen.", ROLE_EXAMPLE),
                            S("Für die Anmeldung wird ein eigenes Kennwort vergeben.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Kontotypen",
                (
                    U(
                        "Standardbenutzer",
                        [
                            S("Ein %%Standardbenutzer%% darf die meisten Programme des Systems verwenden.", ROLE_DEFINITION),
                            S("Änderungen wirken sich nur auf das eigene Benutzerkonto aus.", ROLE_MERKMAL),
                            S("Systemweite Einstellungen lassen sich damit nicht dauerhaft verändern.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Administrator",
                        [
                            S("Ein %%Administrator%% besitzt weitreichende Verwaltungsrechte am gesamten Computer.", ROLE_DEFINITION),
                            S("Einstellungen des gesamten Computers können jederzeit geändert werden.", ROLE_MERKMAL),
                            S("Software lässt sich damit für alle Benutzer installieren.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Benutzerkontensteuerung",
                (
                    U(
                        "Benutzerkontensteuerung",
                        [
                            S("Die %%Benutzerkontensteuerung%% sorgt dafür, dass administrative Änderungen nur mit entsprechenden Rechten erfolgen.", ROLE_DEFINITION),
                            S("Administrative Aktionen müssen über ein Dialogfeld bestätigt werden.", ROLE_MERKMAL),
                            S("Dadurch laufen solche Aktionen nicht unbemerkt im Hintergrund ab.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Benutzergruppen",
                (
                    U(
                        "Benutzergruppe",
                        [
                            S("Eine %%Benutzergruppe%% fasst Benutzer mit gleichen Rechten zusammen.", ROLE_DEFINITION),
                            S("Berechtigungen lassen sich mehreren Benutzern gleichzeitig über die Gruppe zuweisen.", ROLE_ADVANTAGE),
                            S("Die Verwaltung von Benutzern und Rechten wird dadurch vereinfacht.", ROLE_ADVANTAGE),
                        ],
                    ),
                    U(
                        "Lokale Gruppe",
                        [
                            S("Eine %%lokale Gruppe%% existiert nur auf einem bestimmten Computer.", ROLE_DEFINITION),
                            S("Der Zusammenschluss hat keine Auswirkungen auf andere Computer.", ROLE_MERKMAL),
                            S("Ein Export oder Import der Gruppe ist nicht möglich.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Administratoren",
                        [
                            S("Die Gruppe %%Administratoren%% besitzt die höchsten regulären Verwaltungsrechte.", ROLE_DEFINITION),
                            S("Mitglieder können grundsätzlich auf geschützte Daten des Systems zugreifen.", ROLE_MERKMAL),
                            S("Bei der Erstellung wird ein Konto automatisch der Gruppe Benutzer zugeordnet.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Access-Token",
                (
                    U(
                        "Access-Token",
                        [
                            S("Ein %%Access-Token%% enthält die SID des Benutzers und die SIDs seiner Gruppen.", ROLE_DEFINITION),
                            S("Der Eintrag wird beim Anmelden eines Benutzers erstellt.", ROLE_MERKMAL),
                            S("Darin stehen die Berechtigungen, die dem angemeldeten Benutzer zugeordnet sind.", ROLE_DEFINITION),
                        ],
                    ),
                ),
            ),
        ),
        pool=2,
    ),
    T(
        "Benutzerprofile",
        (
            ST(
                "Grundlagen des Benutzerprofils",
                (
                    U(
                        "Benutzerprofil",
                        [
                            S("Ein %%Benutzerprofil%% ist die individuelle Konfiguration und Umgebung eines Kontos.", ROLE_DEFINITION),
                            S("Desktop, Hintergrundbild und eigene Dateien gehören zur Umgebung dazu.", ROLE_MERKMAL),
                            S("Änderungen wirken sich nur auf die eigene Umgebung aus.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Lokale Benutzerprofile",
                (
                    U(
                        "Lokales Profil",
                        [
                            S("Ein %%lokales Profil%% wird nur auf dem Rechner gespeichert, an dem es verwendet wird.", ROLE_DEFINITION),
                            S("Das Hauptverzeichnis liegt im Ordner Users auf dem Systemlaufwerk.", ROLE_MERKMAL),
                            S("Die Umgebungsvariable %USERPROFILE% verweist auf diesen Ordner des Profils.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Umgebungsvariable",
                        [
                            S("Die %%Umgebungsvariable%% %APPDATA% verweist auf den Roaming-Ordner des Profils.", ROLE_DEFINITION),
                            S("%TEMP% verweist auf das temporäre Verzeichnis des Benutzers.", ROLE_EXAMPLE),
                            S("%LOCALAPPDATA% verweist auf den lokalen Anwendungsordner des Profils.", ROLE_EXAMPLE),
                        ],
                    ),
                ),
            ),
            ST(
                "Servergespeicherte Benutzerprofile",
                (
                    U(
                        "Servergespeichertes Profil",
                        [
                            S("Ein %%servergespeichertes Profil%% liegt auf einem Server und wird bei der Anmeldung geladen.", ROLE_DEFINITION),
                            S("Änderungen werden beim Abmelden mit dem Server synchronisiert.", ROLE_MERKMAL),
                            S("Benutzer finden ihre Umgebung dadurch auf mehreren Computern vor.", ROLE_ADVANTAGE),
                        ],
                    ),
                ),
            ),
        ),
        pool=2,
    ),
)
