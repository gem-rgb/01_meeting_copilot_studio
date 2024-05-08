import type { MeetingSummary } from "./types.js";

function createSection(title: string, body: HTMLElement): HTMLElement {
  const section = document.createElement("section");
  section.className = "card";

  const heading = document.createElement("h2");
  heading.textContent = title;

  section.append(heading, body);
  return section;
}

function createChipList(items: string[]): HTMLElement {
  const container = document.createElement("div");
  container.className = "chips";

  for (const item of items) {
    const chip = document.createElement("span");
    chip.className = "chip";
    chip.textContent = item;
    container.append(chip);
  }

  if (items.length === 0) {
    const empty = document.createElement("div");
    empty.className = "list-item";
    empty.textContent = "No highlights captured yet.";
    container.append(empty);
  }

  return container;
}

function createList(items: string[], emptyLabel: string): HTMLElement {
  const container = document.createElement("div");
  container.className = "list";

  if (items.length === 0) {
    const empty = document.createElement("div");
    empty.className = "list-item";
    empty.textContent = emptyLabel;
    container.append(empty);
    return container;
  }

  for (const item of items) {
    const entry = document.createElement("div");
    entry.className = "list-item";
    entry.textContent = item;
    container.append(entry);
  }

  return container;
}

function createSpeakerStats(items: MeetingSummary["speaker_stats"]): HTMLElement {
  const container = document.createElement("div");
  container.className = "speaker-stats";

  if (items.length === 0) {
    const empty = document.createElement("div");
    empty.className = "list-item";
    empty.textContent = "No speaker data captured yet.";
    container.append(empty);
    return container;
  }

  const maxShare = Math.max(...items.map((item) => item.share), 0.0001);
  for (const item of items) {
    const row = document.createElement("article");
    row.className = "speaker-row";

    const header = document.createElement("div");
    header.className = "speaker-row-header";

    const name = document.createElement("div");
    name.className = "speaker-name";
    name.textContent = item.speaker;

    const meta = document.createElement("div");
    meta.className = "speaker-meta";
    meta.textContent = `${item.turns} turn${item.turns === 1 ? "" : "s"} · ${item.words} words`;

    const share = document.createElement("div");
    share.className = "speaker-share";
    share.textContent = `${Math.round(item.share * 100)}%`;

    header.append(name, meta, share);

    const meter = document.createElement("div");
    meter.className = "speaker-meter";
    const fill = document.createElement("span");
    fill.style.width = `${Math.max(8, (item.share / maxShare) * 100)}%`;
    meter.append(fill);

    const range = document.createElement("div");
    range.className = "speaker-range";
    range.textContent = `${item.first_minute}m to ${item.last_minute}m`;

    row.append(header, meter, range);
    container.append(row);
  }

  return container;
}

function createTimeline(events: MeetingSummary["timeline"]): HTMLElement {
  const container = document.createElement("div");
  container.className = "timeline";

  if (events.length === 0) {
    const empty = document.createElement("div");
    empty.className = "list-item";
    empty.textContent = "No timeline events found.";
    container.append(empty);
    return container;
  }

  for (const event of events) {
    const item = document.createElement("article");
    item.className = "timeline-event";

    const top = document.createElement("div");
    top.className = "timeline-top";

    const minute = document.createElement("div");
    minute.className = "timeline-minute";
    minute.textContent = `${String(event.minute).padStart(2, "0")}m`;

    const badge = document.createElement("div");
    badge.className = "timeline-badge";
    badge.textContent = event.label;

    top.append(minute, badge);

    const speaker = document.createElement("div");
    speaker.className = "timeline-speaker";
    speaker.textContent = event.speaker;

    const detail = document.createElement("div");
    detail.className = "timeline-detail";
    detail.textContent = event.detail;

    item.append(top, speaker, detail);
    container.append(item);
  }

  return container;
}

function createTranscript(lines: MeetingSummary["transcript"]): HTMLElement {
  const container = document.createElement("div");
  container.className = "transcript";

  for (const line of lines) {
    const row = document.createElement("article");
    row.className = "transcript-line";

    const time = document.createElement("div");
    time.className = "transcript-time";
    time.textContent = `${String(line.minute).padStart(2, "0")}m`;

    const textWrap = document.createElement("div");

    const speaker = document.createElement("div");
    speaker.className = "transcript-speaker";
    speaker.textContent = line.speaker;

    const text = document.createElement("div");
    text.className = "transcript-text";
    text.textContent = line.text;

    textWrap.append(speaker, text);
    row.append(time, textWrap);
    container.append(row);
  }

  return container;
}

function createMetric(label: string, value: string): HTMLElement {
  const metric = document.createElement("div");
  metric.className = "metric";

  const metricLabel = document.createElement("div");
  metricLabel.className = "metric-label";
  metricLabel.textContent = label;

  const metricValue = document.createElement("div");
  metricValue.className = "metric-value";
  metricValue.textContent = value;

  metric.append(metricLabel, metricValue);
  return metric;
}

function createCorpusSection(summary: MeetingSummary): HTMLElement {
  const corpus = summary.corpus;
  const body = document.createElement("div");
  body.className = "list";

  const meta = document.createElement("div");
  meta.className = "list-item";
  meta.textContent = `${corpus.name} · ${corpus.mebibytes.toFixed(1)} MiB`;

  const fingerprint = document.createElement("div");
  fingerprint.className = "list-item";
  fingerprint.textContent = `Sample fingerprint ${corpus.fingerprint}`;

  const details = document.createElement("div");
  details.className = "list-item";
  details.textContent = `Sampled ${corpus.sample_bytes.toLocaleString()} bytes from a ${corpus.size_bytes.toLocaleString()} byte archive.`;

  body.append(meta, fingerprint, details);
  return createSection("Corpus snapshot", body);
}

export function renderMeetingCopilot(root: HTMLElement, summary: MeetingSummary): void {
  root.textContent = "";

  const dashboard = document.createElement("main");
  dashboard.className = "dashboard";

  const hero = document.createElement("section");
  hero.className = "hero";

  const heroPanel = document.createElement("div");
  heroPanel.className = "hero-panel";

  const eyebrow = document.createElement("p");
  eyebrow.className = "eyebrow";
  eyebrow.textContent = "Meeting Copilot Studio";

  const heading = document.createElement("h1");
  heading.textContent = summary.title;

  const copy = document.createElement("p");
  copy.className = "hero-copy";
  copy.textContent =
    "A dense meeting workspace for transcripts, highlights, action items, and follow-up review.";

  heroPanel.append(eyebrow, heading, copy);

  const summaryPanel = document.createElement("div");
  summaryPanel.className = "summary-panel";

  const metrics = document.createElement("div");
  metrics.className = "metric-grid";
  metrics.append(
    createMetric("Duration", `${summary.duration_minutes} min`),
    createMetric("People", String(summary.participants.length)),
    createMetric("Actions", String(summary.action_items.length)),
    createMetric("Score", `${summary.meeting_score}/100`)
  );

  const participantSection = createSection("Participants", createChipList(summary.participants));
  const termSection = createSection("Key terms", createChipList(summary.key_terms));
  const corpusSection = createCorpusSection(summary);
  summaryPanel.append(metrics, participantSection, termSection, corpusSection);

  hero.append(heroPanel, summaryPanel);

  const content = document.createElement("section");
  content.className = "content-grid";

  const highlights = createSection("Highlights", createChipList(summary.highlights));
  const actionItems = createSection(
    "Action items",
    createList(summary.action_items, "No action items detected.")
  );
  const speakerMix = createSection("Speaker mix", createSpeakerStats(summary.speaker_stats));
  const timeline = createSection("Timeline", createTimeline(summary.timeline));
  const transcript = createSection("Transcript", createTranscript(summary.transcript));

  content.append(highlights, actionItems, speakerMix, timeline);

  dashboard.append(hero, content, transcript);
  root.append(dashboard);
}
