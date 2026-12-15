"""The Deutsch content: application documents and the job interview.

Written from the Deutsch reference notes. Each entry is a claim about a unit,
never a question; a gap is marked with %%markers%% and stored as its own field.
"""
from __future__ import annotations

from core.question_engine import ROLE_DEFINITION, ROLE_MERKMAL

from .statement_spec import S, ST, T, U

DEUTSCH = (
    T(
        "Lebenslauf",
        (
            ST(
                "Inhalt",
                (
                    U(
                        "Persönliche Daten",
                        [
                            S(
                                "Der Lebenslauf beginnt mit den %%persönlichen Daten%% wie Name und Adresse.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Zur Adresse gehören Straße, Postleitzahl und Wohnort der Bewerberin oder des Bewerbers.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Geburtsort, Geburtsdatum und Staatsangehörigkeit ergänzen die persönlichen Angaben.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Der Familienstand ist eine freiwillige Angabe im Lebenslauf.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Schulischer Werdegang",
                        [
                            S(
                                "Der %%schulische Werdegang%% nennt die besuchten Schulen mit Abschluss und Zeitraum.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Die Grundschule muss im Lebenslauf nicht erwähnt werden.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Für jede Schule werden der Abschluss und der Zeitraum angegeben.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Beruflicher Werdegang",
                        [
                            S(
                                "Der %%berufliche Werdegang%% listet Ausbildungs- und Arbeitsstellen mit Zeitraum.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Weiterbildungen und Praktika werden nur genannt, wenn sie für die Stelle wichtig sind.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Zu jeder Station gehören die Aufgabe und die Dauer der Tätigkeit.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Kenntnisse und Qualifikationen",
                        [
                            S(
                                "Zu den %%Kenntnissen%% zählen Sprachkenntnisse, EDV-Kenntnisse und der Führerschein.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Im Lebenslauf werden nur Fertigkeiten genannt, die für die Stelle relevant sind.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Sprachfähigkeiten werden im Lebenslauf mit dem erreichten Niveau angegeben.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Abschluss des Lebenslaufs",
                        [
                            S(
                                "Ort, Datum und Unterschrift schließen den %%Lebenslauf%% ab.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Die Unterschrift erfolgt eigenhändig oder digital auf dem Ausdruck.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Der Lebenslauf endet mit dem Datum und der eigenhändigen Unterschrift.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                ),
                pool=4,
            ),
            ST(
                "Form",
                (
                    U(
                        "Tabellenform",
                        [
                            S(
                                "Der Lebenslauf wird klar und übersichtlich in %%Tabellenform%% gestaltet.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Eine bestimmte Vorlage ist nicht notwendig, Kreativität darf eine Rolle spielen.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Die Tabelle ordnet die Angaben in klaren Spalten und Zeilen.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Chronologische Reihenfolge",
                        [
                            S(
                                "Der schulische und berufliche Werdegang stehen in %%chronologischer Reihenfolge%%.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Die Angaben werden von der ältesten zur neuesten Station geordnet.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Eine klare Reihenfolge erleichtert das Lesen des Lebenslaufs.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Schriftgröße",
                        [
                            S(
                                "Für den Lebenslauf wird eine %%Schriftgröße%% von 10 bis 12 Punkt verwendet.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Eine kleinere Schrift erschwert das Lesen im Lebenslauf.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Alle Angaben erscheinen im gesamten Dokument in derselben Größe.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Zeilenabstand",
                        [
                            S(
                                "Der %%Zeilenabstand%% im Lebenslauf beträgt genau 1,5 Zeilen.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Ein einheitlicher Abstand zwischen den Zeilen sorgt für ein ruhiges Schriftbild.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Zu enge Zeilen machen den Text schwer lesbar.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Überschrift",
                        [
                            S(
                                "Die %%Überschrift%% des Lebenslaufs lautet einfach und klar Lebenslauf.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Der Titel steht gut sichtbar über dem Tabellenteil.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Ein klarer Titel zeigt sofort, welches Dokument vorliegt.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                ),
                pool=4,
            ),
        ),
    ),
    T(
        "Bewerbungsschreiben",
        (
            ST(
                "Kopf und Adressen",
                (
                    U(
                        "Eigene Adresse",
                        [
                            S(
                                "Die %%eigene Adresse%% wird linksbündig in eigene Zellen geschrieben.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Name, Straße, Postleitzahl, Ort, Telefonnummer und E-Mail bilden den Absender.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Nach der Vorwahl der Telefonnummer folgt ein Leerzeichen.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Anschrift des Unternehmens",
                        [
                            S(
                                "Die %%Anschrift des Unternehmens%% steht linksbündig mit einer Angabe pro Zeile.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Firmenname, Ansprechpartner, Straße sowie Postleitzahl und Ort bilden den Adressblock.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Zwei Leerzeilen trennen die eigene Adresse von der Firmenadresse.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Ort und Datum",
                        [
                            S(
                                "Drei Leerzeilen nach der Anschrift folgen %%Ort und Datum%%.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Das Datum wird zum Beispiel als 21. Oktober 2026 geschrieben.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Im Bewerbungsschreiben werden Jahreszahlen immer vollständig vierstellig geschrieben.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                ),
                pool=4,
            ),
            ST(
                "Betreff und Anrede",
                (
                    U(
                        "Betreff",
                        [
                            S(
                                "Der %%Betreff%% verdeutlicht in wenigen Worten, worum es in dem Schreiben geht.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Die Zeile wird immer linksbündig in Fettschrift gesetzt.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Zwei Leerzeilen nach Ort und Datum stehen vor der Zeile mit dem Anliegen.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Anrede",
                        [
                            S(
                                "Die %%Anrede%% folgt zwei Leerzeilen nach dem Betreff.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Ist der Name unbekannt, wird Sehr geehrte Damen und Herren geschrieben.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Ist der Name bekannt, wird die Person mit Sehr geehrter Herr oder Sehr geehrte Frau angesprochen.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Einstieg",
                        [
                            S(
                                "Der %%Einstieg%% nennt die Fundstelle der Stellenanzeige und die Stelle.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Eine Leerzeile nach der Anrede folgt der erste Textabsatz.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Der gesamte Text ist in klare Absätze aufgeteilt.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                ),
                pool=4,
            ),
            ST(
                "Hauptteil und Schluss",
                (
                    U(
                        "Hauptteil",
                        [
                            S(
                                "Der %%Hauptteil%% beschreibt derzeitige Tätigkeiten sowie bisherige und angestrebte Abschlüsse.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Ein weiterer Abschnitt nennt Argumente für die Eignung auf die Stelle.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Zwischen den Absätzen liegt ein Abstand von 8 Punkt.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Schluss",
                        [
                            S(
                                "Der %%Schluss%% enthält einen Satz, der auf eine Einladung zum Vorstellungsgespräch zielt.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Das Ende bleibt im gesamten Bewerbungsschreiben stets höflich.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Der letzte Satz rundet das Bewerbungsschreiben stimmig ab.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Grußformel",
                        [
                            S(
                                "Die %%Grußformel%% lautet im Schreiben standardmäßig Mit freundlichen Grüßen.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Der Abschlussgruß kann abgewandelt werden, bleibt aber höflich.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Der Abschlussgruß steht am Ende des Textes vor der Unterschrift.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Unterschrift",
                        [
                            S(
                                "Die %%Unterschrift%% steht eine Leerzeile nach dem Text.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Der Name wird mit Vor- und Nachname vollständig geschrieben.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Drei Leerzeilen nach der Grußformel stehen vor dem Namenszug.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Akademische Grade wie Prof. oder Dr. stehen unmittelbar vor dem Namen.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Anlagen",
                        [
                            S(
                                "Die %%Anlagen%% werden eine Leerzeile nach der Unterschrift aufgelistet.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Lebenslauf, Zeugnisse und Bescheinigungen sind typische Beilagen der Bewerbung.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Die Unterlagen werden in der richtigen Reihenfolge beigefügt.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                ),
                pool=4,
            ),
            ST(
                "Sprache und Tipps",
                (
                    U(
                        "Floskeln",
                        [
                            S(
                                "%%Floskeln%% und leere Phrasen werden im Bewerbungsschreiben vermieden.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Eine konkrete und klare Sprache wirkt überzeugender als leere Redewendungen.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Leere Redewendungen sagen wenig über die Fähigkeiten des Bewerbers aus.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Konjunktiv",
                        [
                            S(
                                "Der %%Konjunktiv%% wird im Bewerbungsschreiben immer bewusst vermieden.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Statt ich würde mich eignen heißt es ich eigne mich für die Stelle.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Der Indikativ wirkt sicherer und klarer als die Möglichkeitsform.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Passiv",
                        [
                            S(
                                "Das %%Passiv%% stellt die Handlung in den Vordergrund.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Passivkonstruktionen werden im Bewerbungsschreiben von Bewerbern bewusst vermieden.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Aktive Formulierungen zeigen im Schreiben klare persönliche Verantwortung.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Ein aktiver Satz nennt den Handelnden klar und verständlich.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Rechtschreibung",
                        [
                            S(
                                "Die %%Rechtschreibung%% prüft die korrekte Schreibweise aller Wörter im Text.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Fehler im Text werden vor dem Absenden gründlich korrigiert.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Eine zweite Person liest den Text zur Kontrolle.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Fehlerfreie Texte hinterlassen beim Leser einen professionellen Eindruck.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Anforderungsprofil",
                        [
                            S(
                                "Das %%Anforderungsprofil%% der Stellenanzeige wird mit dem eigenen Profil abgeglichen.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Nur Informationen, die zur Stelle passen, werden im Schreiben genannt.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Der Text nennt die wichtigsten Erwartungen der Stelle.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                ),
                pool=4,
            ),
        ),
    ),
    T(
        "Vorstellungsgespräch",
        (
            ST(
                "Vorbereitung",
                (
                    U(
                        "Vorbereitung",
                        [
                            S(
                                "Zur %%Vorbereitung%% gehört die Bestätigung des Termins für das Gespräch.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Informationen über das Unternehmen und den Beruf werden vorher gesammelt.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Eine Mappe, passende Kleidung und Pünktlichkeit gehören zum Termin.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Selbstvorstellung",
                        [
                            S(
                                "Die %%Selbstvorstellung%% bereitet der Bewerber vor dem Gespräch gründlich vor.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Der Bewerber leitet das Gespräch mit dem eigenen Werdegang gezielt.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Wichtige Lebensstationen, der Werdegang sowie Stärken und Schwächen werden dabei genannt.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Der Auftritt soll den Bewerber ohne Übertreibung gut verkaufen.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Unternehmensprofil",
                        [
                            S(
                                "Das %%Unternehmensprofil%% und die Stellenbeschreibung werden im Gespräch erläutert.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Wer das Unternehmen kennt, kann Fragen gezielt beantworten.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Der Betrieb stellt Aufgaben, Produkte und Ziele dar.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                ),
                pool=4,
            ),
            ST(
                "Gesprächsablauf",
                (
                    U(
                        "Begrüßung",
                        [
                            S(
                                "Die %%Begrüßung%% schafft eine entspannte Atmosphäre, zum Beispiel mit einem Eisbrecher.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Lächeln, Blickkontakt und der Name des Gesprächspartners prägen den ersten Eindruck.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Ein freundlicher Auftakt lockert die Atmosphäre im Gespräch.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Gesprächseröffnung",
                        [
                            S(
                                "Die %%Gesprächseröffnung%% erläutert kurz den Ablauf des Gesprächs.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Der erste Eindruck entscheidet über den weiteren Verlauf des Gesprächs.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Ein klarer Ablauf gibt dem Bewerber im Gespräch Sicherheit.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Aktives Zuhören",
                        [
                            S(
                                "Beim %%aktiven Zuhören%% werden Zwischenfragen mit Vorsicht gestellt.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Wer im Gespräch aufmerksam zuhört, kann passende Antworten geben.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Nachfragen zeigen im Gespräch aufrichtiges Interesse am Gegenüber.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Fragen des Bewerbers",
                        [
                            S(
                                "Die %%Fragen des Bewerbers%% klären offene Punkte zum Arbeitsplatz.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Geeignete Themen sind Tätigkeitsfeld, Kollegen, Eingliederung und Aufstiegsmöglichkeiten.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Für den Termin wird eine vorbereitete Liste verwendet.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Gesprächsabschluss",
                        [
                            S(
                                "Am %%Gesprächsabschluss%% wird der früheste Eintrittstermin verbindlich geklärt.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Am Gesprächsabschluss werden die Gehaltsvorstellungen des Bewerbers geklärt.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Das Gehalt wird nicht von sich aus angesprochen.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Zum Abschluss bedankt sich der Bewerber beim Gesprächspartner höflich.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                ),
                pool=4,
            ),
            ST(
                "Fragen im Gespräch",
                (
                    U(
                        "Gehaltsfrage",
                        [
                            S(
                                "Die %%Gehaltsfrage%% wird beantwortet, ohne das Gehalt selbst anzusprechen.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Eine realistische Gehaltsvorstellung orientiert sich an der Stelle und der Branche.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Die Antwort auf die Frage bleibt sachlich und konkret.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Stärken und Schwächen",
                        [
                            S(
                                "Bei %%Stärken und Schwächen%% nennt der Bewerber konkrete Beispiele.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Negative Seiten werden als Lernfeld formuliert, nicht als Ausrede.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Positive Seiten werden mit einer passenden Situation aus dem Berufsleben belegt.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Trickfrage",
                        [
                            S(
                                "Eine %%Trickfrage%% prüft, wie der Bewerber mit unerwarteten Situationen umgeht.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Die Antwort bleibt ruhig und nachvollziehbar, auch wenn die Frage absurd wirkt.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Bei einer unerwarteten Frage zählt der Gedankengang mehr als die perfekte Lösung.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                ),
                pool=4,
            ),
            ST(
                "Unzulässige Fragen",
                (
                    U(
                        "Familienplanung",
                        [
                            S(
                                "Fragen zur %%Familienplanung%% sind im Vorstellungsgespräch generell unzulässig.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Dazu gehören auch Fragen nach Schwangerschaft, Kinderwunsch und Familienstand.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Der Bewerber muss zu diesen Plänen keine Auskunft geben.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Religion und Politik",
                        [
                            S(
                                "Fragen zu %%Religion und Politik%% sind im Vorstellungsgespräch unzulässig.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Dazu gehören auch Fragen nach Konfession, Parteizugehörigkeit und Gewerkschaft.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Persönliche Überzeugungen gehören zur privaten Sphäre des Bewerbers.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Gesundheit",
                        [
                            S(
                                "Fragen zur %%Gesundheit%% sind nur zulässig, wenn die Tätigkeit es erfordert.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Fragen nach Krankheiten in der Familie sind unzulässig.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Der Bewerber muss bestehende Einschränkungen nicht ungefragt nennen.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                    U(
                        "Privatleben",
                        [
                            S(
                                "Fragen zum %%Privatleben%% wie Schulden oder Vorstrafen sind unzulässig.",
                                ROLE_DEFINITION,
                            ),
                            S(
                                "Der Bewerber muss private Angelegenheiten im Gespräch nicht offenlegen.",
                                ROLE_MERKMAL,
                            ),
                            S(
                                "Private Dinge haben keinen Bezug zur beruflichen Leistung.",
                                ROLE_MERKMAL,
                            ),
                        ],
                    ),
                ),
                pool=4,
            ),
        ),
    ),
)
