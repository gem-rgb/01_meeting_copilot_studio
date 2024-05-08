export interface TranscriptLine {
  minute: number;
  speaker: string;
  text: string;
}

export interface SpeakerStat {
  speaker: string;
  turns: number;
  words: number;
  share: number;
  first_minute: number;
  last_minute: number;
}

export interface TimelineEvent {
  minute: number;
  speaker: string;
  label: string;
  detail: string;
}

export interface CorpusSnapshot {
  name: string;
  size_bytes: number;
  mebibytes: number;
  sample_bytes: number;
  fingerprint: string;
}

export interface MeetingSummary {
  title: string;
  duration_minutes: number;
  participants: string[];
  highlights: string[];
  action_items: string[];
  speaker_stats: SpeakerStat[];
  timeline: TimelineEvent[];
  meeting_score: number;
  key_terms: string[];
  transcript: TranscriptLine[];
  corpus: CorpusSnapshot;
}
