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
