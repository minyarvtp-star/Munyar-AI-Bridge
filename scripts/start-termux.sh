#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
source .venv/bin/activate
python -c "from bridge.security import ensure_config; ensure_config()"
python -m uvicorn bridge.control_api:app --host 127.0.0.1 --port 8765 &
CONTROL_PID=$!
python -m bridge.mcp_server &
MCP_PID=$!
trap 'kill "$CONTROL_PID" "$MCP_PID" 2>/dev/null || true' EXIT INT TERM
echo 'Dashboard: http://127.0.0.1:8765'
echo 'MCP: http://127.0.0.1:8766/mcp'
wait
