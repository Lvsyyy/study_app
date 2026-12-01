"""The NT course notes, shared by the Information page and the statement bank.

Every German subject-matter sentence below follows the course notes. Nothing
here claims a fact the notes do not contain; only the address notation of the
notes ("10.x.x.x/8") was corrected to the range it stands for.
"""

ARCH = "Architekturtypen"
TOPO = "Topologien"
BASE = "Netzwerkgrundlagen"
KOMM = "Kommunikation"
GERAETE = "Netzwerkgeräte und Dienste"
SCOPE = "Netzausdehnung"
ADDR = "Adressierung"

# The topics the NT reference chapters belong to, named exactly like the topics
# of the statement bank. A chapter under any other name would never be seeded.
NT_TOPICS = (ARCH, TOPO, BASE, KOMM, GERAETE, SCOPE, ADDR)



# --- Architekturen -----------------------------------------------------------
P2P = "Peer-to-Peer"
CS = "Client/Server-Architekturen"
CLOUD = "Cloud Computing"

P2P_DESC = (
    "Jeder Rechner ist gleichberechtigt und jeder Nutzer ist ein Admin und "
    "arbeitet mit eigenen Betriebsmitteln (Software)"
)
CS_DESC = "Wird verwaltet auf zentralen Server / Rechner mit verteilten Ressourcen"
CLOUD_DESC = "Bietet Nutzern / Unternehmen eigene IT-Infrastruktur wenn nichts vorhanden ist"

P2P_PRO = (
    "Preiswerte Implementierung (Günstig)",
    "Kein Netzwerkbetriebssystem vorausgesetzt",
    "Kein Netzwerkadministrator notwendig",
)
P2P_CON = (
    "Schlechte Skalierbarkeit bei großen Netzwerken",
    "Sicherheitsprobleme",
    "Jeder Nutzer benötigt Administrationskenntnisse",
)
CS_PRO = (
    "Zentralisierte Administration",
    "Skalierbarkeit und flexible Architektur",
    "Verbesserte Sicherheit",
)
CS_CON = (
    "Server verlangen höherwertige Ausstattung (Teuer)",
    "Administrator notwendig",
    "Single Point of Failure in Form des Servers",
)
CLOUD_PRO = (
    "Schnelle Verfügbarkeit",
    "Geringer Aufwand (Keine Kabelverlegung / IT-Infrastruktur)",
    "Kosten senken",
    "Technische und wirtschaftliche Vorteile",
    "Hohe Skalierbarkeit (Mehr Speicher) und Flexibilität",
)
CLOUD_CON = (
    "Datenschutz, Datensicherheit, mangelndes Vertrauen",
    "Abhängigkeit von Internetverbindung",
    "Abhängigkeit vom Cloud-Anbieter",
    "Kann nicht einfach Anbieter wechseln",
)

IAAS = "IaaS (Infrastructure as a Service)"
PAAS = "PaaS (Platform as a Service)"
SAAS = "SaaS (Software as a Service)"
IAAS_DESC = "Zurverfügungstellung und Nutzung von Infrastrukturkomponenten"
PAAS_DESC = "Bereitstellung von Laufzeit- und Entwicklungsplattformen"
SAAS_DESC = "Angebot von Software zur Nutzung von Geschäftsprozessen"

# --- Topologien --------------------------------------------------------------
BUS_AUFBAU = "Zentrales Kabel verbindet alle Geräte"
BUS_ANWENDUNG = "Kleineren lokalen Netzen in 90er Jahre"
BUS_PRO = "Passive Topologie, Erweiterbarkeit, Günstig"
BUS_CON = "Nur ein Medium, Nicht unendlich"

STERN_AUFBAU = "Geräte separat angeschlossen, Zentralen Verteiler (Switch)"
STERN_ANWENDUNG = "Häufigste Netzwerkstruktur, Neuinstallation auf Etagen- oder Gebäudeebene"
STERN_PRO = "Kein Einzelpunktausfall, Erweiterbarkeit, Verteiler = Signalverstärker"
STERN_CON = "Große Kabelmenge, Hohe Kosten, Kein Verteiler = kein Netzverkehr"

RING_AUFBAU = "Alle Knoten an einen Ring verbunden, Datenverkehr eine Richtung"
RING_ANWENDUNG = "Automatisierungstechnik"
RING_PRO = "Knoten verarbeiten und verstärken die Signale, Einfache Fehlersuche"
RING_CON = "Datenverkehr nur in eine Richtung, Hoher Aufwand der Kabelverlegung, Schwere Erweiterbarkeit"

STERN_STERN_AUFBAU = "Multilayerswitch verbindet Switches mit Glasfaser"
STERN_STERN_ANWENDUNG = "In mehrstöckigen Bürogebäuden"
BAUM_AUFBAU = "Wurzel die zu Verteilungsstellen führt"
BAUM_ANWENDUNG = "Firmengelände verbindet Gebäude"
MASCHEN_AUFBAU = "Baum-Topologie aber alle Netzknoten sind verbunden (redundant)"
MASCHEN_ANWENDUNG = "Sicherheitsrelevanten lokalen Netzen, Weitverkehrsnetzen"

# --- Grundbasis --------------------------------------------------------------
NW_DEF = (
    "Verbindung und Kommunikation zwischen verschiedenen Geräten und Systemen, "
    "um Datenaustausch zu ermöglichen"
)
NW_PRO = "Einfache Kommunikation, Erweiterbarkeit, einfache Verwaltung, Verfügbarkeit"
NW_NEEDED = "Router, IPS, Computer, Ethernet Kabel, Server, Switch"
NW_WATCH = "Dass man die richtigen IPs vergibt und dass die Frequenz des Gerätes unterstützt ist"
NW_TROUBLE = "Falsche Konfiguration, Signalstörungen, Geräte sind nicht sofort sichtbar, Kosten"

NODE_DESC = "Verbindbare Komponenten"
INFRA_DESC = "Datensignale leiten, Datenverkehr klassifizieren - erlauben - unterbinden"
MEDIA_DESC = "Physikalische / drahtlose Verbindung (LAN Kabel, WLAN)"
PROTOCOL_DESC = "Definiert Regeln für Nachrichtenaustausch"

BANDWIDTH_DESC = "Kapazität des Mediums in Bit/s"
THROUGHPUT_DESC = "Echte transportierte Menge an Daten, Durchsatz <= Bandbreite"
GOODPUT_DESC = (
    "Maß der übertragenen Nutzdaten, Nettodaten ohne Protokolloverhead (nur Inhalt)"
)

# --- Kommunikationsteilnehmer -----------------------------------------------
SIMPLEX = "simplex"
HALF_DUPLEX = "half-duplex"
DUPLEX = "duplex"
SIMPLEX_DESC = "Nachrichtenfluss in nur eine Richtung von Sender zu Empfänger"
HALF_DUPLEX_DESC = "Jeder Knoten kann senden und empfangen jedoch nur abwechselnd"
DUPLEX_DESC = "Jeder Knoten kann Nachrichten jeweils gleichzeitig senden als auch empfangen"

UNICAST = "Unicast One-to-One Kommunikation"
ANYCAST = "Anycast One-to-nearest Kommunikation"
MULTICAST = "Multicast One-to-many Kommunikation"
UNICAST_DESC = (
    "Punkt zu Punkt Verbindung mit Zuordnung von Sender mit genau einem Empfänger"
)
ANYCAST_DESC = (
    "Punkt zu Punkt Verbindung mit Zuordnung von Sender mit dem nächstliegenden "
    "Empfänger einer Gruppe"
)
MULTICAST_DESC = (
    "Verbindung zu einer ausgewählten Gruppe mit Zuordnung von Sender zu "
    "mehreren Empfängern"
)

ROUTER = "Sucht den Weg für die Datenpakete"
SWITCH = "Verbindet Computer innerhalb eines Netzwerks, steuert den Datenverkehr"
PROXY = "Belastung abzunehmen und für Sicherheit, vermittelt zwischen Computer und Internet"
FIREWALL = "Kontrolliert die Datenpakete, blockiert nicht erlaubte Pakete"

# --- Ausdehnungen ------------------------------------------------------------
WAN = "Weltumspannend; Unterseekabel / Internet"
MAN = "Bis zu 100km; Öffentliches Telefonnetz, Stadtnetzwerk"
LAN = "Ca. 100m; Computer, TV, Konsolen"
PAN = "Ca. 10m; Bluetooth, USB, Infrarot"
CAN = "0,1 bis 10m; Mikrocontroller / elektronische Steuergeräte in Autos (CAN-Bus)"
BAN = "0,1 bis 1m; Medizinische Sensoren, Smart Watch"

# --- Adressbereiche ----------------------------------------------------------
PRIVATE_RANGE = "10.0.0.0/8 – 10.255.255.255"
PRIVATE_RANGE_172 = "172.16.0.0/12 – 172.31.255.255"
PRIVATE_RANGE_192 = "192.168.0.0/16 – 192.168.255.255"
LOOPBACK_RANGE = "127.0.0.0 - 127.255.255.255"
LINK_LOCAL_RANGE = "169.254.0.0 - 169.254.255.255"

PRIVATE_DESC = (
    "Adressbereich für private Netzwerke; Adressen aus diesem Bereich dürfen "
    "nicht im öffentlichen Internet verwendet werden"
)
LOOPBACK_DESC = (
    "Loopback-Adressen; Jedes an diese Adresse gesendete Paket soll den Host "
    "nicht verlassen sondern intern zurückgeschickt werden"
)
LINK_LOCAL_DESC = (
    "Link-lokale Adressen; Weist sich der Rechner selbst zu wenn die automatische "
    "Konfiguration per DHCP fehlgeschlagen hat; Link-lokale Adressen liegen im "
    "selben Adressbereich; Kommunikation zwischen Clients im lokalen Netz möglich"
)


