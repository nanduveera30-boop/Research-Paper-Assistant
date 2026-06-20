#!/bin/bash
set -euo pipefail

SPECIFY_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
PROJECT_ROOT="$(cd "$SPECIFY_DIR/.." && pwd)"
SPECS_DIR="$PROJECT_ROOT/specs"

echo "Project root: $PROJECT_ROOT"
echo "Specify dir: $SPECIFY_DIR"
echo "Specs dir: $SPECS_DIR"
