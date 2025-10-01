
#!/usr/bin/env bash
# Script: install.sh
# Author: CBW + ChatGPT
# Date: 2025-09-21
# Summary: Local installer for the AI Desktop Companion scaffold.
set -euo pipefail

echo "[*] Creating venv and installing requirements..."
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo "[*] Done. Run the app with:"
echo "    uvicorn companiond.main:app --host 0.0.0.0 --port 8077 --reload"
