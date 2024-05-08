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
