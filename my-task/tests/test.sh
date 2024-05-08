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
