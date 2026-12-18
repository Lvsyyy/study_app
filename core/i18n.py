"""Runtime UI translations.

Only interface text is translated. Questions, topics, answers and exercise
content always stay in German, which is why nothing here is applied to them.
"""

LANGUAGES = ("English", "Deutsch")
DEFAULT_LANGUAGE = "English"

_WEEKDAYS = {
    "English": ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"),
    "Deutsch": ("Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"),
}

_WEEKDAYS_LONG = {
    "English": (
        "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday",
    ),
    "Deutsch": (
        "Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag",
    ),
}

_MONTHS = {
    "English": (
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December",
    ),
    "Deutsch": (
        "Januar", "Februar", "März", "April", "Mai", "Juni",
        "Juli", "August", "September", "Oktober", "November", "Dezember",
    ),
}

# Keys are the English source text so call sites stay readable.
GERMAN = {
    # Navigation and shells
    "Home": "Start",
    "Subjects": "Fächer",
    "Statistics": "Statistik",
    "Information": "Informationen",
    "Saved": "Gespeichert",
    "Settings": "Einstellungen",
    "SUBJECTS": "FÄCHER",
    "Practice": "Übung",
    "←  Back": "←  Zurück",
    # Dashboard
    "Dashboard": "Übersicht",
    "Your learning overview": "Dein Lernfortschritt",
    "Day streak": "Tage in Folge",
    "Consecutive study days": "Aufeinanderfolgende Lerntage",
    "Correct": "Richtig",
    "Correct answers": "Richtige Antworten",
    "Wrong": "Falsch",
    "Incorrect answers": "Falsche Antworten",
    "Total questions": "Fragen insgesamt",
    "All recorded attempts": "Alle erfassten Versuche",
    "Study time": "Lernzeit",
    "Active time in the app": "Aktive Zeit in der App",
    "Weak points": "Schwache Themen",
    "Topics with the lowest recorded accuracy": "Themen mit der niedrigsten Trefferquote",
    "Study activity": "Lernaktivität",
    "Each cell is one day. Brighter means more study.": (
        "Jede Zelle ist ein Tag. Heller bedeutet mehr Lernen."
    ),
    "Upcoming Exams": "Anstehende Prüfungen",
    "Loading…": "Lädt…",
    "School schedule": "Stundenplan",
    "Unavailable": "Nicht verfügbar",
    "No upcoming exams found.": "Keine anstehenden Prüfungen gefunden.",
    "No schedule entries found.": "Keine Einträge im Stundenplan gefunden.",
    "Today": "Heute",
    "In {days} days": "In {days} Tagen",
    "{days} days ago": "Vor {days} Tagen",
    "NEW": "NEU",
    "Exam details": "Prüfungsdetails",
    "Study for exam": "Für Prüfung lernen",
    "Close": "Schließen",
    "Less": "Weniger",
    "More": "Mehr",
    "No attempts yet": "Noch keine Versuche",
    "Not enough attempt data yet.": "Noch nicht genug Daten.",
    "Avg {seconds:.1f}s per question": "Ø {seconds:.1f}s pro Frage",
    "{percent} accuracy": "{percent} Trefferquote",
    "{accuracy}% accuracy": "{accuracy}% Trefferquote",
    "{entries} entries": "{entries} Einträge",
    "Unspecified": "Ohne Fach",
    "Could not load exams: {error}": "Prüfungen konnten nicht geladen werden: {error}",
    "Could not load school schedule: {error}": (
        "Stundenplan konnte nicht geladen werden: {error}"
    ),
    "Study time: {minutes} min": "Lernzeit: {minutes} Min",
    "Questions: {questions}": "Fragen: {questions}",
    "{weekday}, {day} {month} {year}": "{weekday}, {day}. {month} {year}",
    # Subjects page
    "Pick a subject to practise": "Wähle ein Fach zum Üben",
    "Random questions generated as you practise": (
        "Zufällige Fragen werden beim Üben erzeugt"
    ),
    "{questions} question(s)  ·  {attempts} attempt(s)": (
        "{questions} Frage(n)  ·  {attempts} Versuch(e)"
    ),
    "Accuracy: {percent}": "Trefferquote: {percent}",
    # Subject menu
    "Choose a topic or practise a selection.": "Wähle ein Thema oder eine Auswahl.",
    "Mixed practice": "Gemischte Übung",
    "Questions from every topic in this subject": (
        "Fragen aus allen Themen dieses Fachs"
    ),
    "Mixed {group} practice": "Gemischte Übung: {group}",
    "Start mixed practice": "Gemischte Übung starten",
    "Topics": "Themen",
    "No topics available yet.": "Noch keine Themen vorhanden.",
    "Exam practice": "Prüfungsübung",
    # Subject names that are words rather than codes
    "Math": "Mathematik",
    "English": "Englisch",
    # Math practice types
    "Binary → Octal": "Binär → Oktal",
    "Binary → Decimal": "Binär → Dezimal",
    "Binary → Hexadecimal": "Binär → Hexadezimal",
    "Octal → Binary": "Oktal → Binär",
    "Octal → Decimal": "Oktal → Dezimal",
    "Octal → Hexadecimal": "Oktal → Hexadezimal",
    "Decimal → Binary": "Dezimal → Binär",
    "Decimal → Octal": "Dezimal → Oktal",
    "Decimal → Hexadecimal": "Dezimal → Hexadezimal",
    "Hexadecimal → Binary": "Hexadezimal → Binär",
    "Hexadecimal → Octal": "Hexadezimal → Oktal",
    "Hexadecimal → Decimal": "Hexadezimal → Dezimal",
    "Binary addition": "Binäre Addition",
    "Binary subtraction": "Binäre Subtraktion",
    "Binary multiplication · writing method": "Binäre Multiplikation · Schreibmethode",
    "Binary multiplication · left shift method": "Binäre Multiplikation · Links-Shift-Methode",
    "Binary division · writing method": "Binäre Division · Schreibmethode",
    # CS_P electrical calculations
    "Elektrotechnik": "Elektrotechnik",
    "Berechnungen": "Berechnungen",
    "Ohm's law · U, R, I": "Ohmsches Gesetz · U, R, I",
    "Power · P, U, I": "Leistung · P, U, I",
    "Power & resistance · P, U, I, R": "Leistung & Widerstand · P, U, I, R",
    "Series circuit · schematic": "Reihenschaltung · Schaltbild",
    "Parallel circuit · schematic": "Parallelschaltung · Schaltbild",
    "Mixed circuit · schematic": "Mischschaltung · Schaltbild",
    "{count} calculation type(s)": "{count} Rechenart(en)",
    "Start electrical practice": "Berechnungen starten",
    # Flowchart block kinds (DIN 66001 wording in German)
    "Start/End": "Start/Ende",
    "Process": "Operation",
    "Decision": "Entscheidung",
    # Statistics page
    "Calculated from your answers and study sessions": (
        "Berechnet aus deinen Antworten und Lernsitzungen"
    ),
    "Accuracy": "Trefferquote",
    "Correct / all attempts": "Richtig / alle Versuche",
    "Total active time": "Gesamte aktive Zeit",
    "Avg. per question": "Ø pro Frage",
    "Time to answer": "Zeit bis zur Antwort",
    "Sessions": "Sitzungen",
    "Times you studied": "Anzahl deiner Lernsitzungen",
    "Longest streak": "Längste Serie",
    "Consecutive days": "Aufeinanderfolgende Tage",
    "Accuracy by subject": "Trefferquote pro Fach",
    "Weakest topics": "Schwächste Themen",
    "No attempts recorded yet.": "Noch keine Versuche erfasst.",
    "Not enough attempt data yet (needs 2+ per topic).": (
        "Noch nicht genug Daten (mindestens 2 pro Thema)."
    ),
    "{percent}  ({attempts} attempts)": "{percent}  ({attempts} Versuche)",
    "{percent}  ({attempts} attempt)": "{percent}  ({attempts} Versuch)",
    "{accuracy}%  ({attempts} attempts)": "{accuracy}%  ({attempts} Versuche)",
    "{accuracy}%  ({attempts} attempt)": "{accuracy}%  ({attempts} Versuch)",
    "{days} d": "{days} T",
    "{streak} day": "{streak} Tag",
    "{streak} days": "{streak} Tage",
    "{seconds}s": "{seconds}s",
    "{minutes} min": "{minutes} Min",
    "{hours} h {minutes:02d} min": "{hours} Std {minutes:02d} Min",
    # Saved page
    "Saved questions": "Gespeicherte Fragen",
    "Questions you starred while practising": (
        "Fragen, die du beim Üben markiert hast"
    ),
    "Practice all saved": "Alle gespeicherten üben",
    "Nothing saved yet. Press “☆ Save” on a question to keep it here.": (
        "Noch nichts gespeichert. Drücke bei einer Frage auf „☆ Speichern“."
    ),
    "Remove": "Entfernen",
    # Information page
    "Pick a subject to read": "Wähle ein Fach zum Lesen",
    "Show all information": "Alle Informationen anzeigen",
    "All information in this subject": "Alle Informationen dieses Fachs",
    "All info": "Alle Infos",
    "Every subject and topic in one document": (
        "Alle Fächer und Themen in einem Dokument"
    ),
    "Contents": "Inhalt",
    "All topics": "Alle Themen",
    "Loading all sections…": "Alle Abschnitte werden geladen…",
    "{topics} topics · {sections} sections": "{topics} Themen · {sections} Abschnitte",
    "Pick a topic on the left": "Wähle links ein Thema",
    "Collapse contents": "Inhalt einklappen",
    "Expand contents": "Inhalt ausklappen",
    "Open on the website": "Auf der Website öffnen",
    # Tutor prompts
    "Tutor prompt": "Tutor-Prompt",
    "Exam prompt": "Prüfungs-Prompt",
    "Copied": "Kopiert",
    "Copy a tutoring prompt with the material of {subject}": (
        "Tutor-Prompt mit dem Stoff von {subject} kopieren"
    ),
    "Open a subject to copy its tutor prompt": (
        "Öffne ein Fach, um seinen Tutor-Prompt zu kopieren"
    ),
    "Copy an exam prompt with only the exam material of {subject}": (
        "Prüfungs-Prompt nur mit dem Prüfungsstoff von {subject} kopieren"
    ),
    "No exam material for this subject yet": (
        "Für dieses Fach gibt es noch keinen Prüfungsstoff"
    ),
    "Previous topic": "Vorheriges Thema",
    "Next topic": "Nächstes Thema",
    "{count} sections": "{count} Abschnitte",
    "Open": "Öffnen",
    "No information for this subject yet.": (
        "Noch keine Informationen für dieses Fach."
    ),
    "No information for this topic yet.": (
        "Noch keine Informationen für dieses Thema."
    ),
    "{count} section(s)": "{count} Abschnitt(e)",
    "{topic}  ·  {count} section(s)": "{topic}  ·  {count} Abschnitt(e)",
    "{topic}  ·  empty": "{topic}  ·  leer",
    # Subnetting page
    "Network address": "Netzwerkadresse",
    "Broadcast address": "Broadcastadresse",
    "Enter an IPv4 address": "IPv4-Adresse eingeben",
    "Decimal": "Dezimal",
    "Binary": "Binär",
    "IP address": "IP-Adresse",
    "Subnet mask": "Subnetzmaske",
    "Choose one of the pre-split rooms and split it further. {count} split(s) left.": (
        "Wähle einen der vorgeteilten Räume und teile ihn weiter. "
        "Noch {count} Teilung(en)."
    ),
    "Split the selected room. {count} split(s) left.": (
        "Teile den markierten Raum. Noch {count} Teilung(en)."
    ),
    "Calculate and label the network. {detail}": (
        "Berechne und beschrifte das Netzwerk. {detail}"
    ),
    "Calculate and label the network. Enter the network and broadcast addresses of all subnets into the fields in the square.": (
        "Berechne und beschrifte das Netzwerk. Trage die Netzwerk- und "
        "Broadcastadressen aller Teilnetze in die Felder im Quadrat ein."
    ),
    "Solutions have been filled in.": "Lösungen wurden eingetragen.",
    "Finish the split first.": "Schließe zuerst die Aufteilung ab.",
    "All network and broadcast addresses are correct.": (
        "Alle Netzwerk- und Broadcastadressen sind korrekt."
    ),
    "Some addresses are wrong or missing. Check the marked fields.": (
        "Einige Adressen sind falsch oder fehlen. Prüfe die markierten Felder."
    ),
    # Flowchart editor
    "Edit connection": "Verbindung bearbeiten",
    "Line type:": "Linientyp:",
    "Edit flowchart block": "PAP-Block bearbeiten",
    "Block text:": "Blocktext:",
    "Add flowchart block": "PAP-Block hinzufügen",
    "Add block": "Block hinzufügen",
    "Delete selected block": "Ausgewählten Block löschen",
    "Drag blocks · Mouse wheel: zoom · Middle/right mouse button: move canvas · Connection: drag a circle": (
        "Blöcke ziehen · Mausrad: Zoom · Mittlere/rechte Maustaste: "
        "Arbeitsfläche bewegen · Verbindung: Kreis ziehen"
    ),
    "Drag a connection and release it on another circle.": (
        "Verbindung ziehen und auf einem anderen Kreis loslassen."
    ),
    "No connection created.": "Keine Verbindung erstellt.",
    "Connection created.": "Verbindung erstellt.",
    # Math menu
    "Choose which type of question to practise.": (
        "Wähle den Aufgabentyp, den du üben möchtest."
    ),
    "All question types in random order": "Alle Aufgabentypen in zufälliger Reihenfolge",
    "Question types": "Aufgabentypen",
    # Question page
    "Type your answer…": "Antwort eingeben…",
    "Complete the calculation…": "Berechnung vervollständigen…",
    "Correct solution": "Richtige Lösung",
    "Correct solution shown below your answer.": (
        "Die richtige Lösung steht unter deiner Antwort."
    ),
    "Check answer": "Antwort prüfen",
    "Skip": "Überspringen",
    "Reset": "Zurücksetzen",
    "Show answer": "Lösung zeigen",
    "☆  Save": "☆  Speichern",
    "★  Saved": "★  Gespeichert",
    "Next  →": "Weiter  →",
    "Practice again": "Noch einmal üben",
    "Continue": "Weiter",
    "Continue · {detail}": "Weiter · {detail}",
    "Back to the question you were on": "Zurück zu der Frage, bei der du warst",
    "Round complete": "Runde abgeschlossen",
    "You answered {answered} question(s): {correct} correct.": (
        "Du hast {answered} Frage(n) beantwortet: {correct} richtig."
    ),
    "Enter an answer first.": "Gib zuerst eine Antwort ein.",
    "Correct ✓": "Richtig ✓",
    "Correct ✓{took}": "Richtig ✓{took}",
    "Subject": "Fach",
    "Correct ✓ (first try counted)": "Richtig ✓ (erster Versuch zählt)",
    "Correct ✓ (retry — not counted)": "Richtig ✓ (Wiederholung — zählt nicht)",
    "Incorrect. {note}Try again or show the answer.": (
        "Falsch. {note}Versuche es erneut oder zeige die Lösung."
    ),
    "Only your first attempt counts. ": "Nur dein erster Versuch zählt. ",
    "All {count} cells are correct.": "Alle {count} Felder sind richtig.",
    "{correct} of {total} cells are correct.": (
        "{correct} von {total} Feldern sind richtig."
    ),
    "{count} cell(s) are still empty.": "{count} Feld(er) sind noch leer.",
    "Solution filled in. Press Reset to try again.": (
        "Lösung eingetragen. Drücke Zurücksetzen, um es erneut zu versuchen."
    ),
    "Two's complement helper": "Zweierkomplement-Hilfe",
    "RESULT · READ REMAINDERS FROM BOTTOM TO TOP ↑": (
        "ERGEBNIS · RESTE VON UNTEN NACH OBEN LESEN ↑"
    ),
    "Question {number}": "Frage {number}",
    "Question {number} of {total}": "Frage {number} von {total}",
    "Topic accuracy: {accuracy}% over {attempts} attempts": (
        "Themen-Trefferquote: {accuracy}% bei {attempts} Versuchen"
    ),
    "Topic accuracy: {accuracy}% over {attempts} attempt": (
        "Themen-Trefferquote: {accuracy}% bei {attempts} Versuch"
    ),
    "No attempts in this topic yet": "Noch keine Versuche in diesem Thema",
    "difficulty": "Schwierigkeit",
    "The question image could not be loaded.": (
        "Das Bild zur Frage konnte nicht geladen werden."
    ),
    "No questions for {heading} yet.": "Noch keine Fragen für {heading}.",
    "Choose a subject from the sidebar to start practising.": (
        "Wähle ein Fach in der Seitenleiste, um zu üben."
    ),
    "The flowchart solution could not be loaded.": (
        "Die PAP-Lösung konnte nicht geladen werden."
    ),
    "Flowchart blocks:": "PAP-Blöcke:",
    "Connections:": "Verbindungen:",
    "Correct options:": "Richtige Optionen:",
    "Correct order:": "Richtige Reihenfolge:",
    "Correct matches:": "Richtige Zuordnungen:",
    "Correct categories:": "Richtige Kategorien:",
    "Drag the items into the correct order:": (
        "Ziehe die Elemente in die richtige Reihenfolge:"
    ),
    "Select a definition…": "Wähle eine Definition…",
    "Drop here": "Hier ablegen",
    "All cards placed correctly.": "Alle Karten richtig zugeordnet.",
    "Right": "Richtig",
    "Wrong – try again.": "Falsch – versuche es erneut.",
    # Settings
    "Appearance": "Darstellung",
    "Color theme": "Farbschema",
    "Icon pack": "Symbolpaket",
    "Language": "Sprache",
    "Cancel": "Abbrechen",
    "Save": "Speichern",
    "Language changed": "Sprache geändert",
    "Restart Study App to apply the new language.": (
        "Starte Study App neu, um die neue Sprache zu übernehmen."
    ),
    # Updates
    "Check for updates": "Nach Updates suchen",
    "Checking…": "Prüfe…",
    "Update Study App": "Study App aktualisieren",
    "Check GitHub for updates and install the latest version? Your progress and settings will be kept.": (
        "Nach Updates auf GitHub suchen und die neueste Version installieren? "
        "Dein Fortschritt und deine Einstellungen bleiben erhalten."
    ),
    "No updates": "Keine Updates",
    "You are already using the latest version.": (
        "Du verwendest bereits die neueste Version."
    ),
    "Update failed": "Update fehlgeschlagen",
    "Could not check for or download the update:\n{error}": (
        "Update konnte nicht geprüft oder heruntergeladen werden:\n{error}"
    ),
    "Could not start the updater:\n{error}": (
        "Der Updater konnte nicht gestartet werden:\n{error}"
    ),
    "GitHub is limiting update checks right now. Please try again after {time}.": (
        "GitHub begrenzt die Update-Prüfungen gerade. "
        "Bitte versuche es nach {time} Uhr erneut."
    ),
    "Update ready": "Update bereit",
    "The app will close, update, and restart.": (
        "Die App wird geschlossen, aktualisiert und neu gestartet."
    ),
    "Update available": "Update verfügbar",
    "A new version of Study App is available. Install it now? Your progress and settings will be kept.": (
        "Eine neue Version von Study App ist verfügbar. Jetzt installieren? "
        "Dein Fortschritt und deine Einstellungen bleiben erhalten."
    ),
    "Later": "Später",
    "Update now": "Jetzt aktualisieren",
    # Statement practice
    "Pick a subtopic to practise, or mix a whole topic.": (
        "Wähle ein Unterthema zum Üben oder mische ein ganzes Thema."
    ),
    "No statements for this subject yet.": (
        "Für dieses Fach gibt es noch keine Aussagen."
    ),
    "{units} unit(s) · {statements} statement(s)": (
        "{units} Einheit(en) · {statements} Aussage(n)"
    ),
    "Mixed practice: {topic}": "Gemischte Übung: {topic}",
    "Exercises": "Aufgaben",
    "Generated or editable exercises beside the statements.": (
        "Erzeugte oder bearbeitbare Aufgaben neben den Aussagen."
    ),
    "No subtopics available yet.": "Noch keine Unterthemen vorhanden.",
    "{name}  ·  {units} unit(s)": "{name}  ·  {units} Einheit(en)",
    "Everything this subject carries, one round.": (
        "Alles, was dieses Fach enthält, in einer Runde."
    ),
    "Computer systems: components, firmware and architecture.": (
        "Computersysteme: Komponenten, Firmware und Architektur."
    ),
    "Computer systems practice: electrical basics, logic gates and circuits.": (
        "Computersysteme Praxis: Elektrotechnik, Logikgatter und Schaltungen."
    ),
    "Choose a topic from the sidebar to start practising.": (
        "Wähle ein Thema in der Seitenleiste, um zu üben."
    ),
    "Not enough content for {heading} yet.": (
        "Für {heading} gibt es noch nicht genug Inhalt."
    ),
    "Item {number} of {total}": "Aufgabe {number} von {total}",
    "Correct so far: {correct} of {answered}": (
        "Bisher richtig: {correct} von {answered}"
    ),
    "You answered {answered} item(s): {correct} correct.": (
        "Du hast {answered} Aufgabe(n) beantwortet: {correct} richtig."
    ),
    "Choose an answer first.": "Wähle zuerst eine Antwort.",
    "{units} unit(s)  ·  {attempts} attempt(s)": (
        "{units} Einheit(en)  ·  {attempts} Versuch(e)"
    ),
    "{count} section(s)  ·  {attempts} attempt(s)": (
        "{count} Abschnitt(e)  ·  {attempts} Versuch(e)"
    ),
    # Generated activity wording
    "Complete the sentence.": "Ergänze den Satz.",
    "What does {term} stand for?": "Wofür steht {term}?",
    "Which statements describe {unit}?": (
        "Welche Aussagen beschreiben {unit}?"
    ),
    "Which characteristics describe {unit}?": (
        "Welche Merkmale beschreiben {unit}?"
    ),
    "Which statement does not describe {unit}?": (
        "Welche Aussage beschreibt {unit} nicht?"
    ),
    "Which term is described here?": "Welcher Begriff wird hier beschrieben?",
    "Which term does this task belong to?": (
        "Zu welchem Begriff gehört diese Aufgabe?"
    ),
    "Which term fills the gap?": "Welcher Begriff gehört in die Lücke?",
    "Match each term with its definition.": (
        "Ordne jedem Begriff die passende Definition zu."
    ),
    "Match each term with what it does.": (
        "Ordne jedem Begriff die passende Aufgabe zu."
    ),
    "Which term fits this statement?": "Welcher Begriff passt zu dieser Aussage?",
    "Put these statements in the correct order.": (
        "Bringe diese Aussagen in die richtige Reihenfolge."
    ),
    "Assign each statement to the right concept.": (
        "Ordne jede Aussage dem richtigen Begriff zu."
    ),
    "How do {first} and {second} differ?": (
        "Wie unterscheiden sich {first} und {second}?"
    ),
    "Also accepted: {answer}": "Ebenfalls gültig: {answer}",
    "Supporting material:": "Ergänzendes Material:",
    "definition": "Definition",
    "aufgabe": "Aufgabe",
    "merkmal": "Merkmal",
    "advantage": "Vorteil",
    "disadvantage": "Nachteil",
    "example": "Beispiel",
    "justification": "Begründung",
    "plain": "Aussage",
    # Saved page
    "Saved units": "Gespeicherte Einheiten",
    "Units you starred while practising": (
        "Einheiten, die du beim Üben markiert hast"
    ),
    "Saved exercises": "Gespeicherte Aufgaben",
    "Code, flowcharts and calculations keep their own storage.": (
        "Code, PAP und Berechnungen werden weiterhin getrennt gespeichert."
    ),
    "Practice all exercises": "Alle Aufgaben üben",
    "Nothing saved yet. Press “☆ Save” on an item to keep its unit here.": (
        "Noch nichts gespeichert. Drücke bei einer Aufgabe „☆ Speichern“."
    ),
    # Vocabulary practice
    "Vocabulary": "Vokabeln",
    "Vocabulary · English ↔ German": "Vokabeln · Englisch ↔ Deutsch",
    "Translate into German": "Übersetze ins Deutsche",
    "Translate into English": "Übersetze ins Englische",
    "Mixed vocabulary": "Vokabeln gemischt",
    "{unit} · {entries} words": "{unit} · {entries} Vokabeln",
    "{entries} word(s), both directions": "{entries} Vokabel(n), beide Richtungen",
    "{words} word(s)  ·  {attempts} attempt(s)": (
        "{words} Vokabel(n)  ·  {attempts} Versuch(e)"
    ),
}

# Readable display names for app subject codes and WebUntis subject names.
# Navigation keys stay raw; only the shown label goes through this map.
_SUBJECT_NAMES = {
    "English": {
        "NT": "Networking",
        "BS": "Operating Systems/Networking",
        "CS": "Computer Systems",
        "CS_P": "Computer Systems Practice",
        "AE": "Application Development",
        "PuG": "Politics and Society",
        "Math": "Mathematics",
        "English": "English",
        "Deutsch": "German",
        "Ethik": "Ethics",
        "Computersystem": "Computer Systems",
        "Computersysteme": "Computer Systems",
        "Computersystem Praxis": "Computer Systems Practice",
        "Computersysteme Praxis": "Computer Systems Practice",
        "Betriebssysteme": "Operating Systems",
        "Betriebssysteme/Netzwerktechnik": "Operating Systems/Networking",
        "Netzwerktechnik": "Networking",
        "Politik und Gesellschaft": "Politics and Society",
        "Mathematik": "Mathematics",
        "Englisch": "English",
        "Anwendungsentwicklung": "Application Development",
    },
    "Deutsch": {
        "NT": "Netzwerktechnik",
        "BS": "Betriebssysteme/Netzwerktechnik",
        "CS": "Computersysteme",
        "CS_P": "Computersysteme Praxis",
        "AE": "Anwendungsentwicklung",
        "PuG": "Politik und Gesellschaft",
        "Math": "Mathematik",
        "English": "Englisch",
        "Deutsch": "Deutsch",
        "Ethik": "Ethik",
        "Computersystem": "Computersysteme",
        "Computer Systems": "Computersysteme",
        "Computer Systems Practice": "Computersysteme Praxis",
        "Betriebssysteme": "Betriebssysteme",
        "Operating Systems": "Betriebssysteme",
        "Betriebssysteme/Netzwerktechnik": "Betriebssysteme/Netzwerktechnik",
        "Operating Systems/Networking": "Betriebssysteme/Netzwerktechnik",
        "Networking": "Netzwerktechnik",
        "Netzwerktechnik": "Netzwerktechnik",
        "Politics and Society": "Politik und Gesellschaft",
        "Politik und Gesellschaft": "Politik und Gesellschaft",
        "Application Development": "Anwendungsentwicklung",
        "Anwendungsentwicklung": "Anwendungsentwicklung",
        "Mathematics": "Mathematik",
        "Mathematik": "Mathematik",
        "Englisch": "Englisch",
        "German": "Deutsch",
    },
}

_current = DEFAULT_LANGUAGE


def set_language(name: str) -> None:
    """Select the active UI language; unknown names fall back to English."""
    global _current
    _current = name if name in LANGUAGES else DEFAULT_LANGUAGE


def tr(text: str, **values) -> str:
    """Translate UI text, formatting `{placeholders}` when values are given."""
    translated = GERMAN.get(text, text) if _current == "Deutsch" else text
    return translated.format(**values) if values else translated


def subject_name(name: str) -> str:
    """Show a subject code or WebUntis name in the active UI language."""
    raw = str(name or "")
    names = _SUBJECT_NAMES.get(_current, {})
    if raw in names:
        return names[raw]
    from core.practice_batches import exam_subject_code

    code = exam_subject_code(raw)
    if code and code in names:
        return names[code]
    return raw


def weekday_short(index: int) -> str:
    return _WEEKDAYS[_current][index % 7]


def weekday_long(index: int) -> str:
    return _WEEKDAYS_LONG[_current][index % 7]


def month_name(number: int) -> str:
    return _MONTHS[_current][(int(number) - 1) % 12]
