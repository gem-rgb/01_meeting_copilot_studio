#!/bin/bash
cd /workspace/services/api
python3 -m unittest tests/test_analytics.py 2>&1
