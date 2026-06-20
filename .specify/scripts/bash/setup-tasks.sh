#!/bin/bash
set -euo pipefail

TASKS_FILE="${1:-tasks.md}"
cat > "$TASKS_FILE" << EOF
# Tasks

## Task 1: TODO
- [ ] Subtask 1.1
- [ ] Subtask 1.2

## Task 2: TODO
- [ ] Subtask 2.1
- [ ] Subtask 2.2
EOF

echo "Created tasks at: $TASKS_FILE"
