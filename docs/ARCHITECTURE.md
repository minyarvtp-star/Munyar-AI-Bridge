# Architecture

MCP client -> authenticated HTTPS tunnel -> MCP Streamable HTTP on 127.0.0.1:8766 -> workspace tools.

Read tools access only workspace/. Mutations create a persistent approval job. The local RTL dashboard on 127.0.0.1:8765 authenticates with a separate admin token. Only after an explicit human approval does the worker write a file or run a command from a strict executable allowlist.

Security boundaries: no root assumed; no public dashboard; no shell execution; workspace path validation; separate bearer tokens. This is an early release and should receive a security review before handling sensitive files.
