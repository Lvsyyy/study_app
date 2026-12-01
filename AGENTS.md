# Study App content authoring guide

This file is the source of truth for turning notes into Study App content. It is
written for a separate content-focused chat: read it before adding a topic,
unit, statement or information section.

The app does **not** store questions. It stores true claims about a unit, and
the question engine derives every activity from those claims. If a fact should
be asked, it must exist as a statement. If it is only reference reading, it
belongs in the information bank.

## 1. The model

```
Subject
  Topic                 navigation card and information chapter
    Subtopic            practice bundle and confusion pool
      Unit              one thing the learner must be able to name
        Statement       one true claim about that unit
```

A statement has the shape:

```python
S("Der %%Router%% verbindet verschiedene Netze und leitet Pakete weiter.",
  ROLE_DEFINITION, key="Aufgabe")
```

`S` is a statement, `U` a unit, `ST` a subtopic and `T` a topic. They live in
`database/statement_spec.py`; subject content lives in `database/nt_statements.py`,
`database/nt_osi.py`, `database/bs_statements.py`, `database/statement_bank.py`
(PuG) and the other subject modules re-exported there.

The information page is separate: `database/info_bank.py` contains
`(subject, topic, heading, body)` tuples. The topic name there must match a topic
in the statement bank.

## 2. Attributes

### Unit attributes

| Attribute | Meaning | Rule |
|---|---|---|
| `name` | The answer the learner must produce | One term or concept; unique inside its subtopic; never a whole question |
| `statements` | Claims about the unit | At least two; see the rules below |
| `abbreviation` | Short form such as `OSI`, `TCP`, `MAC` | Only when the short form is genuinely used |
| `spelled_out` | Expansion shown for recall | Must be the exact expansion you want accepted |
| `accepted_spellings` | Other valid names | Use sparingly; no answer that the statement already reveals |

### Statement attributes

| Attribute | Meaning | Rule |
|---|---|---|
| `text` | The claim | One fact, at least 8 words, no question |
| `role` | What kind of claim it is | Use the role table below |
| `gap` | The term hidden behind `%%…%%` | At most 3 words, appears once, preferably the unit name |
| `sequence_position` | Position in an ordered process | Only for real sequences, 1–5, no sequence words in the text |
| `property_key` | The comparable attribute | Reuse the same key across units that share a dimension |

`property_key` is what makes comparison tables possible. Two units need at
least two shared keys before the engine can compare them. Typical keys:

- `Schicht` — layer number
- `Englisch` — English name
- `Aufgabe` — what it does
- `Beispiel` — concrete example
- `Aufbau` — structure
- `Vorteil` / `Nachteil` — pros and cons
- `Frage` — the question the concept answers
- `Eigenschaft` — a distinguishing property

Do not put a key on every statement. A key means “this is the same dimension as
the same key on another unit”. If two statements are not comparable, leave the
key off.

## 3. Roles

| Role | Use it for | Askable? |
|---|---|---|
| `ROLE_DEFINITION` | What the unit is | Yes, definition questions and gaps |
| `ROLE_TASK` | What the unit does | Yes, task questions and mark-all |
| `ROLE_MERKMAL` | A characteristic or feature | Yes, as a task claim |
| `ROLE_PLAIN` | A neutral true fact | Yes, as a task claim |
| `ROLE_EXAMPLE` | A concrete instance | Only if it has a gap; not used as a normal option |
| `ROLE_ADVANTAGE` | A benefit | Not used for normal selection |
| `ROLE_DISADVANTAGE` | A drawback | Not used for normal selection |
| `ROLE_JUSTIFICATION` | Why something is true | Never asked; support text only |

Rules of thumb:

- Give every unit **one clear definition**.
- Give it **at least two task claims** (`ROLE_TASK`, `ROLE_MERKMAL` or
  `ROLE_PLAIN`) that do **not** contain the unit’s own name. Those are what
  single-best and mark-all questions use.
- Use `ROLE_JUSTIFICATION` for background reasoning, not for facts the learner
  must recall.
- Examples are useful in the information bank and as readable support, but they
  do not automatically become “which term is this?” questions.

## 4. When to create a topic, subtopic or unit

### Create a new topic only when

- it is a named curriculum area that deserves its own subject-menu card and
  information chapter, **and**
- it has enough material to stand alone: normally **3+ units and 6+ statements**.

Examples from this repository:

- **OSI-Modell** became a topic because it has 17 units, several distinct
  subtopics (layers, layer 8, purpose/header, addresses/protocols) and a large
  reference chapter.
- PuG labour law did **not** become a new topic. It used the existing
  `Arbeitsvertrag` and `Arbeitszeitgesetz` topics and added subtopics and units.

### Do not create a new topic when

- the material is one question, one definition or a handful of facts;
- an existing topic already covers the same exam area;
- the only reason is a heading in your notes;
- the new topic would duplicate an existing unit or pool.

In those cases, add a subtopic to the closest topic, or add a unit to an existing
subtopic.

A topic is not an exam batch. Whether a topic is exam-relevant is controlled
separately in `core/practice_batches.py`; adding a topic never makes it part of
an exam, and adding an exam marker to an information section is always wrong.

### Create a new subtopic when

- it is a coherent bundle of **3+ units** that learners confuse with each other;
- it should be one practice button and one information section;
- it has its own pool or needs to be tested separately.

A one-unit subtopic is allowed only for a genuinely separate item, such as the
unofficial “Schicht 8”. Do not split a topic into one-unit subtopics just to
mirror every worksheet line.

### Do not create a new subtopic when

- the units belong in an existing confusion bundle;
- the subtopic would contain unrelated units;
- it would duplicate a topic’s existing pool and create ambiguous options.

### Create a unit when

- there is one thing the learner can name: `Router`, `MAC-Adresse`,
  `Transportschicht`, `Header`;
- it has at least two true, distinct claims.

Do not make a unit out of a whole sentence, a question, a table row or a
property. “Switch auf Schicht 2” is a statement about `Switch`, not a unit.

## 5. Statement rules

Every statement must:

1. Be a **claim**, never a question. Write `Der Router arbeitet auf Schicht 3.`,
   not `Auf welcher Schicht arbeitet der Router?`.
2. Contain **at least 8 words**.
3. Contain **one fact**. If it needs “und außerdem”, split it.
4. Be true for the unit and not accidentally true for a neighbouring unit.
5. Avoid naming the unit in task claims that will be used as answer options.
   The engine hides revealing statements, but clean writing produces better
   questions.
6. Use a gap only when the gap is the thing being recalled. A gap must be at
   most 3 words and appear exactly once.
7. Not repeat the unit name outside the gap when the statement has a gap. A
   second mention gives the answer away and is rejected by validation.
8. Not contain sequence words such as `zuerst`, `danach`, `anschließend`,
   `erste`, `zweite` when `sequence_position` is used.
9. Not duplicate another statement in the same unit, and not duplicate another
   unit’s statement inside the same subtopic pool.

Good:

```python
S("Die %%Transportschicht%% sorgt für die zuverlässige und geordnete Übertragung der Daten.",
  ROLE_DEFINITION)
S("Sie erkennt verlorene Pakete und fordert sie erneut an.",
  ROLE_TASK, key="Aufgabe")
```

Bad:

```python
# Question, not a claim
S("Welche Aufgabe hat die Transportschicht?", ROLE_TASK)

# Too short and repeated name with a gap
S("Die %%Transportschicht%% ist die Transportschicht.", ROLE_DEFINITION)

# Two facts in one statement
S("Sie erkennt Fehler und komprimiert Daten und verschlüsselt sie.", ROLE_TASK)
```

## 6. Gaps and typed recall

A gap is written with `%%markers%%`:

```python
S("Die %%Sicherungsschicht%% gruppiert den Bitstrom in logische Einheiten.",
  ROLE_DEFINITION)
```

Rules:

- The gap should usually be the unit name.
- The sentence must remain understandable when the gap is blanked.
- Do not gap a word that is not answerable from the sentence.
- Use a gap on only some statements, not all of them; otherwise every round
  becomes the same fill-in-the-blank exercise.
- Abbreviation pairs produce their own recall question:
  `abbreviation="OSI", spelled_out="Open Systems Interconnection"`.

## 7. Sequences and ordering

Use `position=1..5` only for a real process with 3–5 steps:

```python
S("Der Netzwerkverkehr wird als Folge aufeinander aufbauender Schichten dargestellt.",
  ROLE_TASK, position=1)
```

Rules:

- Each step is one action or state.
- Do not encode the position in the text.
- Do not use a sequence for a list that has no natural order.
- The positions must run continuously from 1 to the number of steps.
- Three to five steps; fewer or more will not produce an ordering item.

## 8. Property keys and comparison

Give two or more units the same property key when you want a comparison table:

```python
# Anwendungsschicht
S("Diese Schicht trägt die Nummer 7 im OSI-Modell.", ROLE_MERKMAL, key="Schicht")
S("Im Englischen wird diese Schicht Application Layer genannt.", ROLE_MERKMAL, key="Englisch")

# Darstellungsschicht
S("Diese Schicht trägt die Nummer 6 im OSI-Modell.", ROLE_MERKMAL, key="Schicht")
S("Im Englischen wird diese Schicht Presentation Layer genannt.", ROLE_MERKMAL, key="Englisch")
```

Rules:

- Two shared keys enable a comparison.
- More than four units in a group may be split into smaller comparisons.
- Keys are labels for the learner’s mental table; use stable German names.
- Do not reuse a key for unrelated content just to force a table.

## 9. Information bank rules

Add reference material to `INFO_BANK` in `database/info_bank.py`:

```python
("NT", "OSI-Modell", "Die sieben Schichten", _bullets((
    "7 · Anwendung (Application): ...",
    "6 · Darstellung (Presentation): ...",
))),
```

Rules:

- The `topic` must exactly match a topic that exists in the statement bank.
  Otherwise `seed_infos` silently skips the entry.
- Use `_bullets(...)` for lists and `_block("Heading", (...))` for mixed text.
- Bullet lines start with `•` after `_bullets`; a line `term = value` is rendered
  as a definition row, so use a colon when you want a bullet instead.
- A short line ending in `:` is rendered as an eyebrow label.
- Blank lines create gaps.
- Information headings may be questions (`Warum ist …?`); statements must not
  be questions. The information view is reference reading, not a question bank.
- Information may be longer and more explanatory than statements, but it must
  not contradict the statements.
- Information does not create questions. If a fact should be asked, add a
  statement as well.
- Do not set exam markers manually. They are computed from
  `core/practice_batches.py`.

Important: `seed_infos` inserts only **missing headings**. If you edit the body
of an existing heading, the real database may keep the old text. Test with an
in-memory database, and for an existing installed database update that row
deliberately (or add a new heading). The statement seed, by contrast, updates
existing statements.

## 10. Translation rules

German is the canonical content language.

### Translate into German

- Explanations, definitions, task claims and information prose.
- English source notes: rewrite the fact as a German statement, not as an
  English sentence plus a translation.
- Layer names when a German name is established:
  `Application` → `Anwendungsschicht`, `Presentation` → `Darstellungsschicht`.

### Do not translate

- Protocol and product names: `TCP`, `HTTP`, `SMTP`, `IPv4`, `Ethernet`,
  `RPC`, `TLS`.
- File paths, commands, code identifiers and shell output.
- Established technical terms where the English word is the exam term
  (`Router`, `Switch`, `Header`, `Payload`).
- Proper names of standards and expansions used in `spelled_out`.

For OSI layers, keep both: the unit is German, and the English name is a
statement with `key="Englisch"`. That makes “Application Layer” answerable
without creating a second English unit.

Examples:

| Source | In the bank |
|---|---|
| `The application layer provides HTTP and SMTP.` | `Die Anwendungsschicht stellt Protokolle wie HTTP und SMTP bereit.` |
| `Application` | Unit `Anwendungsschicht`, plus `Im Englischen … Application Layer` |
| `Router` | Keep `Router`; do not invent `Wegewähler` |
| `Open-System-Interconnection` | `Open Systems Interconnection` as the standard expansion |
| `Please do not throw salami pizza away` | Keep the mnemonic, explain its German purpose around it |

UI strings are different: translate those in `core/i18n.py`. Do not put UI
translations into the content bank, and do not duplicate every unit in English.

## 11. What produces which question

The engine in `core/question_engine.py` builds these formats automatically:

| Format | Needs |
|---|---|
| Typed recall | A gap, or an `abbreviation` + `spelled_out` pair |
| Single best | A definition or task claim, plus at least 3 other askable units in the pool |
| Mark all | At least 2 non-revealing task claims for the unit, plus decoys |
| Odd one out | Real task claims from the pool |
| Ordering | 3–5 statements with `sequence_position` |
| Comparison | Two units sharing at least 2 `property_key`s |
| Matching | At least 3 units in the topic with clean definition/task text |
| Contrast | Existing confusion data from the learner’s attempts |

If a format is missing, check in this order:

1. Are there enough units in the pool?
2. Does the unit have two task claims that do not name it?
3. Is the statement hidden by a name leak?
4. Are the statements duplicates?
5. Does the sequence have 3–5 positions and no sequence words?
6. Do two units really share two property keys?

## 12. Pools

A unit’s pool is resolved as:

```text
subtopic.pool -> topic.pool -> subject.pool -> subtopic id
```

- Units in the same pool can appear as each other’s wrong options.
- A topic-level pool groups the whole topic with other topics using that number.
- A subtopic-level pool isolates that subtopic.
- A new self-contained topic can use a new pool number (OSI uses `3` so layer
  questions do not draw unrelated NT devices as options).
- Whole-subject practice still mixes all selected pools, so a new pool does not
  hide the topic from NT mixed practice.

Duplicate unit names and duplicate statement texts are only checked inside one
subtopic’s unit list. Do not rely on that: avoid duplicate names anywhere in the
same pool, because they make options ambiguous.

## 13. Workflow

1. Read the existing bank around the destination. Reuse an existing topic and
   subtopic whenever possible.
2. Add the units and statements with `S`, `U`, `ST` and `T`.
3. Add matching information sections with the exact same subject and topic names.
4. Validate:

```bash
python3 -m compileall -q core database ui tools
python3 -c "from database.statement_seed import validate_bank; validate_bank()"
```

5. Build a real round in an in-memory database and inspect it:

```python
import random
from database.database import Database
from database.statement_repository import StatementRepository
from core.question_engine import build_round

db = Database(":memory:")
repo = StatementRepository(db)
targets, pool = repo.practice_set("NT", topic="OSI-Modell")
activities = build_round(targets, pool, rng=random.Random(1))
print(len(activities), {a.kind for a in activities})
for activity in activities[:10]:
    print(activity.kind, activity.prompt, activity.body)
db.close()
```

6. Export the site data and check the information view:

```bash
python3 tools/export_site_data.py
node --check site/assets/app.js
```

7. Render the Information page offscreen (or open the local site) and confirm the
   new topic and headings appear.
8. Commit and push according to the standing project rule.

## 14. Review checklist

Before committing:

- [ ] Every statement is a claim, not a question.
- [ ] Every statement has at least 8 words.
- [ ] Gap text is at most 3 words and appears once.
- [ ] A gapped statement does not name its unit twice.
- [ ] Each unit has a definition and at least two task claims.
- [ ] Unit names are unique in the pool.
- [ ] The topic is justified; it is not a one-question topic.
- [ ] The subtopic is a real confusion bundle, not a worksheet heading.
- [ ] Property keys are consistent across comparable units.
- [ ] Sequences have 3–5 positions and no sequence words.
- [ ] German content is German; protocol names and technical terms are kept.
- [ ] Information entries use an existing topic name.
- [ ] The statement and information versions of a fact agree.
- [ ] Exam relevance was not hard-coded.
- [ ] Validation, round building and site export pass.

## 15. Quick decision tree

```text
Is this one fact or one question?
  -> Add one statement to an existing unit. Do not create a topic.

Is this a new named exam area with 3+ units and 6+ statements?
  -> Create a topic, then subtopics, then units.

Does an existing topic cover it and it is a bundle of 3+ confusable units?
  -> Add a subtopic to that topic.

Does an existing subtopic cover it?
  -> Add a unit there.

Is it only prose for reading?
  -> Add an information section, not a statement.
```

When in doubt, prefer the smaller change: add a statement to an existing unit
before adding a unit, add a unit before adding a subtopic, and add a subtopic
before adding a topic.
