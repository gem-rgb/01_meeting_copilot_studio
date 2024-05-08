import unittest

from app.models import MeetingSession, TranscriptLine
from app.summary import build_meeting_overview, collect_highlights, extract_action_items


class SummaryTests(unittest.TestCase):
    def test_collect_highlights_prefers_repeated_topic_terms(self) -> None:
        transcript = (
            TranscriptLine(0, "Maya", "We need a rollout checklist and launch notes."),
            TranscriptLine(5, "Maya", "The rollout checklist should cover support, QA, and launch."),
        )

        highlights = collect_highlights(transcript)
        self.assertIn("rollout", highlights)

    def test_extract_action_items_uses_explicit_and_implict_verbs(self) -> None:
        transcript = (
            TranscriptLine(0, "Maya", "Action: prepare the launch note."),
            TranscriptLine(3, "Nia", "I will share the note after QA signs off."),
        )

        items = extract_action_items(transcript)
        self.assertEqual(
            items,
            ["prepare the launch note", "I will share the note after QA signs off"],
        )

    def test_build_meeting_overview_includes_duration_and_transcript(self) -> None:
        session = MeetingSession(
            title="Release review",
            participants=("Maya", "Nia"),
            transcript=(
                TranscriptLine(1, "Maya", "We need a launch checklist."),
                TranscriptLine(4, "Nia", "I will update the rollout draft."),
            ),
        )

        overview = build_meeting_overview(session)
        self.assertEqual(overview["duration_minutes"], 4)
        self.assertEqual(overview["participants"], ["Maya", "Nia"])
        self.assertEqual(len(overview["transcript"]), 2)


if __name__ == "__main__":
    unittest.main()
