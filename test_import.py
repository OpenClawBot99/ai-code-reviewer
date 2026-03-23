#!/usr/bin/env python3
import sys
sys.path.insert(0, '.')

from ai_code_reviewer.code_parser import CodeParser
from ai_code_reviewer.ai_analyzer import AIAnalyzer
from ai_code_reviewer.reporter import Reporter

print("Testing imports...")

parser = CodeParser()
files = parser.parse_source('ai_code_reviewer')
print(f"Found {len(files)} files")
for f in files:
    print(f"  - {f['path']} ({len(f['content'])} chars)")

reporter = Reporter()
print(f"Reporter OK: {reporter is not None}")

print("\nAll imports OK!")
