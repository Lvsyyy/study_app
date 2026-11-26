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
from .statement_spec import S, ST, T, U




NT = (
    T(
        "Topologien",
        (
            ST(
                "Netztopologien",
                (
                    U(
                        "Bus-Topologie",
                        [
                            S("Die %%Bus-Topologie%% verbindet alle Geräte über ein einziges gemeinsames Kabel.",
                              role=ROLE_DEFINITION),
                            S("Alle Geräte hängen an einem zentralen Kabel, das als Bus bezeichnet wird.",
                              role=ROLE_MERKMAL, key="Aufbau"),
                            S("Wird das gemeinsame Kabel an einer Stelle unterbrochen, fällt das gesamte Netz aus.",
                              role=ROLE_MERKMAL, key="Anwendung"),
                            S("Der Aufbau ist passiv, günstig und lässt sich einfach erweitern.",
                              role=ROLE_MERKMAL, key="Vorteil"),
                            S("Bei einem Kabelbruch fällt das gesamte Netz aus und Störungen sind schwer zu finden.",
                              role=ROLE_MERKMAL, key="Nachteil"),
                        ],
                    ),
                    U(
                        "Stern-Topologie",
                        [
                            S("Die %%Stern-Topologie%% verbindet jedes Gerät über ein eigenes Kabel mit einem Verteiler.",
                              role=ROLE_DEFINITION),
                            S("Alle Geräte sind einzeln mit einem zentralen Switch als Verteiler verbunden.",
                              role=ROLE_MERKMAL, key="Aufbau"),
                            S("Fällt ein Gerät aus, arbeiten die übrigen Geräte im Netz ungestört weiter.",
                              role=ROLE_MERKMAL, key="Anwendung"),
                            S("Der Ausfall eines Kabels betrifft nur ein Gerät und nicht das gesamte Netz.",
                              role=ROLE_MERKMAL, key="Vorteil"),
                            S("Der Aufbau benötigt viel Kabel, verursacht hohe Kosten und hängt vom Verteiler ab.",
                              role=ROLE_MERKMAL, key="Nachteil"),
                        ],
                    ),
                    U(
                        "Ring-Topologie",
                        [
                            S("Die %%Ring-Topologie%% verbindet alle Knoten zu einem geschlossenen Kreis.",
                              role=ROLE_DEFINITION),
                            S("Jeder Knoten ist mit genau zwei Nachbarn verbunden und leitet die Daten weiter.",
                              role=ROLE_MERKMAL, key="Aufbau"),
                            S("Der Ring wird vor allem in der Automatisierungstechnik eingesetzt.",
                              role=ROLE_MERKMAL, key="Anwendung"),
                            S("Jeder Knoten verstärkt die Signale, was die Fehlersuche vereinfacht.",
                              role=ROLE_MERKMAL, key="Vorteil"),
                            S("Der Datenverkehr läuft nur in eine Richtung und die Verkabelung ist aufwendig.",
                              role=ROLE_MERKMAL, key="Nachteil"),
                        ],
                    ),
                    U(
                        "Maschennetz",
                        [
                            S("Ein %%Maschennetz%% verbindet Knoten über mehrere Wege miteinander.",
                              role=ROLE_DEFINITION),
                            S("Jeder Netzknoten ist mit mehreren anderen Knoten direkt verbunden.",
                              role=ROLE_MERKMAL, key="Aufbau"),
                            S("Maschennetze werden in sicherheitsrelevanten lokalen und Weitverkehrsnetzen genutzt.",
                              role=ROLE_MERKMAL, key="Anwendung"),
                            S("Mehrere Wege machen das Netz redundant und damit ausfallsicher.",
                              role=ROLE_MERKMAL, key="Vorteil"),
                            S("Die vielen Verbindungen verursachen hohe Kosten für Kabel und Technik.",
                              role=ROLE_MERKMAL, key="Nachteil"),
                        ],
                    ),
                ),
            ),
        ),
    ),
    T(
        "Architekturen",
        (
            ST(
                "Netzarchitekturen",
                (
                    U(
                        "Peer-to-Peer-Netz",
                        [
                            S("Ein %%Peer-to-Peer-Netz%% verbindet gleichberechtigte Rechner ohne einen zentralen Server.",
                              role=ROLE_DEFINITION),
                            S("Jeder Rechner verwaltet seine eigenen Freigaben und Zugriffsrechte selbst.",
                              role=ROLE_MERKMAL, key="Verwaltung"),
                            S("Die Rechner sind gleichberechtigt und es gibt keine zentrale Stelle.",
                              role=ROLE_MERKMAL, key="Aufbau"),
                            S("Die Verwaltung ist aufwendig, weil jedes Gerät einzeln gepflegt werden muss.",
                              role=ROLE_MERKMAL, key="Nachteil"),
                        ],
                        accepted=("Peer-to-Peer", "P2P"),
                    ),
                    U(
                        "Client-Server-Netz",
                        [
                            S("Ein %%Client-Server-Netz%% stellt seine Dienste über eine zentrale Stelle bereit.",
                              role=ROLE_DEFINITION),
                            S("Ein zentraler Server verwaltet die Benutzer, Freigaben und Rechte des Netzes.",
                              role=ROLE_MERKMAL, key="Verwaltung"),
                            S("Die zentrale Verwaltung erleichtert Sicherungen und die Vergabe von Rechten.",
                              role=ROLE_MERKMAL, key="Vorteil"),
                            S("Fällt der Server aus, stehen die bereitgestellten Dienste nicht mehr zur Verfügung.",
                              role=ROLE_MERKMAL, key="Nachteil"),
                        ],
                    ),
                    U(
                        "Cloud Computing",
                        [
                            S("%%Cloud Computing%% bezeichnet die Nutzung von IT-Ressourcen über das Internet.",
                              role=ROLE_DEFINITION),
                            S("Der Anbieter betreibt die Infrastruktur und der Kunde nutzt sie über das Netz.",
                              role=ROLE_MERKMAL, key="Verwaltung"),
                            S("Die Ressourcen lassen sich schnell erweitern, ohne eigene Hardware zu beschaffen.",
                              role=ROLE_MERKMAL, key="Vorteil"),
                            S("Der Kunde bleibt von der Verfügbarkeit und vom Anbieter abhängig.",
                              role=ROLE_MERKMAL, key="Nachteil"),
                        ],
                    ),
                ),
            ),
            ST(
                "Cloud-Servicearten",
                (
                    U(
                        "IaaS",
                        [
                            S("%%IaaS%% stellt dem Kunden virtuelle Infrastruktur wie Rechner und Speicher bereit.",
                              role=ROLE_DEFINITION),
                            S("Bei dieser Serviceart verwaltet der Kunde das Betriebssystem und seine Anwendungen selbst.",
                              role=ROLE_MERKMAL, key="Verantwortung"),
                            S("Der Anbieter betreibt nur die physische Infrastruktur und das Netz.",
                              role=ROLE_MERKMAL, key="Verantwortung"),
                        ],
                        abbreviation="IaaS",
                        spelled_out="Infrastructure as a Service",
                    ),
                    U(
                        "PaaS",
                        [
                            S("%%PaaS%% stellt eine Entwicklungs- und Laufzeitplattform für Anwendungen bereit.",
                              role=ROLE_DEFINITION),
                            S("Bei dieser Serviceart verwaltet der Kunde nur seine Anwendung und die Daten.",
                              role=ROLE_MERKMAL, key="Verantwortung"),
                            S("Die Plattform übernimmt Betriebssystem, Laufzeit und Skalierung für den Kunden.",
                              role=ROLE_MERKMAL, key="Verantwortung"),
                        ],
                        abbreviation="PaaS",
                        spelled_out="Platform as a Service",
                    ),
                    U(
                        "SaaS",
                        [
                            S("%%SaaS%% stellt dem Kunden eine fertige Anwendung über das Netz bereit.",
                              role=ROLE_DEFINITION),
                            S("Der Kunde nutzt die Software, ohne sie selbst zu installieren.",
                              role=ROLE_MERKMAL),
                            S("Der Anbieter betreibt die Anwendung und die gesamte Infrastruktur.",
                              role=ROLE_MERKMAL, key="Verantwortung"),
                        ],
                        abbreviation="SaaS",
                        spelled_out="Software as a Service",
                    ),
                    U(
                        "Private Cloud",
                        [
                            S("Eine %%Private Cloud%% läuft in einem abgeschlossenen Netz für eine einzelne Organisation.",
                              role=ROLE_DEFINITION),
                            S("Die Daten bleiben im eigenen Rechenzentrum und unterliegen eigener Kontrolle.",
                              role=ROLE_ADVANTAGE),
                            S("Der Betrieb erfordert eigenes Personal und eigene Hardware.",
                              role=ROLE_DISADVANTAGE),
                        ],
                    ),
                ),
            ),
        ),
    ),
    T(
        "Ausdehnungen",
        (
            ST(
                "Netzwerktypen",
                (
                    U(
                        "WAN",
                        [
                            S("Die Verbindung zwischen Filialen in verschiedenen Ländern nutzt meist gemietete Leitungen.",
                              role=ROLE_MERKMAL),
                            S("Ein Rechenzentrum in Europa tauscht Daten mit Niederlassungen in Asien und Amerika aus.",
                              role=ROLE_MERKMAL),
                            S("Ein %%WAN%% umfasst weltweite Netze und verbindet Länder über große Entfernungen.",
                              role=ROLE_DEFINITION),
                            S("Ein WAN reicht über Städte und Länder hinweg.",
                              role=ROLE_MERKMAL, key="Reichweite"),
                            S("Das Internet und Unterseekabel sind typische Beispiele für ein WAN.",
                              role=ROLE_MERKMAL, key="Beispiel"),
                        ],
                        abbreviation="WAN",
                        spelled_out="Wide Area Network",
                    ),
                    U(
                        "MAN",
                        [
                            S("Mehrere Standorte einer Stadt werden über Glasfaser miteinander verbunden.",
                              role=ROLE_MERKMAL),
                            S("Ein Stadtnetz verbindet Verwaltung, Schulen und Betriebe innerhalb des Stadtgebiets.",
                              role=ROLE_MERKMAL),
                            S("Ein %%MAN%% verbindet mehrere Gebäude innerhalb einer Stadt.",
                              role=ROLE_DEFINITION),
                            S("Ein MAN reicht bis zu etwa einhundert Kilometern.",
                              role=ROLE_MERKMAL, key="Reichweite"),
                            S("Das öffentliche Telefonnetz ist ein Beispiel für ein MAN.",
                              role=ROLE_MERKMAL, key="Beispiel"),
                        ],
                        abbreviation="MAN",
                        spelled_out="Metropolitan Area Network",
                    ),
                    U(
                        "LAN",
                        [
                            S("Die Geräte teilen sich einen gemeinsamen Übertragungsbereich und erreichen hohe Datenraten.",
                              role=ROLE_MERKMAL),
                            S("Ein Switch verteilt die Datenpakete innerhalb des Gebäudes an die angeschlossenen Geräte.",
                              role=ROLE_MERKMAL),
                            S("Ein %%LAN%% verbindet Geräte innerhalb eines Gebäudes oder einer Etage.",
                              role=ROLE_DEFINITION),
                            S("Ein LAN reicht typischerweise bis zu einhundert Metern.",
                              role=ROLE_MERKMAL, key="Reichweite"),
                            S("Computer, Fernseher und Konsolen werden über ein LAN verbunden.",
                              role=ROLE_MERKMAL, key="Beispiel"),
                        ],
                        abbreviation="LAN",
                        spelled_out="Local Area Network",
                    ),
                    U(
                        "PAN",
                        [
                            S("Die Verbindung entsteht automatisch, sobald zwei Geräte in Reichweite kommen.",
                              role=ROLE_MERKMAL),
                            S("Der Stromverbrauch ist gering, weil nur kurze Strecken überbrückt werden müssen.",
                              role=ROLE_MERKMAL),
                            S("Ein %%PAN%% verbindet Geräte in der unmittelbaren Nähe einer Person.",
                              role=ROLE_DEFINITION),
                            S("Ein PAN reicht in der Regel etwa zehn Meter weit.",
                              role=ROLE_MERKMAL, key="Reichweite"),
                            S("Bluetooth, USB und Infrarot sind typische Techniken für ein PAN.",
                              role=ROLE_MERKMAL, key="Beispiel"),
                        ],
                        abbreviation="PAN",
                        spelled_out="Personal Area Network",
                    ),
                    U(
                        "CAN",
                        [
                            S("Die Teilnehmer teilen sich ein gemeinsames Kabel und senden nur bei freiem Bus.",
                              role=ROLE_MERKMAL),
                            S("Steuergeräte im Fahrzeug tauschen Messwerte mit hoher Priorität aus.",
                              role=ROLE_MERKMAL),
                            S("Ein %%CAN%% verbindet Steuergeräte in Fahrzeugen und kleinen Anlagen.",
                              role=ROLE_DEFINITION),
                            S("Ein CAN reicht etwa zehn Zentimeter bis zehn Meter weit.",
                              role=ROLE_MERKMAL, key="Reichweite"),
                            S("Der CAN-Bus verbindet Mikrocontroller in elektronischen Steuergeräten von Autos.",
                              role=ROLE_MERKMAL, key="Beispiel"),
                        ],
                        abbreviation="CAN",
                        spelled_out="Controller Area Network",
                    ),
                    U(
                        "BAN",
                        [
                            S("Die Sensoren sitzen direkt am Körper und senden ihre Messwerte drahtlos.",
                              role=ROLE_MERKMAL),
                            S("Die Reichweite bleibt klein, damit die Daten das Umfeld nicht verlassen.",
                              role=ROLE_MERKMAL),
                            S("Ein %%BAN%% verbindet Sensoren am Körper einer Person.",
                              role=ROLE_DEFINITION),
                            S("Ein BAN reicht etwa zehn Zentimeter bis einen Meter weit.",
                              role=ROLE_MERKMAL, key="Reichweite"),
                            S("Smartwatches und medizinische Sensoren sind typische Geräte eines BAN.",
                              role=ROLE_MERKMAL, key="Beispiel"),
                        ],
                        abbreviation="BAN",
                        spelled_out="Body Area Network",
                    ),
                ),
            ),
        ),
    ),
    T(
        "Kommunikationsteilnehmer",
        (
            ST(
                "Kommunikationsrichtungen",
                (
                    U(
                        "Simplex",
                        [
                            S("Nur der Sender bestimmt den Zeitpunkt der Übertragung, eine Antwort ist nicht vorgesehen.",
                              role=ROLE_MERKMAL),
                            S("%%Simplex%% bedeutet, dass Daten nur in eine Richtung übertragen werden.",
                              role=ROLE_DEFINITION),
                            S("Ein Rundfunkempfänger empfängt die Daten ohne einen Rückkanal zum Sender.",
                              role=ROLE_MERKMAL, key="Richtung"),
                            S("Ein Mikrofon, das nur sendet, arbeitet im Simplex-Betrieb.",
                              role=ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Half-Duplex",
                        [
                            S("Beide Seiten können senden, müssen aber aufeinander warten.",
                              role=ROLE_MERKMAL),
                            S("Die Umschaltung zwischen Senden und Empfangen kostet kurze Zeit.",
                              role=ROLE_MERKMAL),
                            S("%%Half-Duplex%% bedeutet, dass beide Seiten abwechselnd senden und empfangen können.",
                              role=ROLE_DEFINITION),
                            S("Im Half-Duplex-Betrieb kann immer nur eine Seite gleichzeitig senden.",
                              role=ROLE_MERKMAL, key="Richtung"),
                            S("Ein Funkgerät kann im Half-Duplex-Betrieb nicht gleichzeitig senden und empfangen.",
                              role=ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Duplex",
                        [
                            S("Zwei getrennte Adernpaare übertragen die Daten in beide Richtungen zugleich.",
                              role=ROLE_MERKMAL),
                            S("Ein Gespräch in beide Richtungen ist ohne Wartezeit möglich.",
                              role=ROLE_MERKMAL),
                            S("%%Duplex%% bedeutet, dass beide Seiten gleichzeitig senden und empfangen können.",
                              role=ROLE_DEFINITION),
                            S("Im Duplex-Betrieb stehen beide Richtungen gleichzeitig zur Verfügung.",
                              role=ROLE_MERKMAL, key="Richtung"),
                            S("Ein Telefon nutzt im Gespräch den Duplex-Betrieb in beide Richtungen.",
                              role=ROLE_EXAMPLE),
                        ],
                    ),
                ),
            ),
            ST(
                "Adressierungsarten",
                (
                    U(
                        "Unicast",
                        [
                            S("Genau eine Zieladresse steht im Paketkopf, alle anderen Geräte verwerfen das Paket.",
                              role=ROLE_MERKMAL),
                            S("%%Unicast%% richtet ein Datenpaket an genau einen Empfänger.",
                              role=ROLE_DEFINITION),
                            S("Eine Verbindung zwischen zwei Rechnern verwendet diese Adressierungsart.",
                              role=ROLE_MERKMAL),
                            S("Jede Antwort eines Servers an einen einzelnen Client ist ein Unicast.",
                              role=ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Multicast",
                        [
                            S("Eine besondere Adresse spricht alle Mitglieder einer Gruppe gleichzeitig an.",
                              role=ROLE_MERKMAL),
                            S("%%Multicast%% richtet ein Datenpaket an eine Gruppe von Empfängern.",
                              role=ROLE_DEFINITION),
                            S("Nur die Mitglieder der Gruppe erhalten die gesendeten Daten.",
                              role=ROLE_MERKMAL),
                            S("Ein Videostream an mehrere Teilnehmer nutzt die Multicast-Adressierung.",
                              role=ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Anycast",
                        [
                            S("Mehrere Rechner bieten denselben Dienst an, angesprochen wird der nächstgelegene.",
                              role=ROLE_MERKMAL),
                            S("%%Anycast%% richtet ein Datenpaket an einen beliebigen Empfänger einer Gruppe.",
                              role=ROLE_DEFINITION),
                            S("Der Empfänger wird dabei nach der kürzesten Route ausgewählt.",
                              role=ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Broadcast",
                        [
                            S("Die Zieladresse besteht nur aus Einsen, deshalb liest jedes Gerät das Paket mit.",
                              role=ROLE_MERKMAL),
                            S("%%Broadcast%% richtet ein Datenpaket an alle Teilnehmer eines Netzes.",
                              role=ROLE_DEFINITION),
                            S("Jeder Rechner im lokalen Netz empfängt die gesendeten Daten.",
                              role=ROLE_MERKMAL),
                            S("Ein Broadcast wird genutzt, um einen unbekannten Adressaten zu finden.",
                              role=ROLE_JUSTIFICATION),
                        ],
                    ),
                ),
            ),
            ST(
                "Netzwerkgeräte",
                (
                    U(
                        "Router",
                        [
                            S("Ein Knoten zwischen zwei Netzen besitzt in jedem Netz eine eigene Adresse.",
                              role=ROLE_MERKMAL),
                            S("Ein %%Router%% verbindet verschiedene Netze und leitet Datenpakete weiter.",
                              role=ROLE_DEFINITION),
                            S("Anhand der Zieladresse entscheidet ein Knoten, über welchen Weg ein Paket läuft.",
                              role=ROLE_MERKMAL),
                            S("Ohne dieses Gerät könnten verschiedene Netze nicht miteinander kommunizieren.",
                              role=ROLE_JUSTIFICATION),
                        ],
                    ),
                    U(
                        "Switch",
                        [
                            S("Ein %%Switch%% verbindet Geräte innerhalb eines Netzes und verteilt die Daten gezielt.",
                              role=ROLE_DEFINITION),
                            S("Ein Verteiler lernt die MAC-Adressen der angeschlossenen Geräte und leitet gezielt weiter.",
                              role=ROLE_MERKMAL),
                            S("Jedes Gerät erhält seine eigene Leitung statt eines gemeinsamen Mediums.",
                              role=ROLE_ADVANTAGE),
                        ],
                    ),
                    U(
                        "Proxy",
                        [
                            S("Ein %%Proxy%% vermittelt Anfragen zwischen Client und Server.",
                              role=ROLE_DEFINITION),
                            S("Der Client spricht mit dem Vermittler und nicht direkt mit dem Ziel.",
                              role=ROLE_MERKMAL),
                            S("Alle Zugriffe lassen sich an einer Stelle filtern und protokollieren.",
                              role=ROLE_ADVANTAGE),
                        ],
                    ),
                    U(
                        "Firewall",
                        [
                            S("Eine Liste von Regeln legt fest, welche Ports und Adressen erlaubt sind.",
                              role=ROLE_MERKMAL),
                            S("Eine %%Firewall%% filtert den Datenverkehr anhand fester Regeln.",
                              role=ROLE_DEFINITION),
                            S("Unzulässige Verbindungen werden blockiert, bevor sie ein Gerät erreichen.",
                              role=ROLE_MERKMAL),
                            S("Die Firewall ersetzt keine aktuellen Sicherheitsupdates auf den Geräten.",
                              role=ROLE_PLAIN),
                        ],
                    ),
                ),
            ),
        ),
    ),
    T(
        "Grundbasis",
        (
            ST(
                "Netzwerkbegriffe",
                (
                    U(
                        "Netzwerk",
                        [
                            S("Ein %%Netzwerk%% verbindet Geräte, damit sie Daten austauschen können.",
                              role=ROLE_DEFINITION),
                            S("Die wichtigsten Vorteile sind einfache Kommunikation, Erweiterbarkeit und Verfügbarkeit.",
                              role=ROLE_ADVANTAGE),
                            S("Router, Kabel, Switches und Server werden für den Aufbau benötigt.",
                              role=ROLE_EXAMPLE),
                        ],
                        accepted=("Netz",),
                    ),
                    U(
                        "Bandbreite",
                        [
                            S("Die Kapazität einer Leitung wird in Bit pro Sekunde gemessen, oft in Mbit/s oder Gbit/s.",
                              role=ROLE_MERKMAL),
                            S("Die %%Bandbreite%% gibt die Kapazität eines Mediums in Bit pro Sekunde an.",
                              role=ROLE_DEFINITION),
                            S("Der angegebene Wert beschreibt den theoretisch möglichen Durchsatz einer Verbindung.",
                              role=ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Durchsatz",
                        [
                            S("Gemessen wird die Datenmenge, die innerhalb einer Sekunde übertragen wird.",
                              role=ROLE_MERKMAL),
                            S("Wartezeiten und verlorene Pakete verringern die tatsächlich übertragene Datenmenge.",
                              role=ROLE_MERKMAL),
                            S("Der %%Durchsatz%% ist die Datenmenge, die tatsächlich übertragen wird.",
                              role=ROLE_DEFINITION),
                            S("Der Durchsatz ist nie größer als die Bandbreite der Verbindung.",
                              role=ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Goodput",
                        [
                            S("Nur die Nutzdaten der Anwendung zählen, nicht die Verwaltungsdaten der Protokolle.",
                              role=ROLE_MERKMAL),
                            S("Ein Download von 300 Megabyte in 30 Sekunden ergibt 10 Megabyte pro Sekunde Nutzlast.",
                              role=ROLE_MERKMAL),
                            S("Der %%Goodput%% ist die Datenmenge, die bei der Anwendung tatsächlich ankommt.",
                              role=ROLE_DEFINITION),
                            S("Wiederholungen und Protokollinformationen verringern den Goodput einer Verbindung.",
                              role=ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
        ),
    ),
    T(
        "Adressbereiche",
        (
            ST(
                "Adressarten",
                (
                    U(
                        "Private Adresse",
                        [
                            S("Die Adressvergabe erfolgt im eigenen Netz, meist durch einen DHCP-Server.",
                              role=ROLE_MERKMAL),
                            S("Ein Router übersetzt die interne Adresse beim Zugriff auf das Internet.",
                              role=ROLE_MERKMAL),
                            S("Eine %%private Adresse%% wird nur innerhalb eines eigenen Netzes verwendet.",
                              role=ROLE_DEFINITION),
                            S("Die Bereiche 10.0.0.0/8 und 192.168.0.0/16 sind für private Adressen reserviert.",
                              role=ROLE_MERKMAL),
                            S("Private Adressen werden im öffentlichen Internet nicht geroutet.",
                              role=ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Loopback-Adresse",
                        [
                            S("Ein Programm erreicht über 127.0.0.1 Dienste auf dem eigenen Rechner.",
                              role=ROLE_MERKMAL),
                            S("Die %%Loopback-Adresse%% verweist immer auf den Rechner selbst.",
                              role=ROLE_DEFINITION),
                            S("Der gesamte Bereich 127.0.0.0/8 ist für Loopback-Adressen reserviert.",
                              role=ROLE_MERKMAL),
                            S("Ein Ping auf diese Adresse prüft den eigenen Netzwerkstack.",
                              role=ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Link-lokale Adresse",
                        [
                            S("Nach dem Anstecken an ein Netz prüft das Gerät zuerst, ob die Adresse schon belegt ist.",
                              role=ROLE_MERKMAL),
                            S("Eine %%link-lokale Adresse%% gilt nur innerhalb eines lokalen Netzes.",
                              role=ROLE_DEFINITION),
                            S("Der Bereich 169.254.0.0/16 wird für link-lokale Adressen verwendet.",
                              role=ROLE_MERKMAL),
                            S("Ohne DHCP vergibt sich ein Gerät selbst eine Adresse aus dem reservierten Block.",
                              role=ROLE_EXAMPLE),
                        ],
                    ),
                ),
            ),
        ),
    ),
)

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
