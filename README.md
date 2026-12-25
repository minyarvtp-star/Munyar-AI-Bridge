# Munyar AI Bridge

Privacy-first, approval-gated MCP bridge for Android Termux. Arabic RTL dashboard, workspace file tools, staged file writes and allowlisted command requests.

No OpenAI API key is required: this project does not call the OpenAI API. MCP is a tool-integration protocol, not model access. Connecting to ChatGPT requires an account/client that supports custom remote MCP servers.

## Install in Termux

    pkg update -y && pkg install -y git python
    git clone https://github.com/minyarvtp-star/Munyar-AI-Bridge.git
    cd Munyar-AI-Bridge
    bash scripts/install-termux.sh
    bash scripts/start-termux.sh

Dashboard: http://127.0.0.1:8765
MCP: http://127.0.0.1:8766/mcp

Keep data/.env private. Expose only MCP through an authenticated HTTPS tunnel; never expose the dashboard publicly. Files are confined to workspace/ and changes require manual dashboard approval.

MIT License.
