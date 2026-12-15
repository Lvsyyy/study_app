"""German subject reference: application documents and job interviews."""


def _bullets(items):
    return "\n".join(f"• {item}" for item in items)


def _block(heading, lines):
    return "\n".join(lines)


DEUTSCH_INFOS = (
    # --- Deutsch · Lebenslauf -----------------------------------------------
    ("Deutsch", "Lebenslauf", "Inhalt und Aufbau", _block("Inhalt und Aufbau", (
        "Persönliche Daten:",
        _bullets((
            "Vor- und Nachname",
            "Vollständige Adresse",
            "Telefonnummer",
            "E-Mail-Adresse",
            "Geburtsort",
            "Geburtsdatum",
            "Staatsangehörigkeit",
            "Familienstand (Angabe optional)",
        )),
        "",
        "Schulischer Werdegang:",
        _bullets((
            "Besuchte Schulen mit Abschluss und Zeitraum",
            "Die Grundschule muss nicht erwähnt werden.",
        )),
        "",
        "Beruflicher Werdegang:",
        _bullets((
            "Ausbildungs- und Arbeitsstellen mit Zeitraum",
            "Weiter- und Fortbildungen sowie Praktika, soweit sie für die Stelle zielführend sind",
        )),
        "",
        "Kenntnisse und Qualifikationen:",
        _bullets((
            "Zum Beispiel Sprachkenntnisse, EDV-Kenntnisse und Führerschein",
            "Nur Kenntnisse nennen, die für die Stelle relevant sind.",
        )),
        "",
        "Ort und Datum sowie die Unterschrift eigenhändig oder digital schließen den Lebenslauf ab.",
    ))),
    ("Deutsch", "Lebenslauf", "Form und Gestaltung", _bullets((
        "Überschrift: Lebenslauf",
        "Der Lebenslauf wird in Tabellenform gestaltet.",
        "Der schulische und berufliche Werdegang stehen in chronologischer Reihenfolge.",
        "Schriftgröße: 10 bis 12 Punkt",
        "Zeilenabstand: 1,5 zeilig",
        "Eine bestimmte Vorlage ist nicht notwendig; Kreativität darf eine Rolle spielen.",
    ))),

    # --- Deutsch · Bewerbungsschreiben --------------------------------------
    ("Deutsch", "Bewerbungsschreiben", "Eigene Adresse", _block("Eigene Adresse", (
        "Die eigene Adresse steht linksbündig, und jede Angabe hat eine eigene Zelle.",
        _bullets((
            "Vor- und Nachname",
            "Straße",
            "Postleitzahl und Wohnort",
            "Telefonnummer",
            "E-Mail-Adresse",
        )),
        "",
        "Bei der Telefonnummer folgt nach der Vorwahl ein Leerzeichen; vor einer Durchwahl steht ein Bindestrich.",
    ))),
    ("Deutsch", "Bewerbungsschreiben", "Anschrift des Unternehmens", _block("Anschrift des Unternehmens", (
        "Die vollständige Anschrift des Unternehmens steht linksbündig, und jede Angabe hat eine eigene Zeile.",
        _bullets((
            "Firmenname",
            "Ansprechpartner oder Abteilung",
            "Straße",
            "Postleitzahl und Ort",
        )),
        "",
        "Zwei Leerzeilen trennen die eigene Adresse von der Anschrift des Unternehmens.",
    ))),
    ("Deutsch", "Bewerbungsschreiben", "Ort, Datum und Betreff", _bullets((
        "Drei Leerzeilen nach der Anschrift des Unternehmens folgen Ort und Datum.",
        "Mögliche Schreibweisen des Datums: 2026-10-21, 21.10.2026 oder 21. Oktober 2026.",
        "Jahreszahlen werden immer vierstellig geschrieben.",
        "Zwei Leerzeilen nach Ort und Datum folgt der Betreff.",
        "Der Betreff verdeutlicht in wenigen Worten, worum es in dem Schreiben geht.",
        "Der Betreff steht linksbündig und in Fettschrift.",
    ))),
    ("Deutsch", "Bewerbungsschreiben", "Anrede und Einstieg", _block("Anrede und Einstieg", (
        "Zwei Leerzeilen nach dem Betreff folgt die Anrede.",
        _bullets((
            "Ist der Name des Empfängers unbekannt: Sehr geehrte Damen und Herren",
            "Ist der Name bekannt: Sehr geehrter Herr Becker",
        )),
        "",
        "Eine Leerzeile nach der Anrede folgt der Einstieg.",
        "Der Einstieg nennt die Fundstelle der Stellenanzeige und die Stelle, auf die sich beworben wird.",
        "Das Schreiben hat eine klare Struktur und ist in Absätze gegliedert.",
        "Zwischen den Absätzen liegt ein Abstand von 8 Punkt.",
    ))),
    ("Deutsch", "Bewerbungsschreiben", "Hauptteil und Schluss", _bullets((
        "Der Hauptteil enthält einen Abschnitt über derzeitige Tätigkeiten sowie bisherige und angestrebte Abschlüsse.",
        "Ein weiterer Abschnitt nennt Argumente, die die Eignung für die Stelle untermauern.",
        "Der Schluss enthält einen Satz, der auf eine Einladung zum Vorstellungsgespräch zielt.",
    ))),
    ("Deutsch", "Bewerbungsschreiben", "Grußformel und Unterschrift", _block("Grußformel und Unterschrift", (
        _bullets((
            "Standard-Grußformel: Mit freundlichen Grüßen",
            "Die Grußformel kann abgewandelt werden.",
        )),
        "",
        "Eine Leerzeile nach dem Text folgt die Unterschrift mit Vor- und Nachname.",
        "Die Unterschrift erfolgt eigenhändig oder digital.",
        "Drei Leerzeilen nach der Grußformel stehen vor der Unterschrift.",
        "Akademische Grade wie Prof., Dr. oder Dipl.-Ing. stehen unmittelbar vor dem Namen.",
        "Bezeichnungen können bei der Unterschrift unterhalb des Namens platziert werden.",
        "Wenn zwei Mitarbeiter unterzeichnen, steht der Ranghöhere links.",
    ))),
    ("Deutsch", "Bewerbungsschreiben", "Anlagen", _bullets((
        "Eine Leerzeile nach der Unterschrift folgt die Auflistung der Anlagen.",
        "Anlagen sind zum Beispiel Lebenslauf, Zeugnisse und Bescheinigungen.",
    ))),
    ("Deutsch", "Bewerbungsschreiben", "Tipps", _bullets((
        "Den Ansprechpartner herausfinden, um die Bewerbung persönlicher zu gestalten; dazu die Zentrale anrufen und die Stellenanzeige sichten.",
        "Rechtschreib- und Grammatikfehler vermeiden und den Text von anderen Personen korrekturlesen lassen.",
        "Floskeln und Phrasen vermeiden.",
        "Das Anforderungsprofil miteinbeziehen und das Schreiben mit dem Profil abgleichen.",
        "Unnötige Informationen weglassen.",
        "Den Konjunktiv vermeiden und den Indikativ verwenden.",
        "Beispiel: Statt „Ich würde mich möglicherweise für die Stelle eignen“ heißt es „Ich eigne mich für die Stelle.“",
        "Eine konkrete, präzise, unkomplizierte und klare Sprache verwenden.",
        "Wortwiederholungen vermeiden und im Satzbau auf eine klare Struktur achten.",
        "Sachlich und selbstbewusst auftreten: keine Übertreibungen, keine Relativierungen und keine offensiven Formulierungen wie möchte, könnte oder würde.",
        "Keine negativen Formulierungen und keine Verneinungen verwenden.",
        "Keine Passivkonstruktionen verwenden.",
    ))),

    # --- Deutsch · Vorstellungsgespräch -------------------------------------
    ("Deutsch", "Vorstellungsgespräch", "Vorbereitung", _bullets((
        "Den Termin für das Vorstellungsgespräch bestätigen.",
        "Informationen über das Unternehmen und den Beruf sammeln.",
        "Die Selbstvorstellung vorbereiten und das Gespräch gezielt leiten.",
        "Eine Mappe zusammenstellen.",
        "Angemessene Kleidung wählen.",
        "Pünktlich erscheinen.",
    ))),
    ("Deutsch", "Vorstellungsgespräch", "Begrüßung und Gesprächseröffnung", _bullets((
        "Die Begrüßung soll eine entspannte Atmosphäre schaffen, zum Beispiel mit einem Eisbrecher.",
        "Der erste Eindruck entscheidet.",
        "Lächeln, Blickkontakt halten und den Gesprächspartner mit Namen ansprechen.",
        "Der Gesprächsablauf wird kurz erläutert.",
    ))),
    ("Deutsch", "Vorstellungsgespräch", "Selbstvorstellung und Vorstellung des Unternehmens", _bullets((
        "Die Selbstvorstellung soll den Bewerber ohne Übertreibung gut verkaufen.",
        "Wichtige Lebensstationen, der Werdegang sowie Stärken und Schwächen gehören zur Selbstvorstellung.",
        "Bei der Vorstellung des Unternehmens werden Unternehmensprofil und Stellenbeschreibung erläutert.",
        "Aktiv zuhören und Zwischenfragen mit gebotener Vorsicht stellen.",
    ))),
    ("Deutsch", "Vorstellungsgespräch", "Fragen des Bewerbers und Gesprächsabschluss", _bullets((
        "Fragen des Bewerbers sollen offene Punkte klären.",
        "Themen sind Tätigkeitsfeld, Kollegen und Vorgesetzte, Zeitplan für die Eingliederung und Aufstiegsmöglichkeiten.",
        "Dabei auf eine vorbereitete Liste zurückgreifen.",
        "Am Gesprächsabschluss werden der früheste Eintrittstermin und die Gehaltsvorstellungen geklärt.",
        "Das Gehalt nie von sich aus ansprechen.",
        "Für das Gespräch bedanken und sich höflich verabschieden.",
    ))),
    ("Deutsch", "Vorstellungsgespräch", "Typische Fragen", _bullets((
        "Erzählen Sie mir etwas über sich.",
        "Warum haben Sie sich für unser Unternehmen beworben?",
        "Was unterscheidet Sie von anderen Bewerbern? Warum sollten wir Sie einstellen?",
        "Aus welchem Grund wollen Sie Ihren derzeitigen Arbeitgeber verlassen?",
        "Wieso haben Sie in Fach xy die Note xy?",
        "Was wissen Sie über unser Unternehmen?",
        "Was möchten Sie in drei, fünf oder zehn Jahren erreicht haben?",
        "Was sind Ihre persönlichen Stärken?",
        "Was stört Sie am meisten an anderen Menschen und wie gehen Sie damit um?",
        "Was sehen Sie als Ihren größten Misserfolg an?",
        "Was würden Sie gerne verdienen?",
        "Was machen Sie in Ihrer Freizeit?",
        "Was sind Ihre Schwächen? Was würden Sie gerne an sich ändern?",
        "Wie gehen Sie mit Kritik um?",
    ))),
    ("Deutsch", "Vorstellungsgespräch", "Fragen über Person, Firma und Trickfragen", _block("Fragen über Person, Firma und Trickfragen", (
        "Fragen über die Person:",
        _bullets((
            "Haben Sie schon einmal in einem Team gearbeitet?",
            "Haben Sie ein Projekt mit Ihren Erfahrungen erstellt?",
        )),
        "",
        "Fragen über die Firma:",
        _bullets((
            "Warum haben Sie sich bei uns beworben?",
            "Was erwarten Sie von uns?",
            "Was wissen Sie schon über uns?",
        )),
        "",
        "Trick- und Einstiegsfragen:",
        _bullets((
            "Wie viele Tennisbälle passen in ein Auto?",
            "Wie schnell kann eine Schildkröte einen Elefanten hoch klettern?",
        )),
        "",
        "Schwierige Fragen:",
        _bullets((
            "Welches Gehalt stellen Sie sich vor?",
            "Was sind Ihre Schwächen und Stärken?",
        )),
    ))),
    ("Deutsch", "Vorstellungsgespräch", "Unzulässige Fragen – Familienplanung", _bullets((
        "Fragen zum Familienstand",
        "Fragen zur sexuellen Neigung (homo- oder heterosexuell)",
        "Fragen zu einer bestehenden Schwangerschaft",
        "Fragen zum Kinderwunsch",
        "Fragen zur Tätigkeit des Partners",
        "Fragen zu den anderen Familienmitgliedern oder Verwandten",
    ))),
    ("Deutsch", "Vorstellungsgespräch", "Unzulässige Fragen – Private Ansichten", _bullets((
        "Fragen zur Religion und Konfession",
        "Fragen zu einer Parteizugehörigkeit",
        "Fragen zur Gewerkschaftszugehörigkeit",
    ))),
    ("Deutsch", "Vorstellungsgespräch", "Unzulässige Fragen – Gesundheit", _bullets((
        "Fragen zum derzeitigen Gesundheitszustand",
        "Fragen zu einer vorhandenen Beeinträchtigung",
        "Fragen zu vergangenen Erkrankungen mit Dauer",
        "Fragen zu schweren Krankheiten in der Familie",
    ))),
    ("Deutsch", "Vorstellungsgespräch", "Unzulässige Fragen – Privatleben", _bullets((
        "Fragen zu Vorstrafen, Straftaten oder Gefängnisaufenthalten",
        "Fragen zum Umgang mit Geld",
        "Fragen zu einer möglichen Verschuldung",
        "Fragen zu Vermögensverhältnissen in der Familie",
        "Fragen zum Privatleben allgemein",
    ))),
)
