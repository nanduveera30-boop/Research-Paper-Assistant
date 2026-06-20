#!/bin/bash
set -euo pipefail

echo "Checking prerequisites..."
command -v python3 >/dev/null 2>&1 || { echo "Python3 is required"; exit 1; }
command -v streamlit >/dev/null 2>&1 || { echo "Streamlit is required"; exit 1; }
command -v ollama >/dev/null 2>&1 || echo "Warning: Ollama not found"
python3 -c "import torch" 2>/dev/null || echo "Warning: PyTorch not found"
echo "All prerequisites checked."
