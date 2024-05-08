from __future__ import annotations

from dataclasses import asdict

from .analytics import build_meeting_insights, collect_highlights, extract_action_items
from .models import MeetingSession, TranscriptLine


def demo_session() -> MeetingSession:
    return MeetingSession(
        title="Launch readiness review",
        participants=("Maya", "Ibrahim", "Nia"),
        transcript=(
            TranscriptLine(
                minute=0,
                speaker="Maya",
                text="We need the release checklist finalized by Friday.",
            ),
            TranscriptLine(
                minute=4,
                speaker="Ibrahim",
                text="I will update the rollout plan and share the draft today.",
            ),
            TranscriptLine(
                minute=9,
                speaker="Nia",
                text="Action: send the customer note after QA signs off.",
            ),
            TranscriptLine(
                minute=15,
                speaker="Maya",
                text="Let's keep the handoff notes in one document.",
            ),
        ),
    )


def build_meeting_overview(session: MeetingSession) -> dict[str, object]:
    transcript = list(session.transcript)
    duration_minutes = 0
    if transcript:
        duration_minutes = transcript[-1].minute - transcript[0].minute + 1
    insights = build_meeting_insights(session)

    return {
        "title": session.title,
        "duration_minutes": duration_minutes,
        "participants": list(session.participants),
        "highlights": collect_highlights(transcript),
        "action_items": extract_action_items(transcript),
        "speaker_stats": [asdict(stat) for stat in insights.speaker_stats],
        "timeline": [asdict(event) for event in insights.timeline],
        "meeting_score": insights.meeting_score,
        "key_terms": list(insights.key_terms),
        "transcript": [asdict(line) for line in transcript],
    }
