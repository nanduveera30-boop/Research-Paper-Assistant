#!/bin/bash
set -euo pipefail

PLAN_FILE="${1:-plan.md}"
cat > "$PLAN_FILE" << EOF
# Implementation Plan

## Overview
TODO: Plan overview

## Steps
1. TODO: Step 1
2. TODO: Step 2
3. TODO: Step 3

## Dependencies
TODO: List dependencies
EOF

echo "Created plan at: $PLAN_FILE"
