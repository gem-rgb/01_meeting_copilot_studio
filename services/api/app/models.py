from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TranscriptLine:
    minute: int
    speaker: str
    text: str


@dataclass(frozen=True)
class MeetingSession:
    title: str
    participants: tuple[str, ...]
    transcript: tuple[TranscriptLine, ...]


@dataclass(frozen=True)
class SpeakerInsight:
    speaker: str
    turns: int
    words: int
    share: float
    first_minute: int
    last_minute: int


@dataclass(frozen=True)
class TimelineEvent:
    minute: int
    speaker: str
    label: str
    detail: str


@dataclass(frozen=True)
class MeetingInsights:
    speaker_stats: tuple[SpeakerInsight, ...]
    timeline: tuple[TimelineEvent, ...]
    meeting_score: int
    key_terms: tuple[str, ...]
