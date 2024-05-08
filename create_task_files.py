import os

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline='\n') as f:
        f.write(content.strip() + "\n")

def main():
    base = r"c:\Users\HomePC\Desktop\01_meeting_copilot_studio\my-task"

    task_toml = """
author_name = "Alice Dev"
author_email = "alice.dev@example.com"
difficulty = "medium"
category = "backend"
"""
    write_file(os.path.join(base, "task.toml"), task_toml)

    instruction = """
We have a bug in the meeting analytics module. Transcript lines containing decision-related words like "approved", "confirmed", or "settled" should be classified with the label "decision" in the meeting timeline. However, they are incorrectly being classified as "note" instead.

Please fix the logic so that lines containing decision hints are correctly classified as "decision" in the timeline output.
"""
    write_file(os.path.join(base, "instruction.md"), instruction)

    ref_plan = """
The bug is in `services/api/app/analytics.py` inside the `_classify_line` function.
The DECISION_HINTS tuple check is present but the function returns "note" before it can match because the "question" check catches too broadly. The fix is to move the decision check above the question check.

Test plan:
- Add a test `test_classify_decision_line` in `tests/test_analytics.py` that verifies a line containing "approved" gets the "decision" label.
"""
    write_file(os.path.join(base, "reference_plan.md"), ref_plan)

    dockerfile = """
FROM rust:1.78.0-bookworm

ENV DEBIAN_FRONTEND=noninteractive \\
    PYTHONDONTWRITEBYTECODE=1 \\
    PYTHONUNBUFFERED=1 \\
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /workspace

RUN apt-get update \\
    && apt-get install -y --no-install-recommends python3 python3-pip nodejs npm ca-certificates make \\
    && rm -rf /var/lib/apt/lists/*

COPY . .

RUN set -eux; \\
    cd apps/web && npm ci --no-audit --no-fund; \\
    cd /workspace/services/audio-worker && cargo build

CMD ["bash"]
"""
    write_file(os.path.join(base, "environment", "Dockerfile"), dockerfile)

    solve_sh = """
#!/bin/bash
git apply <<'EOF'
diff --git a/services/api/app/analytics.py b/services/api/app/analytics.py
index a5c9d8e..f9a2b3c 100644
--- a/services/api/app/analytics.py
+++ b/services/api/app/analytics.py
@@ -114,12 +114,12 @@ def _classify_line(text: str) -> str:
     lower = text.lower()
     if any(hint in lower for hint in RISK_HINTS):
         return "risk"
+    if any(hint in lower for hint in DECISION_HINTS):
+        return "decision"
     if lower.startswith("action:") or any(hint in lower for hint in ACTION_HINTS):
         return "action"
-    if any(hint in lower for hint in DECISION_HINTS):
-        return "decision"
     if "?" in text or "clarify" in lower or "question" in lower or "confirm" in lower:
         return "question"
     return "note"
 
 
EOF
"""
    write_file(os.path.join(base, "solution", "solve.sh"), solve_sh)
    os.chmod(os.path.join(base, "solution", "solve.sh"), 0o755)

    config_json = """
{
  "base_commit": "placeholder_will_be_updated",
  "fail_to_pass": [
    "test_classify_decision_line"
  ],
  "pass_to_pass": [],
  "test_patch": "diff --git a/services/api/tests/test_analytics.py b/services/api/tests/test_analytics.py\\nindex e69de29..1234567 100644\\n--- a/services/api/tests/test_analytics.py\\n+++ b/services/api/tests/test_analytics.py\\n@@ -28,6 +28,12 @@ class AnalyticsTests(unittest.TestCase):\\n         score = meeting_score(demo_session())\\n         self.assertGreaterEqual(score, 75)\\n         self.assertLessEqual(score, 100)\\n+\\n+    def test_classify_decision_line(self):\\n+        from app.analytics import _classify_line\\n+        self.assertEqual(_classify_line(\\"The budget was approved by the team.\\"), \\"decision\\")\\n+        self.assertEqual(_classify_line(\\"We confirmed the release date.\\"), \\"decision\\")\\n+\\n \\n if __name__ == \\"__main__\\":\\n     unittest.main()\\n",
  "selected_test_files_to_run": [
    "services/api/tests/test_analytics.py"
  ]
}
"""
    write_file(os.path.join(base, "tests", "config.json"), config_json)

    run_script = """
#!/bin/bash
cd /workspace/services/api
python3 -m unittest tests/test_analytics.py 2>&1
"""
    write_file(os.path.join(base, "tests", "run_script.sh"), run_script)
    os.chmod(os.path.join(base, "tests", "run_script.sh"), 0o755)

    parser_py = """
import sys
import json
import re

def main():
    lines = sys.stdin.readlines()
    results = []
    
    # Simple unittest parser
    text = "".join(lines)
    
    if "FAIL: test_classify_decision_line" in text or "ERROR: test_classify_decision_line" in text:
        results.append({"name": "test_classify_decision_line", "status": "failed"})
    
    if "OK" in text and not "FAIL" in text:
        results.append({"name": "test_classify_decision_line", "status": "passed"})
    elif "FAIL" in text or "FAILED" in text:
        results.append({"name": "test_classify_decision_line", "status": "failed"})
        
    print(json.dumps(results))

if __name__ == "__main__":
    main()
"""
    write_file(os.path.join(base, "tests", "parser.py"), parser_py)

    test_sh = """
#!/bin/bash

# Apply test patch
echo "$TEST_PATCH" | git apply

# Run the script and pipe to parser
bash /workspace/my-task/tests/run_script.sh | python3 /workspace/my-task/tests/parser.py > /logs/verifier/parsed.json

# Check if fail_to_pass are passed
if grep -q '"status": "passed"' /logs/verifier/parsed.json; then
    echo 1 > /logs/verifier/reward.txt
else
    echo 0 > /logs/verifier/reward.txt
fi
"""
    write_file(os.path.join(base, "tests", "test.sh"), test_sh)
    os.chmod(os.path.join(base, "tests", "test.sh"), 0o755)
    
    print("Task files generated.")

if __name__ == "__main__":
    main()
