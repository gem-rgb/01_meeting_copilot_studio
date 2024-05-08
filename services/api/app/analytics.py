from __future__ import annotations

from collections import Counter, defaultdict
from typing import Iterable

from .models import MeetingInsights, MeetingSession, SpeakerInsight, TimelineEvent, TranscriptLine

STOPWORDS = {
    "about",
    "after",
    "again",
    "also",
    "before",
    "could",
    "final",
    "from",
    "have",
    "into",
    "lets",
    "need",
    "note",
    "plan",
    "share",
    "that",
    "this",
    "they",
    "with",
    "will",
    "work",
}

ACTION_HINTS = ("action:", "we need", "we should", "i will", "let's", "next step", "share the", "send the")
RISK_HINTS = ("blocked", "risk", "issue", "problem", "delay", "concern", "stuck")
DECISION_HINTS = ("decide", "decision", "approved", "agree", "confirmed", "settled")


def _tokenize(text: str) -> Iterable[str]:
    for raw_word in text.split():
        cleaned = raw_word.strip(".,:;!?()[]{}").lower()
        if cleaned:
            yield cleaned


def _content_words(text: str) -> Iterable[str]:
    for token in _tokenize(text):
        if len(token) > 4 and token not in STOPWORDS:
            yield token


def collect_highlights(transcript: Iterable[TranscriptLine], limit: int = 4) -> list[str]:
    counts: Counter[str] = Counter()

    for line in transcript:
        counts.update(_content_words(line.text))

    highlights = [token for token, _ in counts.most_common(limit)]
    return highlights or ["review"]


def extract_action_items(transcript: Iterable[TranscriptLine]) -> list[str]:
    items: list[str] = []

    for line in transcript:
        text = line.text.strip()
        lower = text.lower()
        if lower.startswith("action:"):
            cleaned = text.split(":", 1)[1].strip()
        elif any(hint in lower for hint in ACTION_HINTS):
            cleaned = text
        else:
            continue

        cleaned = cleaned.rstrip(".")
        if cleaned and cleaned not in items:
            items.append(cleaned)

    return items or ["No action items were detected."]


def speaker_statistics(session: MeetingSession) -> tuple[SpeakerInsight, ...]:
    transcript = list(session.transcript)
    totals: dict[str, dict[str, int | None]] = defaultdict(lambda: {"turns": 0, "words": 0, "first": None, "last": None})
    total_words = 0

    for line in transcript:
        word_count = sum(1 for _ in _tokenize(line.text))
        total_words += word_count
        bucket = totals[line.speaker]
        bucket["turns"] = int(bucket["turns"]) + 1
        bucket["words"] = int(bucket["words"]) + word_count
        first = bucket["first"]
        last = bucket["last"]
        bucket["first"] = line.minute if first is None else min(int(first), line.minute)
        bucket["last"] = line.minute if last is None else max(int(last), line.minute)

    stats: list[SpeakerInsight] = []
    for speaker, bucket in sorted(totals.items(), key=lambda item: (-int(item[1]["words"]), item[0].lower())):
        words = int(bucket["words"])
        share = round(words / total_words, 3) if total_words else 0.0
        stats.append(
            SpeakerInsight(
                speaker=speaker,
                turns=int(bucket["turns"]),
                words=words,
                share=share,
                first_minute=int(bucket["first"] or 0),
                last_minute=int(bucket["last"] or 0),
            )
        )

    return tuple(stats)


def _classify_line(text: str) -> str:
    lower = text.lower()
    if any(hint in lower for hint in RISK_HINTS):
        return "risk"
    if lower.startswith("action:") or any(hint in lower for hint in ACTION_HINTS):
        return "action"
    if any(hint in lower for hint in DECISION_HINTS):
        return "decision"
    if "?" in text or "clarify" in lower or "question" in lower or "confirm" in lower:
        return "question"
    return "note"


def meeting_timeline(transcript: Iterable[TranscriptLine]) -> tuple[TimelineEvent, ...]:
    events: list[TimelineEvent] = []

    for line in transcript:
        label = _classify_line(line.text)
        detail = line.text.strip()

        if label == "action" and ":" in detail:
            detail = detail.split(":", 1)[1].strip()
        elif label == "question":
            detail = detail.rstrip("?")

        events.append(
            TimelineEvent(
                minute=line.minute,
                speaker=line.speaker,
                label=label,
                detail=detail,
            )
        )

    return tuple(events)


def rank_key_terms(transcript: Iterable[TranscriptLine], limit: int = 6) -> tuple[str, ...]:
    counts: Counter[str] = Counter()
    for line in transcript:
        counts.update(_content_words(line.text))

    if not counts:
        return ("review",)

    return tuple(token for token, _ in counts.most_common(limit))


def meeting_score(session: MeetingSession) -> int:
    transcript = list(session.transcript)
    if not transcript:
        return 0

    stats = speaker_statistics(session)
    action_items = extract_action_items(transcript)
    timeline = meeting_timeline(transcript)
    key_terms = rank_key_terms(transcript)
    total_words = sum(stat.words for stat in stats) or 1
    shares = [stat.share for stat in stats] or [0.0]
    balance_gap = max(shares) - min(shares)

    action_bonus = min(24, len(action_items) * 7)
    timeline_bonus = min(18, sum(1 for event in timeline if event.label != "note") * 3)
    diversity_bonus = min(18, len(set(key_terms)) * 3)
    engagement_bonus = min(12, total_words // 6)
    balance_bonus = max(0, 15 - int(balance_gap * 25))

    score = 28 + action_bonus + timeline_bonus + diversity_bonus + engagement_bonus + balance_bonus
    return max(0, min(100, score))


def build_meeting_insights(session: MeetingSession) -> MeetingInsights:
    transcript = list(session.transcript)
    return MeetingInsights(
        speaker_stats=speaker_statistics(session),
        timeline=meeting_timeline(transcript),
        meeting_score=meeting_score(session),
        key_terms=rank_key_terms(transcript),
    )
