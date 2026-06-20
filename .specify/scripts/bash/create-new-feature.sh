#!/bin/bash
set -euo pipefail

FEATURE_NAME="${1:-}"
if [ -z "$FEATURE_NAME" ]; then
    echo "Usage: $0 <feature-name>"
    exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SPECS_DIR="$(cd "$SCRIPT_DIR/../../.." && pwd)/specs"

# Find next feature number
LAST_NUM=$(ls -d "$SPECS_DIR"/[0-9]*/ 2>/dev/null | sed 's/.*\/\([0-9]*\)-.*/\1/' | sort -n | tail -1)
NEXT_NUM=$(printf "%03d" $((10#${LAST_NUM:-0} + 1)))

FEATURE_DIR="$SPECS_DIR/$NEXT_NUM-$FEATURE_NAME"
mkdir -p "$FEATURE_DIR"

cat > "$FEATURE_DIR/spec.md" << EOF
# Feature: $FEATURE_NAME

## Overview
TODO: Describe the feature

## Requirements
TODO: List requirements

## Design
TODO: Describe the design
EOF

echo "Created feature spec at: $FEATURE_DIR"
