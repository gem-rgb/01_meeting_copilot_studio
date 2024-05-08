from __future__ import annotations

import unittest

from app.analytics import build_meeting_insights, meeting_score, meeting_timeline, speaker_statistics
from app.summary import demo_session


class AnalyticsTests(unittest.TestCase):
    def test_speaker_statistics_rank_by_word_count(self) -> None:
        stats = speaker_statistics(demo_session())
        self.assertEqual(stats[0].speaker, "Maya")
        self.assertAlmostEqual(sum(stat.share for stat in stats), 1.0, places=3)

    def test_meeting_insights_include_timeline_and_score(self) -> None:
        insights = build_meeting_insights(demo_session())
        self.assertEqual(len(insights.timeline), 4)
        self.assertGreaterEqual(insights.meeting_score, 75)
        self.assertIn("release", insights.key_terms)

    def test_meeting_timeline_labels_action_items(self) -> None:
        transcript = demo_session().transcript
        timeline = meeting_timeline(transcript)
        self.assertEqual(timeline[0].label, "action")
        score = meeting_score(demo_session())
        self.assertGreaterEqual(score, 75)
        self.assertLessEqual(score, 100)


if __name__ == "__main__":
    unittest.main()
