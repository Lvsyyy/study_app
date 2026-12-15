"use strict";

/* The Information page of Study App as a static document.
 *
 * The body parser mirrors ui/info_page.py: blank lines become gaps, "•" lines
 * bullets, "term = value" pairs, numbered or sequence-marked lines steps,
 * short "Heading:" lines eyebrows, everything else a paragraph. Routing uses
 * the hash so any section can be linked and reloaded. */

const OFFSET = 76;
const RAIL_KEY = "studyapp.info.railCollapsed";
const NOTES_KEY = "studyapp.vocab.notes";
const BULLET = /^[•\-*]\s+/;
const NUMBERED = /^\d+[.)]\s+/;
const DEFINITION = /^(.{2,48}?)\s=\s(.+)$/;
const SEQUENCE =
  /(?<![\w-])(zuerst|zunächst|anschließend|danach|schließlich|zum schluss|als nächstes|erste|zweite|dritte|vierte|fünfte)(?![\w-])/i;
const MARKS_KEY = "studyapp.marks.v1";
const MARKS_BLOCK = "p.row-text, .def .term, .def .value";
const MARK_GROUPS = {
  w: { label: "Wichtig", color: "#f38ba8" },
  f: { label: "Frage", color: "#f9e2af" },
  m: { label: "Merken", color: "#a6e3a1" },
};

const ui = {
  toc: document.getElementById("toc"),
  document: document.getElementById("document"),
  crumbs: document.getElementById("crumbs"),
  counter: document.getElementById("counter"),
  progress: document.getElementById("progressFill"),
  strip: document.getElementById("railStrip"),
  scrim: document.getElementById("scrim"),
  mobileToggle: document.getElementById("mobileToggle"),
  collapseRail: document.getElementById("collapseRail"),
  docActions: document.getElementById("docActions"),
  tutorPrompt: document.getElementById("tutorPrompt"),
  examPrompt: document.getElementById("examPrompt"),
};

const state = {
  subjects: [],
  prompts: {},
  subjectByName: new Map(),
  routeKey: null,
  spy: [],
  activeIndex: -1,
  currentTopic: null,
  activeLink: null,
  crumbLeaf: null,
  links: new Map(),
  subjectNodes: new Map(),
  topicNodes: new Map(),
  positions: new Map(),
  stripButtons: [],
  navPrev: null,
  navNext: null,
  collapsed: false,
  topicRoutes: [],
  sectionTops: [],
};

// -- small helpers ----------------------------------------------------------

function el(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined) node.textContent = text;
  return node;
}

function pad(number) {
  return String(number).padStart(2, "0");
}

function sectionCount(count) {
  return `${count} ${count === 1 ? "section" : "sections"}`;
}

function routeHref(parts) {
  return "#/" + parts.map(encodeURIComponent).join("/");
}

function keyOf(subject, topic, heading) {
  return [subject, topic, heading].join("\u0000");
}

function parseRoute() {
  const raw = window.location.hash.replace(/^#\/?/, "");
  if (!raw) return [];
  return raw.split("/").map((part) => {
    try {
      return decodeURIComponent(part);
    } catch {
      return part;
    }
  });
}

function isMobile() {
  return window.matchMedia("(max-width: 900px)").matches;
}

// -- rail -------------------------------------------------------------------

function badge(text) {
  return el("span", "toc-count", text);
}

function buildToc() {
  ui.toc.replaceChildren();

  const all = el("button", "toc-row toc-all");
  all.type = "button";
  all.append(el("span", "toc-label", "All topics"));
  all.append(badge(String(state.subjects.reduce((n, s) => n + s.topics.length, 0))));
  all.addEventListener("click", () => goTo(["all"]));
  ui.toc.append(all);

  for (const subject of state.subjects) {
    const block = el("div", "toc-subject");
    const button = el("button", "toc-row toc-subject-btn");
    button.type = "button";
    button.setAttribute("aria-expanded", "false");

    const chevron = el("span", "chev", subject.topics.length ? "▸" : "");
    button.append(chevron, el("span", "toc-label", subject.name));
    if (subject.sections) button.append(badge(String(subject.sections)));

    const topics = el("div", "toc-topics");
    topics.hidden = true;
    const node = { button, panel: topics, chevron, open: false };
    state.subjectNodes.set(subject.name, node);

    button.addEventListener("click", () => {
      if (!subject.topics.length) {
        goTo([subject.name]);
        return;
      }
      setSubjectOpen(subject.name, !node.open);
    });

    for (const topic of subject.topics) {
      const topicBlock = el("div", "toc-topic");
      const topicButton = el("button", "toc-row toc-topic-btn");
      topicButton.type = "button";
      topicButton.setAttribute("aria-expanded", "false");
      topicButton.append(
        el("span", "chev", "▸"),
        el("span", "toc-label", topic.name),
        badge(String(topic.sections.length)),
      );

      const sections = el("div", "toc-sections");
      sections.hidden = true;
      const topicNode = {
        button: topicButton,
        panel: sections,
        chevron: topicButton.firstChild,
        open: false,
        subject: subject.name,
        topic: topic.name,
      };
      state.topicNodes.set(keyOf(subject.name, topic.name, ""), topicNode);

      topicButton.addEventListener("click", () => {
        goTo([subject.name, topic.name]);
        setTopicOpen(subject.name, topic.name, true, false);
      });

      for (const section of topic.sections) {
        const link = el("a", "toc-section", section.heading);
        link.href = routeHref([subject.name, topic.name, section.heading]);
        link.dataset.key = keyOf(subject.name, topic.name, section.heading);
        if (section.exam) {
          link.classList.add("exam");
          link.title = "Exam relevant";
        }
        link.addEventListener("click", (event) => {
          event.preventDefault();
          goTo([subject.name, topic.name, section.heading]);
        });
        state.links.set(link.dataset.key, link);
        sections.append(link);
      }

      topicBlock.append(topicButton, sections);
      topics.append(topicBlock);
    }

    block.append(button, topics);
    ui.toc.append(block);
  }
}

function setOpen(node, open) {
  if (!node) return;
  node.open = open;
  node.panel.hidden = !open;
  node.button.setAttribute("aria-expanded", String(open));
  node.chevron.textContent = open ? "▾" : "▸";
}

function setSubjectOpen(name, open) {
  setOpen(state.subjectNodes.get(name), open);
}

function setTopicOpen(subject, topic, open, navigate = false) {
  const node = state.topicNodes.get(keyOf(subject, topic, ""));
  if (!node) return;
  if (navigate) goTo([subject, topic]);
  setOpen(node, open);
  if (open) setSubjectOpen(subject, true);
}

function revealInToc(link) {
  const box = ui.toc.getBoundingClientRect();
  const rect = link.getBoundingClientRect();
  if (rect.top < box.top + 8) {
    ui.toc.scrollTop += rect.top - box.top - 8;
  } else if (rect.bottom > box.bottom - 8) {
    ui.toc.scrollTop += rect.bottom - box.bottom + 8;
  }
}

function buildStrip() {
  ui.strip.replaceChildren();
  state.stripButtons = [];

  const expand = el("button", "rail-toggle strip-expand", "›");
  expand.type = "button";
  expand.title = "Expand contents";
  expand.setAttribute("aria-label", "Expand contents");
  expand.addEventListener("click", () => setCollapsed(false));
  ui.strip.append(expand);

  const entries = state.spy.length
    ? state.spy.map((entry, index) => ({
        label: entry.heading,
        jump: () => scrollToIndex(index),
      }))
    : state.subjects
        .filter((subject) => subject.topics.length)
        .map((subject) => ({
          label: subject.name,
          jump: () =>
            goTo([subject.name, subject.topics[0].name]),
        }));

  for (const [index, entry] of entries.entries()) {
    const button = el("button", "strip-item", pad(index + 1));
    button.type = "button";
    button.title = entry.label;
    button.setAttribute("aria-label", entry.label);
    button.addEventListener("click", entry.jump);
    ui.strip.append(button);
    state.stripButtons.push(button);
  }
  markStrip();
}

function markStrip() {
  const active = state.spy.length ? state.activeIndex : -1;
  state.stripButtons.forEach((button, index) => {
    button.classList.toggle("active", index === active);
    if (index === active && state.collapsed) {
      button.scrollIntoView({ block: "nearest" });
    }
  });
}

function setCollapsed(collapsed) {
  state.collapsed = collapsed;
  document.body.classList.toggle("rail-collapsed", collapsed);
  try {
    localStorage.setItem(RAIL_KEY, collapsed ? "1" : "0");
  } catch {
    /* Storage can be unavailable; collapsing still works for this visit. */
  }
  buildStrip();
  cacheLayout();
  // The rail width animates, so measure again after it settles.
  setTimeout(cacheLayout, 220);
}

function setNav(open) {
  document.body.classList.toggle("nav-open", open);
  ui.mobileToggle.setAttribute("aria-expanded", String(open));
  ui.mobileToggle.setAttribute("aria-label", open ? "Close contents" : "Open contents");
}

function closeNav() {
  if (document.body.classList.contains("nav-open")) setNav(false);
}

// -- document rendering -----------------------------------------------------

function definitionRow(term, value) {
  const row = el("div", "def");
  row.append(el("span", "term", term), el("span", "value", value));
  return row;
}

function bulletRow(text) {
  const row = el("div", "bullet");
  row.append(el("span", "dot", "•"), el("p", "row-text", text));
  return row;
}

function stepRow(number, text) {
  const row = el("div", "step");
  row.append(el("span", "step-no", String(number)), el("p", "row-text", text));
  return row;
}

function labelRow(text) {
  return el("p", "label", text);
}

function bodyNodes(text) {
  const fragment = document.createDocumentFragment();
  let step = 0;

  for (const raw of (text || "").split(/\r?\n/)) {
    const line = raw.trim();
    if (!line) {
      step = 0;
      fragment.append(el("div", "gap"));
      continue;
    }

    const bullet = BULLET.test(line);
    const content = bullet ? line.replace(BULLET, "") : line;
    const definition = DEFINITION.exec(content);
    if (definition) {
      step = 0;
      fragment.append(
        definitionRow(definition[1].trim(), definition[2].trim()),
      );
      continue;
    }
    if (bullet) {
      step = 0;
      fragment.append(bulletRow(content));
      continue;
    }
    if (NUMBERED.test(line) || SEQUENCE.test(line)) {
      step += 1;
      fragment.append(stepRow(step, line.replace(NUMBERED, "")));
      continue;
    }
    if (line.endsWith(":") && line.split(/\s+/).length <= 5) {
      step = 0;
      fragment.append(labelRow(line.slice(0, -1)));
      continue;
    }
    step = 0;
    fragment.append(el("p", "row-text", line));
  }

  return fragment;
}

// -- word list ---------------------------------------------------------------
// A word-list section arrives as pairs, so the site shows a table with a notes
// column instead of the bullet list the app renders. The two hide buttons are
// exclusive: blanking one side always shows the other.

function notesRead() {
  try {
    return JSON.parse(localStorage.getItem(NOTES_KEY) || "{}");
  } catch {
    return {};
  }
}

function notesWrite(key, value) {
  const store = notesRead();
  if (value) store[key] = value;
  else delete store[key];
  try {
    localStorage.setItem(NOTES_KEY, JSON.stringify(store));
  } catch {
    /* Storage can be full or blocked; the note still shows for this visit. */
  }
}

function noteKey(subject, topic, heading, english) {
  return [subject, topic, heading, english].join("|");
}

function vocabCell(text, className) {
  const cell = el("td", className);
  cell.append(el("span", "cell-text", text));
  return cell;
}

function vocabTable(subject, topic, section) {
  const store = notesRead();
  const table = el("table", "vocab-table");

  const headRow = el("tr");
  for (const [label, width] of [["English", 38], ["German", 42], ["Notes", 20]]) {
    const cell = el("th", null, label);
    cell.style.width = width + "%";
    headRow.append(cell);
  }
  const head = el("thead");
  head.append(headRow);
  table.append(head);

  const body = el("tbody");
  for (const word of section.vocab) {
    const row = el("tr");
    row.append(
      vocabCell(word.english, "cell-en"),
      vocabCell(word.german, "cell-de"),
    );
    const note = el("td", "vocab-note");
    note.contentEditable = "true";
    note.spellcheck = false;
    note.setAttribute("aria-label", "Note for " + word.english);
    const key = noteKey(subject, topic, section.heading, word.english);
    note.textContent = store[key] || "";
    note.addEventListener("input", () => notesWrite(key, note.textContent));
    note.addEventListener("blur", cacheLayout);
    row.append(note);
    body.append(row);
  }
  table.append(body);

  const hideEn = el("button", "vocab-btn", "Hide English");
  const hideDe = el("button", "vocab-btn", "Hide German");
  hideEn.type = "button";
  hideDe.type = "button";

  const apply = (mode) => {
    table.classList.toggle("hide-en", mode === "en");
    table.classList.toggle("hide-de", mode === "de");
    for (const [button, active] of [
      [hideEn, mode === "en"],
      [hideDe, mode === "de"],
    ]) {
      button.classList.toggle("active", active);
      button.setAttribute("aria-pressed", String(active));
    }
  };

  hideEn.addEventListener("click", () =>
    apply(table.classList.contains("hide-en") ? "" : "en"),
  );
  hideDe.addEventListener("click", () =>
    apply(table.classList.contains("hide-de") ? "" : "de"),
  );

  const tools = el("div", "vocab-tools");
  tools.append(hideEn, hideDe);
  const scroller = el("div", "vocab-scroll");
  scroller.append(table);
  const wrap = el("div", "vocab");
  wrap.append(tools, scroller);
  return wrap;
}

// -- marks ------------------------------------------------------------------
// A mark is a colored piece of a text block with an optional note. Blocks are
// identified by subject, topic, heading and their position in the section, so
// a mark survives a reload and shows on both the topic and the All topics page.

let markData = loadMarks();
let markPending = null;
let markBar = null;
let markBubble = null;
let markSpans = new Map();
let markHosts = new Map();

function loadMarks() {
  try {
    const value = JSON.parse(localStorage.getItem(MARKS_KEY) || "[]");
    return Array.isArray(value) ? value : [];
  } catch {
    return [];
  }
}

function saveMarks() {
  try {
    localStorage.setItem(MARKS_KEY, JSON.stringify(markData));
  } catch {
    /* Storage can be blocked; the mark still shows for this visit. */
  }
}

function markGroup(id) {
  return MARK_GROUPS[id] || MARK_GROUPS.w;
}

function markUid() {
  return Math.random().toString(36).slice(2, 9);
}

function clamp(value, min, max) {
  return Math.max(min, Math.min(max, value));
}

function createMarkUI() {
  if (markBar) return;

  markBar = el("div", "mark-bar");
  markBar.hidden = true;
  markBar.setAttribute("role", "toolbar");
  markBar.setAttribute("aria-label", "Mark color");
  markBar.addEventListener("mousedown", (event) => event.preventDefault());
  for (const [id, group] of Object.entries(MARK_GROUPS)) {
    const button = el("button", "mark-dot");
    button.type = "button";
    button.style.setProperty("--c", group.color);
    button.title = group.label;
    button.setAttribute("aria-label", group.label);
    button.addEventListener("click", () => applyMarkGroup(id));
    markBar.append(button);
  }

  markBubble = el("div", "mark-bubble");
  markBubble.hidden = true;
  markBubble.setAttribute("role", "dialog");
  markBubble.setAttribute("aria-label", "Marked text");

  document.body.append(markBar, markBubble);
  wireMarkEvents();
}

function wireMarkEvents() {
  document.addEventListener("mouseup", () => setTimeout(pickMarkSelection, 10));
  document.addEventListener("selectionchange", () => {
    if (!markBar || markBar.hidden) return;
    const selection = window.getSelection();
    if (!selection || selection.isCollapsed) hideMarkBar();
  });
  document.addEventListener("mousedown", (event) => {
    const target = event.target;
    if (markBar && !markBar.hidden && !markBar.contains(target)) hideMarkBar();
    if (!markBubble || markBubble.hidden) return;
    if (markBubble.contains(target)) return;
    if (target.closest(".mark")) return;
    closeMarkBubble();
  });
}

function renderMarks() {
  markSpans = new Map();
  markHosts = new Map();
  const blocks = [];

  for (const section of ui.document.querySelectorAll("section.section")) {
    const base = [
      section.dataset.subject,
      section.dataset.topic,
      section.dataset.heading,
    ].join("\u0000");
    section.querySelectorAll(MARKS_BLOCK).forEach((block, index) => {
      block.dataset.markKey = base + "\u0000" + index;
      block.dataset.markText = block.textContent;
      blocks.push(block);
    });
  }

  const byKey = new Map();
  for (const mark of markData) {
    if (!byKey.has(mark.block)) byKey.set(mark.block, []);
    byKey.get(mark.block).push(mark);
  }

  for (const block of blocks) {
    const list = byKey.get(block.dataset.markKey);
    if (list && list.length) {
      block.textContent = block.dataset.markText;
      paintMarks(block, list);
    } else if (block.querySelector(".mark")) {
      // A deleted mark leaves its span behind; only those blocks need a reset.
      block.textContent = block.dataset.markText;
    }
  }

  renderMarkNotes();
}

function paintMarks(block, list) {
  const text = block.dataset.markText;
  const nodes = [];
  let position = 0;

  for (const mark of list.slice().sort((a, b) => a.start - b.start)) {
    let start = clamp(mark.start, 0, text.length);
    let end = clamp(mark.end, 0, text.length);
    if (end <= start || text.slice(start, end) !== mark.text) {
      const found = mark.text ? text.indexOf(mark.text) : -1;
      if (found < 0) continue;
      start = found;
      end = found + mark.text.length;
    }
    if (start < position) continue;
    if (start > position) {
      nodes.push(document.createTextNode(text.slice(position, start)));
    }
    const span = el("span", "mark", text.slice(start, end));
    span.style.setProperty("--c", markGroup(mark.group).color);
    span.dataset.markId = mark.id;
    span.setAttribute("role", "button");
    span.tabIndex = 0;
    span.addEventListener("click", () => openMarkBubble(mark.id));
    span.addEventListener("keydown", (event) => {
      if (event.key === "Enter" || event.key === " ") {
        event.preventDefault();
        openMarkBubble(mark.id);
      }
    });
    nodes.push(span);
    markSpans.set(mark.id, span);
    markHosts.set(mark.id, block.closest(".bullet, .step, .def") || block);
    position = end;
  }

  if (position < text.length) {
    nodes.push(document.createTextNode(text.slice(position)));
  }
  block.replaceChildren(...nodes);
}

function renderMarkNotes() {
  ui.document.querySelectorAll(".mark-note").forEach((node) => node.remove());
  const placed = new Map();

  for (const mark of markData) {
    const note = (mark.note || "").trim();
    if (!note) continue;
    const host = markHosts.get(mark.id);
    if (!host) continue;
    const line = el("div", "mark-note");
    line.style.setProperty("--c", markGroup(mark.group).color);
    line.append(el("span", "nb", "•"), el("span", "nb-text", note));
    const previous = placed.get(host);
    if (previous) previous.after(line);
    else host.after(line);
    placed.set(host, line);
  }
}

function refreshMarkStyle(id) {
  const mark = markData.find((item) => item.id === id);
  const span = markSpans.get(id);
  if (!mark || !span) return;
  span.style.setProperty("--c", markGroup(mark.group).color);
  renderMarkNotes();
}

function markOffsetIn(block, node, offset) {
  const walker = document.createTreeWalker(block, NodeFilter.SHOW_TEXT);
  let total = 0;
  while (walker.nextNode()) {
    if (walker.currentNode === node) return total + offset;
    total += walker.currentNode.textContent.length;
  }
  return node === block ? offset : null;
}

function markSegments(range) {
  const out = [];
  for (const block of ui.document.querySelectorAll("[data-mark-key]")) {
    if (!range.intersectsNode(block)) continue;
    const length = block.dataset.markText.length;
    let start = 0;
    let end = length;
    if (block.contains(range.startContainer)) {
      start = markOffsetIn(block, range.startContainer, range.startOffset);
    }
    if (block.contains(range.endContainer)) {
      end = markOffsetIn(block, range.endContainer, range.endOffset);
    }
    if (start === null || end === null || end <= start) continue;
    const text = block.dataset.markText.slice(start, end);
    if (!text.trim()) continue;
    out.push({ block: block.dataset.markKey, start, end, text });
  }
  return out;
}

function pickMarkSelection() {
  if (!markBar) return;
  const selection = window.getSelection();
  if (!selection || selection.isCollapsed || !selection.rangeCount) {
    hideMarkBar();
    return;
  }
  const range = selection.getRangeAt(0);
  if (!ui.document.contains(range.commonAncestorContainer)) {
    hideMarkBar();
    return;
  }
  const found = markSegments(range);
  if (!found.length) {
    hideMarkBar();
    return;
  }

  markPending = found;
  markBar.hidden = false;
  const rect = range.getBoundingClientRect();
  const width = markBar.offsetWidth || 90;
  const height = markBar.offsetHeight || 26;
  markBar.style.left = clamp(
    rect.left + rect.width / 2 - width / 2,
    8,
    window.innerWidth - width - 8,
  ) + "px";
  markBar.style.top = Math.max(8, rect.top - height - 8) + "px";
}

function hideMarkBar() {
  if (!markBar) return;
  markBar.hidden = true;
  markPending = null;
}

function addMarkSegment(segment, group, note, id) {
  const keep = [];
  for (const mark of markData) {
    if (mark.block !== segment.block) {
      keep.push(mark);
      continue;
    }
    const overlaps = mark.end > segment.start && mark.start < segment.end;
    if (!overlaps) {
      keep.push(mark);
      continue;
    }
    if (mark.start < segment.start) {
      keep.push({
        ...mark,
        end: segment.start,
        text: mark.text.slice(0, segment.start - mark.start),
      });
    }
    if (mark.end > segment.end) {
      keep.push({
        ...mark,
        id: markUid(),
        start: segment.end,
        text: mark.text.slice(segment.end - mark.start),
        note: "",
      });
    }
  }
  keep.push({
    id,
    block: segment.block,
    start: segment.start,
    end: segment.end,
    text: segment.text,
    group,
    note,
  });
  markData = keep;
}

function applyMarkGroup(group) {
  if (!markPending || !markPending.length) return;
  const first = markUid();
  markPending.forEach((segment, index) => {
    addMarkSegment(segment, group, "", index === 0 ? first : markUid());
  });
  window.getSelection()?.removeAllRanges();
  hideMarkBar();
  saveMarks();
  renderMarks();
  openMarkBubble(first);
}

function closeMarkBubble() {
  if (markBubble) markBubble.hidden = true;
}

function openMarkBubble(id) {
  if (!markBubble) return;
  const mark = markData.find((item) => item.id === id);
  const span = markSpans.get(id);
  if (!mark || !span) return;
  const rect = span.getBoundingClientRect();

  markBubble.replaceChildren();
  markBubble.append(
    el("div", "mark-quote", "„" + (mark.text || "").trim() + "“"),
  );

  const dots = el("div", "mark-dots");
  for (const [groupId, group] of Object.entries(MARK_GROUPS)) {
    const button = el("button", "mark-dot" + (groupId === mark.group ? " on" : ""));
    button.type = "button";
    button.style.setProperty("--c", group.color);
    button.title = group.label;
    button.setAttribute("aria-label", group.label);
    button.addEventListener("click", () => {
      mark.group = groupId;
      saveMarks();
      refreshMarkStyle(mark.id);
      openMarkBubble(mark.id);
    });
    dots.append(button);
  }
  dots.append(el("span", "mark-label", markGroup(mark.group).label));

  const area = el("textarea");
  area.rows = 3;
  area.placeholder = "Note for this mark…";
  area.value = mark.note || "";

  const row = el("div", "mark-row");
  const save = el("button", "primary", "Save");
  save.type = "button";
  save.addEventListener("click", () => {
    mark.note = area.value.trim();
    saveMarks();
    closeMarkBubble();
    renderMarkNotes();
    cacheLayout();
  });
  const remove = el("button", null, "Delete mark");
  remove.type = "button";
  remove.addEventListener("click", () => {
    markData = markData.filter((item) => item.id !== mark.id);
    saveMarks();
    closeMarkBubble();
    renderMarks();
    cacheLayout();
  });
  const close = el("button", null, "Close");
  close.type = "button";
  close.addEventListener("click", closeMarkBubble);
  row.append(save, remove, close);

  markBubble.append(dots, area, row);
  markBubble.hidden = false;

  const width = markBubble.offsetWidth || 300;
  const height = markBubble.offsetHeight || 180;
  markBubble.style.left = clamp(
    rect.left,
    8,
    window.innerWidth - width - 8,
  ) + "px";
  const below = rect.bottom + 8;
  markBubble.style.top =
    (below + height <= window.innerHeight
      ? below
      : Math.max(8, rect.top - height - 8)) + "px";
  area.focus();
}

function sectionBlock(subject, topic, number, section) {
  const block = el("section", "section");
  block.id = `sec-${number}`;
  block.dataset.subject = subject;
  block.dataset.topic = topic;
  block.dataset.heading = section.heading;
  if (section.exam) block.classList.add("is-exam");

  const gutter = el("div", "gutter");
  gutter.append(el("span", "sec-no", pad(number)));

  const content = el("div", "section-content");
  content.append(el("h3", "entry", section.heading));
  content.append(
    section.vocab ? vocabTable(subject, topic, section) : bodyNodes(section.body),
  );

  block.append(gutter, content);
  state.spy.push({
    el: block,
    heading: section.heading,
    key: keyOf(subject, topic, section.heading),
  });
  return block;
}

function docHead(title, lede) {
  const head = el("header", "doc-head");
  head.append(el("h1", "title", title));
  if (lede) head.append(el("p", "lede", lede));
  return head;
}

function setCrumbs(parts) {
  ui.crumbs.replaceChildren();
  state.crumbLeaf = null;

  parts.forEach((part, index) => {
    if (index) ui.crumbs.append(el("span", "crumb-sep", "›"));
    if (part.href) {
      const link = el("a", null, part.text);
      link.href = part.href;
      link.addEventListener("click", (event) => {
        event.preventDefault();
        if (part.route) goTo(part.route);
      });
      ui.crumbs.append(link);
    } else {
      const leaf = el("span", "crumb-leaf", part.text);
      ui.crumbs.append(leaf);
      state.crumbLeaf = leaf;
    }
  });
}

function sectionFooter() {
  const nav = el("nav", "section-nav");
  nav.setAttribute("aria-label", "Topics");

  const previous = el("button", "nav-btn", "←  Previous topic");
  previous.type = "button";
  previous.addEventListener("click", () => goToAdjacentTopic(-1));

  const next = el("button", "nav-btn", "Next topic  →");
  next.type = "button";
  next.addEventListener("click", () => goToAdjacentTopic(1));

  state.navPrev = previous;
  state.navNext = next;
  nav.append(previous, next);
  return nav;
}

function adjacentTopic(step) {
  if (!state.currentTopic) return null;
  const index = state.topicRoutes.findIndex(
    ([subject, topic]) =>
      subject === state.currentTopic[0] && topic === state.currentTopic[1],
  );
  if (index < 0) return null;
  return state.topicRoutes[index + step] || null;
}

function goToAdjacentTopic(step) {
  const target = adjacentTopic(step);
  if (target) goTo(target);
}

function renderOverview() {
  ui.document.append(docHead("Information", "Pick a topic on the left"));

  const list = el("div", "subject-list");
  for (const subject of state.subjects) {
    if (!subject.topics.length) continue;
    const link = el("a", "subject-link");
    link.href = routeHref([subject.name, subject.topics[0].name]);
    link.append(
      el("span", "subject-name", subject.name),
      el("span", "subject-count", sectionCount(subject.sections)),
    );
    link.addEventListener("click", (event) => {
      event.preventDefault();
      goTo([subject.name, subject.topics[0].name]);
    });
    list.append(link);
  }
  ui.document.append(list);

  setCrumbs([{ text: "Information" }]);
  document.title = "Information · Study App";
}

function renderEmpty(subject, topic) {
  const title = topic || subject;
  ui.document.append(
    docHead(
      title,
      topic
        ? "No information for this topic yet."
        : "No information for this subject yet.",
    ),
  );

  const crumbs = [{ text: "Information", href: "#/", route: [] }];
  if (topic) {
    crumbs.push({
      text: subject,
      href: routeHref([subject]),
      route: [subject],
    });
    crumbs.push({ text: topic });
  } else {
    crumbs.push({ text: subject });
  }
  setCrumbs(crumbs);
  document.title = `${title} · Study App`;
}

function appendSections(subject, topic) {
  topic.sections.forEach((section, index) => {
    ui.document.append(
      sectionBlock(subject.name, topic.name, index + 1, section),
    );
  });
}

function renderTopic(subject, topic, anchor) {
  state.currentTopic = [subject.name, topic.name];
  const first = subject.topics[0];
  const head = el("header", "doc-head topic-head");
  head.append(el("div", "eyebrow", subject.name.toUpperCase()));
  head.append(el("h1", "title", topic.name));
  head.append(el("p", "lede", sectionCount(topic.sections.length)));
  ui.document.append(head);

  appendSections(subject, topic);
  ui.document.append(sectionFooter());

  setCrumbs([
    { text: "Information", href: "#/", route: [] },
    {
      text: subject.name,
      href: routeHref([subject.name, first.name]),
      route: [subject.name, first.name],
    },
    { text: topic.name },
  ]);
  document.title = `${topic.name} · ${subject.name} · Study App`;

  setSubjectOpen(subject.name, true);
  setTopicOpen(subject.name, topic.name, true);
  if (anchor) scrollToHash(anchor);
}

function renderAll() {
  const head = el("header", "doc-head");
  head.append(el("h1", "title", "All topics"));
  head.append(el("p", "lede", "Every subject and topic in one document"));
  ui.document.append(head);

  for (const subject of state.subjects) {
    if (!subject.topics.length) continue;

    const subjectHead = el("header", "subject-head");
    subjectHead.append(el("h2", "subtitle", subject.name));
    const count = subject.topics.reduce((n, t) => n + t.sections.length, 0);
    subjectHead.append(el("p", "lede", sectionCount(count)));
    ui.document.append(subjectHead);

    for (const topic of subject.topics) {
      const topicHead = el("div", "topic-heading");
      topicHead.append(el("h3", "entry", topic.name));
      topicHead.append(el("p", "lede", sectionCount(topic.sections.length)));
      ui.document.append(topicHead);

      appendSections(subject, topic);
    }
  }

  setCrumbs([
    { text: "Information", href: "#/", route: [] },
    { text: "All topics" },
  ]);
  document.title = `All topics · Study App`;
}

// -- scrolling --------------------------------------------------------------

function scrollToIndex(index) {
  const entry = state.spy[index];
  if (!entry) return;
  const top = entry.el.getBoundingClientRect().top + window.scrollY - OFFSET;
  // "instant" overrides the stylesheet's smooth scrolling: the app jumps to a
  // section and the active marker must be computed after that jump, not mid-way.
  window.scrollTo({ top: Math.max(0, top), behavior: "instant" });
}

function scrollToHash(heading) {
  const entry = state.spy.find((item) => item.heading === heading);
  if (entry) scrollToIndex(state.spy.indexOf(entry));
}

function updateNavButtons() {
  if (state.navPrev) state.navPrev.disabled = !adjacentTopic(-1);
  if (state.navNext) state.navNext.disabled = !adjacentTopic(1);
}

function setActive(index) {
  if (index === state.activeIndex) return;
  const previous = state.spy[state.activeIndex];
  if (previous) previous.el.classList.remove("is-active");
  state.activeIndex = index;

  const entry = state.spy[index];
  if (entry) entry.el.classList.add("is-active");

  if (state.activeLink) state.activeLink.classList.remove("active");
  if (entry) {
    const link = state.links.get(entry.key);
    if (link) {
      link.classList.add("active");
      state.activeLink = link;
      revealInToc(link);
    }
    if (state.crumbLeaf) state.crumbLeaf.textContent = entry.heading;
  }

  ui.counter.textContent = state.spy.length
    ? `${pad(index + 1)} / ${pad(state.spy.length)}`
    : "";
  markStrip();
  updateNavButtons();
}

function cacheLayout() {
  // Section offsets only change when the document or the viewport changes, so
  // the scroll handler compares against these numbers instead of measuring
  // every section on every frame.
  state.sectionTops = state.spy.map(
    (entry) => entry.el.getBoundingClientRect().top + window.scrollY,
  );
}

function updateActive() {
  if (!state.spy.length) {
    ui.counter.textContent = "";
    ui.progress.style.width = "0%";
    return;
  }
  if (!state.sectionTops.length) cacheLayout();

  // A few pixels of tolerance keep the section that was scrolled to active,
  // even when the browser rounds its fractional offset.
  const line = window.scrollY + OFFSET + 4;
  let index = 0;
  for (let position = 0; position < state.sectionTops.length; position += 1) {
    if (state.sectionTops[position] > line) break;
    index = position;
  }

  // At the very bottom the last section should read as active even when it is
  // too short to reach the reading line. A page that cannot scroll at all has
  // no bottom to be at, so it keeps its first section active.
  const max = Math.max(
    0,
    document.documentElement.scrollHeight - window.innerHeight,
  );
  if (max > 0 && window.scrollY >= max - 2) {
    index = state.spy.length - 1;
  }

  setActive(index);
  ui.progress.style.width = `${max > 0 ? Math.min(100, (window.scrollY / max) * 100) : 0}%`;
}

// -- tutor prompts ----------------------------------------------------------
// The app composes the same two prompts from core/tutor_prompt.py; the site
// receives those templates with the data and only fills in the subject.

function promptMaterial(subject, examOnly) {
  const lines = [];
  for (const topic of subject.topics) {
    const rows = topic.sections.filter((section) => !examOnly || section.exam);
    if (!rows.length) continue;
    if (lines.length) lines.push("");
    lines.push(`## ${topic.name}`);
    for (const section of rows) {
      lines.push("");
      lines.push(`### ${section.heading}`);
      lines.push((section.body || "").trim());
    }
  }
  return lines.join("\n").trim();
}

function promptSubject() {
  const [subjectName] = parseRoute();
  if (!subjectName || subjectName === "all") return null;
  const subject = state.subjectByName.get(subjectName);
  return subject && subject.topics.length ? subject : null;
}

function promptText(subject, examOnly) {
  const template = examOnly ? state.prompts.exam : state.prompts.tutor;
  if (!subject || !template) return "";
  const material = promptMaterial(subject, examOnly);
  if (!material) return "";
  return template
    .replace("{subject}", subject.name)
    .replace("{material}", material);
}

async function copyText(text) {
  try {
    await navigator.clipboard.writeText(text);
    return true;
  } catch {
    /* Older or insecure contexts have no clipboard API; the textarea does. */
  }
  const area = el("textarea");
  area.value = text;
  area.setAttribute("readonly", "");
  area.style.position = "fixed";
  area.style.opacity = "0";
  document.body.append(area);
  area.select();
  // Browsers disagree on the return value: Chromium copies but reports false
  // in some contexts, so only a thrown error counts as a failed copy.
  let failed = false;
  try {
    document.execCommand("copy");
  } catch {
    failed = true;
  }
  area.remove();
  return !failed;
}

function flashCopied(button) {
  if (button.dataset.original) return;
  button.dataset.original = button.textContent;
  button.textContent = "✓ Copied";
  setTimeout(() => {
    button.textContent = button.dataset.original;
    delete button.dataset.original;
  }, 1600);
}

function hasPromptMaterial(subject, examOnly) {
  return subject.topics.some((topic) =>
    topic.sections.some((section) => !examOnly || section.exam),
  );
}

function updatePromptButtons() {
  const subject = promptSubject();
  const exam = subject ? hasPromptMaterial(subject, true) : false;
  const everything = subject ? hasPromptMaterial(subject, false) : false;

  ui.docActions.hidden = !subject;
  ui.tutorPrompt.disabled = !everything;
  ui.examPrompt.disabled = !exam;
  ui.tutorPrompt.title = everything
    ? `Copy a tutoring prompt for ${subject.name}`
    : "No material for this subject yet";
  ui.examPrompt.title = exam
    ? `Copy a prompt with only the exam material of ${subject.name}`
    : "No exam material for this subject yet";
}

async function copyPrompt(button, examOnly) {
  const text = promptText(promptSubject(), examOnly);
  if (!text) return;
  if (await copyText(text)) flashCopied(button);
}

// -- routing ----------------------------------------------------------------

function goTo(parts) {
  const href = routeHref(parts);
  closeNav();
  if (window.location.hash === href) {
    render();
  } else {
    window.location.hash = href;
  }
}

function prepare(data) {
  state.subjects = (data.subjects || []).map((subject) => {
    const topics = subject.topics || [];
    return {
      name: subject.name,
      topics,
      sections: topics.reduce((n, t) => n + (t.sections || []).length, 0),
    };
  });
  state.subjectByName = new Map(
    state.subjects.map((subject) => [subject.name, subject]),
  );
  state.topicRoutes = state.subjects.flatMap((subject) =>
    subject.topics.map((topic) => [subject.name, topic.name]),
  );
  state.prompts = data.prompts || {};
}

function render() {
  if (!state.subjects.length) return;

  closeMarkBubble();
  hideMarkBar();

  const parts = parseRoute();
  const routeKey = parts.join("/");
  if (state.routeKey !== null) {
    state.positions.set(state.routeKey, window.scrollY);
  }
  state.routeKey = routeKey;

  state.spy = [];
  state.activeIndex = -1;
  state.activeLink = null;
  state.currentTopic = null;
  state.navPrev = null;
  state.navNext = null;
  ui.document.replaceChildren();

  const [subjectName, topicName, heading] = parts;

  if (subjectName === "all") {
    renderAll();
  } else if (!subjectName) {
    renderOverview();
  } else {
    const subject = state.subjectByName.get(subjectName);
    if (!subject) {
      state.routeKey = "";
      renderOverview();
    } else if (!subject.topics.length) {
      renderEmpty(subject.name, null);
    } else {
      const topic =
        subject.topics.find((item) => item.name === topicName) ||
        subject.topics[0];
      renderTopic(subject, topic, heading);
    }
  }

  buildStrip();
  updateNavButtons();
  updatePromptButtons();
  renderMarks();
  cacheLayout();

  const saved = state.positions.get(routeKey);
  requestAnimationFrame(() => {
    if (!heading) {
      window.scrollTo({ top: saved || 0, behavior: "instant" });
    }
    updateActive();
  });
}

// -- boot -------------------------------------------------------------------

async function boot() {
  try {
    const response = await fetch("data/info.json", { cache: "no-cache" });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    prepare(await response.json());
  } catch (error) {
    ui.document.append(
      docHead("Information", "Could not load the study information."),
    );
    ui.document.append(
      el(
        "p",
        "row-text",
        "The data file is missing or unreadable. Run tools/export_site_data.py " +
          "and serve the site directory. (" +
          error +
          ")",
      ),
    );
    return;
  }

  buildToc();
  createMarkUI();

  try {
    setCollapsed(localStorage.getItem(RAIL_KEY) === "1");
  } catch {
    setCollapsed(false);
  }

  ui.collapseRail.addEventListener("click", () => {
    if (isMobile()) setNav(false);
    else setCollapsed(true);
  });

  ui.mobileToggle.addEventListener("click", () => {
    setNav(!document.body.classList.contains("nav-open"));
  });

  ui.scrim.addEventListener("click", () => setNav(false));

  ui.tutorPrompt.addEventListener("click", () => copyPrompt(ui.tutorPrompt, false));
  ui.examPrompt.addEventListener("click", () => copyPrompt(ui.examPrompt, true));

  window.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      hideMarkBar();
      closeMarkBubble();
      setNav(false);
    }
  });

  window.addEventListener("hashchange", render);
  window.addEventListener(
    "scroll",
    () => {
      if (state.routeKey !== null) {
        state.positions.set(state.routeKey, window.scrollY);
      }
      if (!state.framePending) {
        state.framePending = true;
        requestAnimationFrame(() => {
          state.framePending = false;
          updateActive();
        });
      }
    },
    { passive: true },
  );
  window.addEventListener(
    "resize",
    () => {
      cacheLayout();
      updateActive();
    },
    { passive: true },
  );

  render();
  document.fonts?.ready.then(cacheLayout);
}

boot();
