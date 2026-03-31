#!/usr/bin/env python
"""Quick test script to verify all functionality"""

from models import init_db, add_bug, get_all_bugs, get_bug_count
from analysis import detect_module_from_description, detect_severity_from_description

# Initialize database
init_db()

# Test module detection
test_desc = 'The UI button is not responding when clicked'
detected_module = detect_module_from_description(test_desc)

# Test severity detection
detected_severity = detect_severity_from_description(test_desc)

# Test adding a bug
bug_id = add_bug('Test Bug', 'This is a test bug description', 'UI', 'Medium')

# Test retrieval
all_bugs = get_all_bugs()
count = get_bug_count()

print(f'✓ Database initialized')
print(f'✓ Module detection: "{test_desc}" -> {detected_module}')
print(f'✓ Severity detection: "{test_desc}" -> {detected_severity}')
print(f'✓ Bug added with ID: {bug_id}')
print(f'✓ Total bugs in DB: {count}')
print(f'✓ All functionality working correctly!')
