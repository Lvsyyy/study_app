"""The NT content: architectures, topologies, media, addressing and devices.

Written from the NT question catalogue. Each entry is a claim about a unit,
never a question; a gap is marked with %%markers%% and stored as its own field.
Properties such as Aufbau, Anwendung, Vorteil and Nachteil are kept as the
comparison key of their statement, so two units of one pool can be compared.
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

from .nt_osi import OSI
from .statement_spec import S, ST, T, U

NT = (
    T(
        "Architekturtypen",
        (
            ST(
                "Netzarchitekturen",
                (
                    U(
                        "Peer-to-Peer",
                        [
                            S("In einem %%Peer-to-Peer%%-Netz gibt es keine zentrale Stelle, die den Zugriff verwaltet.", ROLE_DEFINITION),
                            S("Jeder Rechner ist gleichberechtigt und arbeitet mit eigenen Betriebsmitteln und eigener Software.", ROLE_MERKMAL, key="Aufbau"),
                            S("Jeder Nutzer verwaltet seinen Rechner selbst und benötigt dafür Administrationskenntnisse.", ROLE_MERKMAL, key="Verwaltung"),
                            S("Die Einrichtung ist preiswert, weil weder ein Netzwerkbetriebssystem noch ein Administrator nötig ist.", ROLE_ADVANTAGE, key="Kosten"),
                            S("Bei großen Netzwerken stößt das Modell an Grenzen, weil die Verwaltung nicht zentral erfolgt.", ROLE_DISADVANTAGE, key="Skalierbarkeit"),
                            S("Die Rechtevergabe bleibt schwierig, weil jeder Rechner eigene Freigaben und Sicherheitslücken mitbringt.", ROLE_DISADVANTAGE, key="Sicherheit"),
                        ],
                        abbreviation="P2P",
                        spelled_out="Peer-to-Peer",
                    ),
                    U(
                        "Client/Server-Architektur",
                        [
                            S("Eine %%Client/Server-Architektur%% trennt die anfragenden Clients von einem zentralen Server, der die Dienste bereitstellt.", ROLE_DEFINITION),
                            S("Der Server verwaltet die Ressourcen und gibt sie an die angeschlossenen Rechner weiter.", ROLE_MERKMAL, key="Verwaltung"),
                            S("Die Administration erfolgt an einer einzigen Stelle, was Sicherungen und Rechtevergabe vereinfacht.", ROLE_ADVANTAGE, key="Verwaltung"),
                            S("Die Architektur lässt sich erweitern, weil weitere Clients ohne Umbau des Servers hinzukommen.", ROLE_ADVANTAGE, key="Skalierbarkeit"),
                            S("Ein Ausfall des Servers legt alle bereitgestellten Dienste gleichzeitig lahm.", ROLE_DISADVANTAGE, key="Verfügbarkeit"),
                            S("Die Ausstattung des Servers ist teurer als die der Arbeitsplätze und erfordert Fachpersonal.", ROLE_DISADVANTAGE, key="Kosten"),
                        ],
                    ),
                    U(
                        "Monolithisches Anwendungssystem",
                        [
                            S("Ein %%monolithisches Anwendungssystem%% bündelt alle Funktionen in einer einzigen ausführbaren Einheit.", ROLE_DEFINITION),
                            S("Alle Module werden gemeinsam entwickelt, getestet und als ein Paket ausgeliefert.", ROLE_MERKMAL, key="Aufbau"),
                            S("Der Betrieb bleibt einfach, weil nur eine Anwendung installiert und überwacht werden muss.", ROLE_ADVANTAGE, key="Betrieb"),
                            S("Ein Fehler in einem Modul kann den Start der gesamten Anwendung verhindern.", ROLE_DISADVANTAGE, key="Verfügbarkeit"),
                            S("Skaliert wird nur das Ganze, weil sich einzelne Teile nicht getrennt verteilen lassen.", ROLE_DISADVANTAGE, key="Skalierbarkeit"),
                            S("Die enge Kopplung macht kleine Änderungen aufwendig, weil alle Teile voneinander abhängen.", ROLE_DISADVANTAGE, key="Wartung"),
                        ],
                    ),
                    U(
                        "Cloud Computing",
                        [
                            S("%%Cloud Computing%% bezeichnet die Nutzung von IT-Ressourcen über ein Netzwerk.", ROLE_DEFINITION),
                            S("Der Anbieter stellt die Infrastruktur bereit, der Kunde nutzt sie ohne eigene Hardware.", ROLE_MERKMAL, key="Betrieb"),
                            S("Ressourcen sind kurzfristig verfügbar und lassen sich ohne Kabelverlegung erweitern.", ROLE_ADVANTAGE, key="Verfügbarkeit"),
                            S("Die Kosten sinken, weil keine eigene IT-Infrastruktur angeschafft und betrieben werden muss.", ROLE_ADVANTAGE, key="Kosten"),
                            S("Speicher und Rechenleistung lassen sich bei Bedarf schnell erhöhen.", ROLE_ADVANTAGE, key="Skalierbarkeit"),
                            S("Datenschutz und Datensicherheit bleiben problematisch, weil die Daten beim Anbieter liegen.", ROLE_DISADVANTAGE, key="Sicherheit"),
                            S("Ohne Internetverbindung ist die Nutzung nicht möglich, und ein Anbieterwechsel ist aufwendig.", ROLE_DISADVANTAGE, key="Abhängigkeit"),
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
                            S("%%IaaS%% stellt dem Kunden Infrastrukturkomponenten wie Rechner, Speicher und Netze bereit.", ROLE_DEFINITION),
                            S("Der Kunde installiert und verwaltet das Betriebssystem und seine Anwendungen selbst.", ROLE_MERKMAL, key="Verantwortung"),
                            S("Der Anbieter betreibt nur die physische Hardware und das Netz.", ROLE_MERKMAL, key="Verantwortung"),
                            S("Die Abrechnung erfolgt nach der tatsächlich genutzten Rechenleistung.", ROLE_MERKMAL, key="Abrechnung"),
                        ],
                        abbreviation="IaaS",
                        spelled_out="Infrastructure as a Service",
                    ),
                    U(
                        "PaaS",
                        [
                            S("%%PaaS%% stellt Laufzeit- und Entwicklungsumgebungen für Anwendungen bereit.", ROLE_DEFINITION),
                            S("Der Kunde entwickelt nur seine Anwendung und kümmert sich nicht um das Betriebssystem.", ROLE_MERKMAL, key="Verantwortung"),
                            S("Die Plattform übernimmt Skalierung, Wartung und Betrieb der Laufzeitumgebung.", ROLE_MERKMAL, key="Verantwortung"),
                            S("Typische Angebote sind Datenbankdienste und Webhosting für Entwickler.", ROLE_EXAMPLE),
                        ],
                        abbreviation="PaaS",
                        spelled_out="Platform as a Service",
                    ),
                    U(
                        "SaaS",
                        [
                            S("%%SaaS%% stellt eine fertige Anwendung zur Nutzung über das Netz bereit.", ROLE_DEFINITION),
                            S("Der Kunde nutzt die Software im Browser, ohne sie zu installieren oder zu warten.", ROLE_MERKMAL, key="Betrieb"),
                            S("Der Anbieter betreibt die Anwendung und spielt Updates selbst ein.", ROLE_MERKMAL, key="Verantwortung"),
                            S("Webmail und Online-Büroprogramme sind typische Beispiele für Geschäftsprozesse.", ROLE_EXAMPLE),
                        ],
                        abbreviation="SaaS",
                        spelled_out="Software as a Service",
                    ),
                ),
            ),
            ST(
                "Cloud-Arten",
                (
                    U(
                        "Public Cloud",
                        [
                            S("Eine %%Public Cloud%% stellt Ressourcen über das Internet für viele Kunden bereit.", ROLE_DEFINITION),
                            S("Die Hardware wird zwischen den Kunden geteilt und vom Anbieter betrieben.", ROLE_MERKMAL, key="Betrieb"),
                            S("Die Nutzung ist günstig, weil keine eigene Infrastruktur aufgebaut werden muss.", ROLE_ADVANTAGE, key="Kosten"),
                            S("Die Daten liegen außerhalb des eigenen Hauses und unterliegen fremder Verwaltung.", ROLE_DISADVANTAGE, key="Sicherheit"),
                        ],
                    ),
                    U(
                        "Private Cloud",
                        [
                            S("Eine %%Private Cloud%% wird exklusiv für eine einzelne Organisation betrieben.", ROLE_DEFINITION),
                            S("Die Ressourcen stehen nur diesem einen Kunden zur Verfügung.", ROLE_MERKMAL, key="Betrieb"),
                            S("Die Daten bleiben unter eigener Kontrolle, weil das Netz abgeschlossen ist.", ROLE_ADVANTAGE, key="Sicherheit"),
                            S("Betrieb und Wartung erfordern eigenes Personal und eigene Hardware.", ROLE_DISADVANTAGE, key="Kosten"),
                        ],
                    ),
                ),
            ),
        ),
        pool=2,
    ),
    T(
        "Topologien",
        (
            ST(
                "Physikalische Topologien",
                (
                    U(
                        "Bus-Topologie",
                        [
                            S("Die %%Bus-Topologie%% verbindet alle Geräte über ein einziges gemeinsames Kabel.", ROLE_DEFINITION),
                            S("Alle Geräte hängen an einer einzigen gemeinsamen Leitung.", ROLE_MERKMAL, key="Aufbau"),
                            S("Eingesetzt wurde diese Form in kleinen lokalen Netzen der neunziger Jahre.", ROLE_MERKMAL, key="Anwendung"),
                            S("Der Aufbau ist passiv, günstig und lässt sich mit wenig Aufwand verlängern.", ROLE_ADVANTAGE, key="Vorteil"),
                            S("Es gibt nur ein Medium, und ein Kabelbruch legt das gesamte Netz still.", ROLE_DISADVANTAGE, key="Nachteil"),
                            S("Die Länge ist begrenzt, weil Signale auf der Leitung abgeschwächt werden.", ROLE_DISADVANTAGE, key="Reichweite"),
                        ],
                    ),
                    U(
                        "Stern-Topologie",
                        [
                            S("Die %%Stern-Topologie%% verbindet jedes Gerät mit einem eigenen Kabel an einen zentralen Verteiler.", ROLE_DEFINITION),
                            S("Als Verteiler dient ein Switch, der die Daten an das Zielgerät weiterleitet.", ROLE_MERKMAL, key="Aufbau"),
                            S("Sie ist die häufigste Netzstruktur und wird etagen- oder gebäudeweise installiert.", ROLE_MERKMAL, key="Anwendung"),
                            S("Der Ausfall eines Kabels betrifft nur ein Gerät und nicht das ganze Netz.", ROLE_ADVANTAGE, key="Vorteil"),
                            S("Der Verteiler verstärkt die Signale und erweitert damit die mögliche Reichweite.", ROLE_ADVANTAGE, key="Vorteil"),
                            S("Es wird viel Kabel benötigt, was die Installation teuer macht.", ROLE_DISADVANTAGE, key="Nachteil"),
                            S("Fällt der Verteiler aus, kommt der gesamte Netzverkehr zum Erliegen.", ROLE_DISADVANTAGE, key="Nachteil"),
                        ],
                    ),
                    U(
                        "Ring-Topologie",
                        [
                            S("Die %%Ring-Topologie%% verbindet alle Knoten zu einem geschlossenen Kreis.", ROLE_DEFINITION),
                            S("Jeder Knoten ist mit zwei Nachbarn verbunden und reicht die Daten weiter.", ROLE_MERKMAL, key="Aufbau"),
                            S("Der Datenverkehr läuft in eine Richtung, eine zweite Nutzung ist nicht vorgesehen.", ROLE_MERKMAL, key="Aufbau"),
                            S("Verwendet wird die Form vor allem in der Automatisierungstechnik.", ROLE_MERKMAL, key="Anwendung"),
                            S("Die Knoten verstärken die Signale, und Fehler lassen sich einfach eingrenzen.", ROLE_ADVANTAGE, key="Vorteil"),
                            S("Die Verkabelung ist aufwendig, und ein weiterer Knoten unterbricht den Kreis.", ROLE_DISADVANTAGE, key="Nachteil"),
                        ],
                    ),
                ),
            ),
            ST(
                "Topologie-Grundbegriffe",
                (
                    U(
                        "Shared Medium",
                        [
                            S("Ein %%Shared Medium%% ist ein Übertragungsmedium, das mehrere Knoten gemeinsam nutzen.", ROLE_DEFINITION),
                            S("Die Knoten müssen den Zugriff auf die Leitung zeitlich absprechen.", ROLE_MERKMAL),
                            S("Senden zwei Geräte gleichzeitig, kommt es zu Kollisionen auf der Leitung.", ROLE_MERKMAL),
                            S("Ein gemeinsames Kabel, an dem alle Geräte hängen, ist ein typisches Beispiel.", ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Single Point of Failure",
                        [
                            S("Ein %%Single Point%% of Failure ist die Stelle im Netz, die den gesamten Netzverkehr steuert.", ROLE_DEFINITION),
                            S("Fällt der zentrale Verteiler aus, ist keine Kommunikation im Netz mehr möglich.", ROLE_MERKMAL),
                            S("Ein zentraler Server oder ein einzelner Switch kann das gesamte Netz lahmlegen.", ROLE_EXAMPLE),
                            S("Redundante Wege verhindern, dass ein einzelner Ausfall das Netz lahmlegt.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Mischformen",
                (
                    U(
                        "Stern-Stern-Topologie",
                        [
                            S("Die %%Stern-Stern-Topologie%% verbindet mehrere Sterne über einen Multilayerswitch.", ROLE_DEFINITION),
                            S("Die Switches der einzelnen Etagen werden mit Glasfaser an einen zentralen Switch angeschlossen.", ROLE_MERKMAL, key="Aufbau"),
                            S("In Bürogebäuden mit mehreren Etagen werden die Etagenswitches sternförmig gebündelt.", ROLE_MERKMAL, key="Anwendung"),
                        ],
                    ),
                    U(
                        "Baum-Topologie",
                        [
                            S("Die %%Baum-Topologie%% geht von einer Wurzel aus und verzweigt sich zu Verteilungsstellen.", ROLE_DEFINITION),
                            S("Von der Wurzel führen mehrere Wege zu Switches, die weitere Geräte versorgen.", ROLE_MERKMAL, key="Aufbau"),
                            S("Ein Firmengelände wird über mehrere Ebenen von Verteilern erschlossen.", ROLE_MERKMAL, key="Anwendung"),
                            S("Ein Ausfall einer Verteilungsstelle trennt nur den darunter liegenden Zweig ab.", ROLE_MERKMAL, key="Verhalten"),
                        ],
                    ),
                    U(
                        "Maschennetz",
                        [
                            S("Ein %%Maschennetz%% verbindet alle Netzknoten über mehrere Wege miteinander.", ROLE_DEFINITION),
                            S("Jeder Knoten ist mit mehreren anderen Knoten direkt verbunden.", ROLE_MERKMAL, key="Aufbau"),
                            S("Mehrere Wege machen das Netz redundant und damit ausfallsicher.", ROLE_ADVANTAGE, key="Vorteil"),
                            S("Genutzt wird diese Form in sicherheitsrelevanten lokalen und Weitverkehrsnetzen.", ROLE_MERKMAL, key="Anwendung"),
                            S("Die vielen Verbindungen verursachen hohe Kosten für Kabel und Technik.", ROLE_DISADVANTAGE, key="Nachteil"),
                        ],
                    ),
                ),
            ),
        ),
        pool=2,
    ),
    T(
        "Netzwerkgrundlagen",
        (
            ST(
                "Leistungskennzahlen",
                (
                    U(
                        "Bandbreite",
                        [
                            S("Die %%Bandbreite%% gibt die Kapazität eines Mediums in Bit pro Sekunde an.", ROLE_DEFINITION),
                            S("Der Wert wird meist in Mbit/s oder Gbit/s angegeben.", ROLE_MERKMAL, key="Einheit"),
                            S("Die Kapazität hängt vom verwendeten Medium und dessen Qualität ab.", ROLE_MERKMAL),
                            S("Eine Glasfaser überträgt deutlich mehr Daten pro Sekunde als eine Kupferleitung.", ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Durchsatz",
                        [
                            S("Der %%Durchsatz%% ist die Datenmenge, die innerhalb einer Sekunde tatsächlich übertragen wird.", ROLE_DEFINITION),
                            S("Wartezeiten und verlorene Pakete verringern den gemessenen Wert.", ROLE_MERKMAL),
                            S("Der Wert bleibt immer unter der theoretischen Kapazität der Leitung.", ROLE_MERKMAL, key="Verhältnis"),
                            S("Eine Leitung mit 100 Mbit/s liefert bei Störungen oft nur 60 Mbit/s.", ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Goodput",
                        [
                            S("Der %%Goodput%% zählt nur die Nutzdaten, die bei der Anwendung ankommen.", ROLE_DEFINITION),
                            S("Protokollinformationen und Übertragungswiederholungen der Schichten werden dabei nicht mitgezählt.", ROLE_MERKMAL, key="Verhältnis"),
                            S("Der Wert liegt deshalb unter der Menge, die auf der Leitung gemessen wird.", ROLE_MERKMAL),
                            S("Ein Download von 300 Megabyte in 30 Sekunden ergibt 10 Megabyte pro Sekunde Nutzlast.", ROLE_EXAMPLE),
                        ],
                    ),
                ),
            ),
            ST(
                "Bestandteile eines Netzes",
                (
                    U(
                        "Knoten",
                        [
                            S("Ein %%Knoten%% ist eine verbindbare Komponente, die Daten senden oder empfangen kann.", ROLE_DEFINITION),
                            S("Arbeitsplatzrechner, Server und Drucker mit Netzwerkschnittstelle sind verbindbare Komponenten.", ROLE_EXAMPLE),
                            S("Jede verbindbare Komponente besitzt eine eigene Adresse im Netz.", ROLE_MERKMAL),
                            S("Ohne eine verbindbare Komponente kann kein Datenaustausch stattfinden.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Infrastrukturkomponenten",
                        [
                            S("%%Infrastrukturkomponenten%% leiten Datensignale weiter und regeln den Datenverkehr.", ROLE_DEFINITION),
                            S("Datenverkehr lässt sich damit klassifizieren, erlauben oder unterbinden.", ROLE_MERKMAL),
                            S("Switches, Router und Firewalls leiten Daten weiter oder filtern sie.", ROLE_EXAMPLE),
                            S("Ein Patchfeld und ein Access Point zählen ebenfalls zu den Infrastrukturkomponenten.", ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Übertragungsmedien",
                        [
                            S("%%Übertragungsmedien%% stellen die physikalische oder drahtlose Verbindung zwischen Geräten her.", ROLE_DEFINITION),
                            S("Ein herkömmliches LAN-Kabel führt die Signale über Kupferadern.", ROLE_EXAMPLE),
                            S("WLAN überträgt die Daten ohne Kabel über Funkwellen.", ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Protokoll",
                        [
                            S("Ein %%Protokoll%% legt die Regeln für den Austausch von Nachrichten fest.", ROLE_DEFINITION),
                            S("Sender und Empfänger müssen dieselben Regeln verwenden, sonst entsteht keine Verbindung.", ROLE_MERKMAL),
                            S("Aufbau, Reihenfolge und Bedeutung der Nachrichten werden festgelegt.", ROLE_MERKMAL),
                            S("TCP/IP ist eine weit verbreitete Sammlung solcher Regeln.", ROLE_EXAMPLE),
                        ],
                    ),
                ),
            ),
            ST(
                "Netzwerkbetrieb",
                (
                    U(
                        "Netzwerk",
                        [
                            S("Ein %%Netzwerk%% verbindet Geräte, damit sie Daten austauschen können.", ROLE_DEFINITION),
                            S("Geräte und Systeme werden verbunden, damit ein Datenaustausch möglich ist.", ROLE_MERKMAL),
                            S("Einfache Kommunikation, Erweiterbarkeit, einfache Verwaltung und Verfügbarkeit sind die Vorteile.", ROLE_ADVANTAGE),
                            S("Router, Switches, Server und Ethernet-Kabel werden für den Aufbau benötigt.", ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Inbetriebnahme",
                        [
                            S("Bei der %%Inbetriebnahme%% müssen die IP-Adressen richtig vergeben werden.", ROLE_DEFINITION),
                            S("Die Geräte müssen den verwendeten Funkstandard und die Frequenz unterstützen.", ROLE_MERKMAL),
                            S("Falsche Adressen verhindern, dass sich die Geräte im Netz finden.", ROLE_MERKMAL),
                            S("Vor dem Aufbau wird geprüft, welche Geräte und Kabel benötigt werden.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "Störung",
                        [
                            S("Eine %%Störung%% entsteht durch falsche Konfiguration oder durch schlechte Signalqualität.", ROLE_DEFINITION),
                            S("Geräte sind manchmal nicht sofort sichtbar, obwohl sie korrekt angeschlossen sind.", ROLE_MERKMAL),
                            S("Zusatzkosten entstehen, wenn Kabel oder Technik nachträglich beschafft werden müssen.", ROLE_MERKMAL),
                            S("Eine systematische Prüfung der Adressen und Kabel grenzt die Ursache ein.", ROLE_PLAIN),
                        ],
                    ),
                ),
            ),
        ),
        pool=2,
    ),
    T(
        "Kommunikation",
        (
            ST(
                "Kommunikationsrichtungen",
                (
                    U(
                        "Simplex",
                        [
                            S("Bei %%Simplex%% fließen die Daten nur in eine Richtung vom Sender zum Empfänger.", ROLE_DEFINITION),
                            S("Eine Antwort an den Sender ist dabei nicht vorgesehen.", ROLE_MERKMAL),
                            S("Ein Rundfunkempfänger empfängt die ausgestrahlten Signale ohne eigenen Rückkanal.", ROLE_EXAMPLE),
                            S("Ein Mikrofon, das nur sendet, überträgt ohne Rückkanal.", ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Half-Duplex",
                        [
                            S("Bei %%Half-Duplex%% können beide Seiten senden und empfangen, aber nur abwechselnd.", ROLE_DEFINITION),
                            S("Während eine Seite sendet, muss die andere warten.", ROLE_MERKMAL),
                            S("Das Umschalten zwischen Senden und Empfangen kostet kurze Zeit.", ROLE_MERKMAL),
                            S("Ein Funkgerät kann nicht gleichzeitig senden und empfangen, deshalb wird gewechselt.", ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Duplex",
                        [
                            S("Bei %%Duplex%% senden und empfangen beide Seiten gleichzeitig.", ROLE_DEFINITION),
                            S("Zwei getrennte Adernpaare übertragen die Daten in beide Richtungen zugleich.", ROLE_MERKMAL),
                            S("Bei einem Telefongespräch sind beide Richtungen gleichzeitig belegt.", ROLE_EXAMPLE),
                            S("Die volle Kapazität steht in beiden Richtungen gleichzeitig zur Verfügung.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "Kommunikationsteilnehmer",
                (
                    U(
                        "Unicast",
                        [
                            S("%%Unicast%% richtet ein Datenpaket an genau einen Empfänger.", ROLE_DEFINITION),
                            S("Im Paketkopf steht eine einzige Zieladresse, alle anderen Geräte verwerfen das Paket.", ROLE_MERKMAL),
                            S("Die Verbindung zwischen zwei Rechnern verwendet diese Adressierungsart.", ROLE_MERKMAL),
                            S("Jede Antwort eines Servers an einen einzelnen Client ist ein Beispiel dafür.", ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Anycast",
                        [
                            S("%%Anycast%% richtet ein Datenpaket an den nächstgelegenen Empfänger einer Gruppe.", ROLE_DEFINITION),
                            S("Mehrere Rechner bieten denselben Dienst an, angesprochen wird der nächste.", ROLE_MERKMAL),
                            S("Der Empfänger wird anhand der kürzesten Route ausgewählt.", ROLE_MERKMAL),
                            S("DNS-Server werden häufig über mehrere Standorte erreichbar gemacht.", ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Multicast",
                        [
                            S("%%Multicast%% richtet ein Datenpaket an eine ausgewählte Gruppe von Empfängern.", ROLE_DEFINITION),
                            S("Nur die Mitglieder der Gruppe erhalten die gesendeten Daten.", ROLE_MERKMAL),
                            S("Eine besondere Gruppenadresse spricht alle Mitglieder gleichzeitig an.", ROLE_MERKMAL),
                            S("Ein Videostream an mehrere Teilnehmer nutzt diese Adressierungsart.", ROLE_EXAMPLE),
                        ],
                    ),
                ),
            ),
        ),
        pool=2,
    ),
    T(
        "Netzausdehnung",
        (
            ST(
                "Netztypen",
                (
                    U(
                        "WAN",
                        [
                            S("Ein %%WAN%% umfasst weltweite Netze und verbindet Länder über große Entfernungen.", ROLE_DEFINITION),
                            S("Die Reichweite ist nicht begrenzt und kann mehrere Kontinente umfassen.", ROLE_MERKMAL, key="Reichweite"),
                            S("Unterseekabel und das weltweite Internet sind typische Beispiele.", ROLE_MERKMAL, key="Beispiel"),
                            S("Filialen in verschiedenen Staaten werden über gemietete Leitungen verbunden.", ROLE_EXAMPLE),
                        ],
                        abbreviation="WAN",
                        spelled_out="Wide Area Network",
                    ),
                    U(
                        "MAN",
                        [
                            S("Ein %%MAN%% verbindet mehrere Gebäude innerhalb einer Stadt.", ROLE_DEFINITION),
                            S("Die Reichweite liegt bei bis zu etwa einhundert Kilometern.", ROLE_MERKMAL, key="Reichweite"),
                            S("Das öffentliche Telefonnetz und Stadtnetze sind typische Beispiele.", ROLE_MERKMAL, key="Beispiel"),
                            S("Verwaltung, Schulen und Betriebe einer Stadt werden darüber verbunden.", ROLE_EXAMPLE),
                        ],
                        abbreviation="MAN",
                        spelled_out="Metropolitan Area Network",
                    ),
                    U(
                        "LAN",
                        [
                            S("Ein %%LAN%% verbindet Geräte innerhalb eines Gebäudes oder einer Etage.", ROLE_DEFINITION),
                            S("Die Reichweite liegt bei etwa einhundert Metern im Gebäude.", ROLE_MERKMAL, key="Reichweite"),
                            S("Computer, Fernseher und Spielkonsolen werden über dieses Netz verbunden.", ROLE_MERKMAL, key="Beispiel"),
                            S("Ein Switch verteilt die Datenpakete innerhalb des Gebäudes.", ROLE_MERKMAL),
                        ],
                        abbreviation="LAN",
                        spelled_out="Local Area Network",
                    ),
                    U(
                        "PAN",
                        [
                            S("Ein %%PAN%% verbindet Geräte in der unmittelbaren Nähe einer Person.", ROLE_DEFINITION),
                            S("Die Reichweite beträgt in der Regel etwa zehn Meter.", ROLE_MERKMAL, key="Reichweite"),
                            S("Bluetooth, USB und Infrarot sind typische Techniken dafür.", ROLE_MERKMAL, key="Beispiel"),
                            S("Der Stromverbrauch bleibt gering, weil nur kurze Strecken überbrückt werden.", ROLE_MERKMAL),
                        ],
                        abbreviation="PAN",
                        spelled_out="Personal Area Network",
                    ),
                    U(
                        "CAN",
                        [
                            S("Ein %%CAN%% verbindet Steuergeräte in Fahrzeugen und kleinen Anlagen.", ROLE_DEFINITION),
                            S("Im Fahrzeug reicht die Verbindung von etwa zehn Zentimetern bis zu zehn Metern.", ROLE_MERKMAL, key="Reichweite"),
                            S("Der CAN-Bus verbindet Mikrocontroller in elektronischen Steuergeräten von Autos.", ROLE_MERKMAL, key="Beispiel"),
                            S("Die Teilnehmer teilen sich ein Kabel und senden nur bei freiem Bus.", ROLE_MERKMAL),
                        ],
                        abbreviation="CAN",
                        spelled_out="Controller Area Network",
                    ),
                    U(
                        "BAN",
                        [
                            S("Ein %%BAN%% verbindet Sensoren am Körper einer Person.", ROLE_DEFINITION),
                            S("Am Körper reicht die Verbindung von etwa zehn Zentimetern bis zu einem Meter.", ROLE_MERKMAL, key="Reichweite"),
                            S("Smartwatches und medizinische Sensoren am Handgelenk sind typische Geräte.", ROLE_MERKMAL, key="Beispiel"),
                            S("Die Daten bleiben in der Nähe des Trägers und verlassen das Umfeld nicht.", ROLE_MERKMAL),
                        ],
                        abbreviation="BAN",
                        spelled_out="Body Area Network",
                    ),
                ),
            ),
            ST(
                "Netzklassen",
                (
                    U(
                        "Netzklasse",
                        [
                            S("Eine %%Netzklasse%% ordnet eine IP-Adresse einem festen Bereich von Adressen zu.", ROLE_DEFINITION),
                            S("Die Einteilung in die Klassen A bis E wird heute nicht mehr verwendet.", ROLE_MERKMAL),
                            S("Das classful Routing vergab Netze ausschließlich anhand dieser Klassen.", ROLE_MERKMAL),
                            S("Die Klassengrenzen lagen an den ersten Bits der Adresse.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
        ),
        pool=2,
    ),
    T(
        "Adressierung",
        (
            ST(
                "Adressbereiche",
                (
                    U(
                        "Private Adresse",
                        [
                            S("Eine %%private Adresse%% wird nur innerhalb eines eigenen Netzes verwendet.", ROLE_DEFINITION),
                            S("Für private Netze sind die Bereiche 10.0.0.0/8, 172.16.0.0/12 und 192.168.0.0/16 reserviert.", ROLE_MERKMAL, key="Bereich"),
                            S("Adressen aus diesem Bereich dürfen im öffentlichen Internet nicht geroutet werden.", ROLE_MERKMAL),
                            S("Ein Router übersetzt die interne Adresse beim Zugriff nach außen.", ROLE_MERKMAL),
                            S("Die Vergabe erfolgt im eigenen Netz, meist durch einen DHCP-Server.", ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Loopback-Adresse",
                        [
                            S("Die %%Loopback-Adresse%% verweist immer auf den Rechner selbst.", ROLE_DEFINITION),
                            S("Der gesamte Bereich 127.0.0.0/8 ist ausschließlich diesem Zweck vorbehalten.", ROLE_MERKMAL, key="Bereich"),
                            S("Ein Paket an 127.0.0.1 verlässt den Rechner nicht, sondern wird intern zurückgegeben.", ROLE_MERKMAL),
                            S("Ein Ping auf 127.0.0.1 prüft den eigenen Netzwerkstack.", ROLE_EXAMPLE),
                        ],
                    ),
                    U(
                        "Link-lokale Adresse",
                        [
                            S("Eine %%link-lokale Adresse%% gilt nur innerhalb eines lokalen Netzes.", ROLE_DEFINITION),
                            S("Der Bereich 169.254.0.0/16 ist ausschließlich für diese Adressen vorgesehen.", ROLE_MERKMAL, key="Bereich"),
                            S("Ohne Antwort von DHCP vergibt sich ein Rechner selbst eine Adresse aus diesem Bereich.", ROLE_MERKMAL),
                            S("Alle Geräte im selben Bereich können darüber miteinander kommunizieren.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
            ST(
                "IP-Paket",
                (
                    U(
                        "IP-Paket",
                        [
                            S("Ein %%IP-Paket%% besteht aus einem Kopfbereich und den eigentlichen Nutzdaten.", ROLE_DEFINITION),
                            S("Im Kopf stehen die Absender- und die Empfängeradresse.", ROLE_MERKMAL),
                            S("Der Pakettyp und die Größe der Nutzdaten sind ebenfalls vermerkt.", ROLE_MERKMAL),
                            S("Der Kopf enthält Angaben, die für die Weiterleitung durch Router nötig sind.", ROLE_MERKMAL),
                        ],
                    ),
                ),
            ),
        ),
        pool=2,
    ),
    T(
        "Netzwerkgeräte und Dienste",
        (
            ST(
                "Geräte im Netz",
                (
                    U(
                        "Router",
                        [
                            S("Ein %%Router%% verbindet verschiedene Netze und leitet Datenpakete weiter.", ROLE_DEFINITION),
                            S("Ein Router arbeitet auf Schicht 3, der Vermittlungsschicht.", ROLE_MERKMAL, key="Schicht"),
                            S("Anhand der Zieladresse entscheidet er, über welchen Weg ein Paket läuft.", ROLE_MERKMAL),
                            S("In jedem angeschlossenen Netz besitzt er eine eigene Adresse.", ROLE_MERKMAL),
                            S("Ohne ihn könnten verschiedene Netze nicht miteinander kommunizieren.", ROLE_JUSTIFICATION),
                        ],
                    ),
                    U(
                        "Switch",
                        [
                            S("Ein %%Switch%% verbindet Geräte innerhalb eines Netzes und verteilt die Daten gezielt.", ROLE_DEFINITION),
                            S("Er lernt die MAC-Adressen der angeschlossenen Geräte und leitet nur an das Ziel weiter.", ROLE_MERKMAL),
                            S("Jedes Gerät erhält eine eigene Leitung statt eines gemeinsamen Mediums.", ROLE_ADVANTAGE),
                            S("Ein Switch arbeitet hauptsächlich auf Schicht 2 und wertet normalerweise keine IP-Adressen aus.", ROLE_MERKMAL, key="Schicht"),
                            S("Mit einer Routingfunktion arbeitet ein Switch zusätzlich auf Schicht 3.", ROLE_MERKMAL, key="Schicht"),
                        ],
                    ),
                    U(
                        "Proxy",
                        [
                            S("Ein %%Proxy%% vermittelt Anfragen zwischen einem Client und dem Zielserver.", ROLE_DEFINITION),
                            S("Der Client spricht mit dem Vermittler und nicht direkt mit dem Ziel.", ROLE_MERKMAL),
                            S("Alle Zugriffe lassen sich an einer Stelle filtern und protokollieren.", ROLE_ADVANTAGE),
                            S("Er entlastet die Verbindung und erhöht die Sicherheit des Netzes.", ROLE_ADVANTAGE),
                        ],
                    ),
                    U(
                        "Firewall",
                        [
                            S("Eine %%Firewall%% kontrolliert die Datenpakete anhand fester Regeln.", ROLE_DEFINITION),
                            S("Nicht erlaubte Verbindungen werden blockiert, bevor sie ein Gerät erreichen.", ROLE_MERKMAL),
                            S("Die Regeln legen fest, welche Adressen und Ports zugelassen sind.", ROLE_MERKMAL),
                            S("Eine Firewall ersetzt keine aktuellen Sicherheitsupdates auf den Geräten.", ROLE_PLAIN),
                        ],
                    ),
                ),
            ),
            ST(
                "Ports und Dienste",
                (
                    U(
                        "Port",
                        [
                            S("Ein %%Port%% ist der nummerierte Zugang, über den ein Dienst Daten annimmt.", ROLE_DEFINITION),
                            S("Die Firewall gibt bestimmte Nummern für eingehende Verbindungen frei.", ROLE_MERKMAL),
                            S("Jeder Dienst lauscht auf einer festen Nummer seines Rechners.", ROLE_MERKMAL),
                            S("Die Nummern der Ports reichen von 0 bis 65535.", ROLE_MERKMAL),
                        ],
                    ),
                    U(
                        "HTTP",
                        [
                            S("Über %%HTTP%% werden Webseiten zwischen Server und Browser übertragen.", ROLE_DEFINITION),
                            S("Der Dienst lauscht standardmäßig auf dem Port 80.", ROLE_MERKMAL, key="Port"),
                            S("Die Übertragung erfolgt unverschlüsselt, deshalb wird heute meist eine gesicherte Variante verwendet.", ROLE_MERKMAL),
                            S("Eine Anfrage besteht aus einer Methode, einer Adresse und einem Kopfbereich.", ROLE_MERKMAL),
                        ],
                        abbreviation="HTTP",
                        spelled_out="Hypertext Transfer Protocol",
                    ),
                    U(
                        "SMTP",
                        [
                            S("Über %%SMTP%% werden E-Mails vom Client zum Mailserver übertragen.", ROLE_DEFINITION),
                            S("Der Dienst lauscht standardmäßig auf dem Port 25.", ROLE_MERKMAL, key="Port"),
                            S("Für den verschlüsselten Versand wird meist ein anderer Port verwendet.", ROLE_MERKMAL),
                        ],
                        abbreviation="SMTP",
                        spelled_out="Simple Mail Transfer Protocol",
                    ),
                ),
            ),
            ST(
                "Zuverlässige Übertragung",
                (
                    U(
                        "Wiederholung",
                        [
                            S("Eine %%Wiederholung%% sendet ein Paket erneut, wenn die Bestätigung ausbleibt.", ROLE_DEFINITION),
                            S("Der Sender wartet eine feste Zeit auf die Antwort des Empfängers.", ROLE_MERKMAL),
                            S("Bleibt die Bestätigung aus, gilt das Paket als verloren.", ROLE_MERKMAL),
                            S("So kommen fehlende Daten trotz Störungen vollständig an.", ROLE_JUSTIFICATION),
                        ],
                    ),
                ),
            ),
        ),
        pool=2,
    ),
) + OSI
