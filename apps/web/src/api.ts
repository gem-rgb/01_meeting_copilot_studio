import type { CorpusSnapshot, MeetingSummary, SpeakerStat, TimelineEvent, TranscriptLine } from "./types.js";

const fallbackSummary: MeetingSummary = {
  title: "Launch readiness review",
  duration_minutes: 16,
  participants: ["Maya", "Ibrahim", "Nia"],
  highlights: ["checklist", "rollout", "customer-note", "qa"],
  action_items: [
    "Finalize the launch checklist by Friday.",
    "Share the rollout draft with the team today.",
    "Send the customer note after QA signs off."
  ],
  speaker_stats: [
    {
      speaker: "Maya",
      turns: 2,
      words: 15,
      share: 0.405,
      first_minute: 0,
      last_minute: 15
    },
    {
      speaker: "Ibrahim",
      turns: 1,
      words: 11,
      share: 0.297,
      first_minute: 4,
      last_minute: 4
    },
    {
      speaker: "Nia",
      turns: 1,
      words: 11,
      share: 0.297,
      first_minute: 9,
      last_minute: 9
    }
  ],
  timeline: [
    {
      minute: 0,
      speaker: "Maya",
      label: "action",
      detail: "We need the release checklist finalized by Friday."
    },
    {
      minute: 4,
      speaker: "Ibrahim",
      label: "action",
      detail: "I will update the rollout plan and share the draft today."
    },
    {
      minute: 9,
      speaker: "Nia",
      label: "action",
      detail: "send the customer note after QA signs off."
    },
    {
      minute: 15,
      speaker: "Maya",
      label: "action",
      detail: "Let's keep the handoff notes in one document."
    }
  ],
  meeting_score: 88,
  key_terms: ["release", "checklist", "rollout", "customer", "handoff", "draft"],
  transcript: [
    {
      minute: 0,
      speaker: "Maya",
      text: "We need the release checklist finalized by Friday."
    },
    {
      minute: 4,
      speaker: "Ibrahim",
      text: "I will update the rollout plan and share the draft today."
    },
    {
      minute: 9,
      speaker: "Nia",
      text: "Action: send the customer note after QA signs off."
    },
    {
      minute: 15,
      speaker: "Maya",
      text: "Let's keep the handoff notes in one document."
    }
  ],
  corpus: {
    name: "meeting_corpus.bin",
    size_bytes: 420055166,
    mebibytes: 400.5,
    sample_bytes: 131072,
    fingerprint: "pending"
  }
};

function normalizeCorpus(value: unknown): CorpusSnapshot | null {
  if (typeof value !== "object" || value === null) {
    return null;
  }

  const candidate = value as Record<string, unknown>;
  if (
    typeof candidate.name !== "string" ||
    typeof candidate.size_bytes !== "number" ||
    typeof candidate.mebibytes !== "number" ||
    typeof candidate.sample_bytes !== "number" ||
    typeof candidate.fingerprint !== "string"
  ) {
    return null;
  }

  return {
    name: candidate.name,
    size_bytes: candidate.size_bytes,
    mebibytes: candidate.mebibytes,
    sample_bytes: candidate.sample_bytes,
    fingerprint: candidate.fingerprint
  };
}

function normalizeTranscriptLine(value: unknown): TranscriptLine | null {
  if (typeof value !== "object" || value === null) {
    return null;
  }

  const candidate = value as Record<string, unknown>;
  const minute = candidate.minute;
  const speaker = candidate.speaker;
  const text = candidate.text;

  if (typeof minute !== "number" || typeof speaker !== "string" || typeof text !== "string") {
    return null;
  }

  return { minute, speaker, text };
}

function normalizeSpeakerStat(value: unknown): SpeakerStat | null {
  if (typeof value !== "object" || value === null) {
    return null;
  }

  const candidate = value as Record<string, unknown>;
  if (
    typeof candidate.speaker !== "string" ||
    typeof candidate.turns !== "number" ||
    typeof candidate.words !== "number" ||
    typeof candidate.share !== "number" ||
    typeof candidate.first_minute !== "number" ||
    typeof candidate.last_minute !== "number"
  ) {
    return null;
  }

  return {
    speaker: candidate.speaker,
    turns: candidate.turns,
    words: candidate.words,
    share: candidate.share,
    first_minute: candidate.first_minute,
    last_minute: candidate.last_minute
  };
}

function normalizeTimelineEvent(value: unknown): TimelineEvent | null {
  if (typeof value !== "object" || value === null) {
    return null;
  }

  const candidate = value as Record<string, unknown>;
  if (
    typeof candidate.minute !== "number" ||
    typeof candidate.speaker !== "string" ||
    typeof candidate.label !== "string" ||
    typeof candidate.detail !== "string"
  ) {
    return null;
  }

  return {
    minute: candidate.minute,
    speaker: candidate.speaker,
    label: candidate.label,
    detail: candidate.detail
  };
}

function normalizeSummary(payload: unknown): MeetingSummary {
  if (typeof payload !== "object" || payload === null) {
    return fallbackSummary;
  }

  const candidate = payload as Record<string, unknown>;
  const transcript = Array.isArray(candidate.transcript)
    ? candidate.transcript.map(normalizeTranscriptLine).filter((line): line is TranscriptLine => line !== null)
    : fallbackSummary.transcript;
  const speakerStats = Array.isArray(candidate.speaker_stats)
    ? candidate.speaker_stats.map(normalizeSpeakerStat).filter((stat): stat is SpeakerStat => stat !== null)
    : fallbackSummary.speaker_stats;
  const timeline = Array.isArray(candidate.timeline)
    ? candidate.timeline.map(normalizeTimelineEvent).filter((event): event is TimelineEvent => event !== null)
    : fallbackSummary.timeline;

  return {
    title: typeof candidate.title === "string" ? candidate.title : fallbackSummary.title,
    duration_minutes:
      typeof candidate.duration_minutes === "number"
        ? candidate.duration_minutes
        : fallbackSummary.duration_minutes,
    participants: Array.isArray(candidate.participants)
      ? candidate.participants.map((entry) => String(entry))
      : fallbackSummary.participants,
    highlights: Array.isArray(candidate.highlights)
      ? candidate.highlights.map((entry) => String(entry))
      : fallbackSummary.highlights,
    action_items: Array.isArray(candidate.action_items)
      ? candidate.action_items.map((entry) => String(entry))
      : fallbackSummary.action_items,
    speaker_stats: speakerStats,
    timeline,
    meeting_score: typeof candidate.meeting_score === "number" ? candidate.meeting_score : fallbackSummary.meeting_score,
    key_terms: Array.isArray(candidate.key_terms)
      ? candidate.key_terms.map((entry) => String(entry))
      : fallbackSummary.key_terms,
    transcript,
    corpus: fallbackSummary.corpus
  };
}

export async function loadMeetingSummary(): Promise<MeetingSummary> {
  try {
    const response = await fetch("/api/meeting", {
      headers: {
        Accept: "application/json"
      }
    });

    if (!response.ok) {
      return fallbackSummary;
    }

    const payload = await response.json();
    let corpus = fallbackSummary.corpus;
    try {
      const corpusResponse = await fetch("/api/corpus", {
        headers: {
          Accept: "application/json"
        }
      });
      if (corpusResponse.ok) {
        const corpusPayload = await corpusResponse.json();
        const normalized = normalizeCorpus(corpusPayload);
        if (normalized !== null) {
          corpus = normalized;
        }
      }
    } catch {
      corpus = fallbackSummary.corpus;
    }

    return {
      ...normalizeSummary(payload),
      corpus
    };
  } catch {
    return fallbackSummary;
  }
}
