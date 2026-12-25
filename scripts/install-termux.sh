#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
pkg update -y
pkg install -y python
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python -c "from bridge.security import ensure_config; ensure_config()"
echo 'Install complete. Run: bash scripts/start-termux.sh'
