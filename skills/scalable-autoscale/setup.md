# Setup on this machine

The stage files name roles (Scalable connection, run folder, photo uploads, issue report). This file says what fills each role. To run scalable-autoscale with other tools, replace this file only.

- **Scalable connection:** the Scalable MCP, signed in to the workspace the products belong to. Check with `claude mcp list`. When it is missing, ask the operator to run `claude mcp add --transport http scalable https://scalable.so/api/mcp`, then `/mcp` to sign in, and to start a new session. Never ask for a password or token in the chat.
- **Run folder:** `~/Documents/scalable-autoscale/<YYYY-MM-DD-HHMM>-<slug>/`. Always a new folder per run.
- **Photo uploads:** add local source photos and crops through the MCP's own upload, as the guide's photo topic describes (signed upload links, then confirm). A photo that already has a public https link may be added by that link.
- **Asset board:** a static HTML file in the run folder (`asset-board.html`) that links the local files. Open it in the browser for the operator. It stays on this computer.
- **Repo rules:** when the working repo has an `AGENTS.md` or `CLAUDE.md`, its rules apply at 3 points: its product rules (which products may be changed) in stage 1, its sharing rules (no real, identifiable people) before every upload in stage 3, and its public-asset rules (disclaimer line, no real people, claims) as review checks in stage 6.
- **Issue report:** at the end, group the logged MCP events by root cause and write them as a short list in `run.md` (what happened, the tool, the cost in time or credits). Offer it to the operator to send to Scalable support at support@scalable.so. Send nothing yourself.
