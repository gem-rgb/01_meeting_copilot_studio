The bug is in `services/api/app/analytics.py` inside the `_classify_line` function.
The DECISION_HINTS tuple check is present but the function returns "note" before it can match because the "question" check catches too broadly. The fix is to move the decision check above the question check.

Test plan:
- Add a test `test_classify_decision_line` in `tests/test_analytics.py` that verifies a line containing "approved" gets the "decision" label.
