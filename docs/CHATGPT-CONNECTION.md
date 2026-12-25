# ChatGPT connection

Munyar AI Bridge speaks MCP and does not call the OpenAI API. It therefore does not need an OpenAI API key.

To use it with ChatGPT, the user's ChatGPT plan, workspace policy, and client surface must support custom remote MCP servers. Availability is not universal and may be limited to ChatGPT web for eligible plans. This repository cannot bypass account restrictions or provide access to a ChatGPT model.

1. Start the service locally.
2. Expose only port 8766 through an authenticated HTTPS tunnel.
3. Configure the remote MCP URL ending in /mcp.
4. Supply the MUNYAR_MCP_TOKEN as a Bearer credential.
5. Keep the dashboard private on 127.0.0.1:8765.
6. Test read-only tools first; mutations are staged and require local human approval.
