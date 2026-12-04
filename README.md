# MCP Workshop: Give Claude a Superpower

Build your first MCP server in about two hours. This repo is the starting point; the slides walk you through each step.

## What you need

- The **Claude desktop app**, signed in
- A **GitHub** account
- **Git**
- **Node.js** (the step 4 test page, the MCP Inspector, needs it)
- **uv** (runs Python for you)
  - Windows (PowerShell): `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
  - Mac or Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`

No laptop or can't install anything? Pair up with a neighbor, or open this repo in a GitHub Codespace to build and test in your browser. (A Codespace can't connect to the Claude desktop app, so pair up for the connection step.)

## The steps

1. **Get ready.** Install the tools above.
2. **Get the template.**
   ```
   git clone https://github.com/YarScar/mcp-workshop-template.git
   cd mcp-workshop-template
   uv sync
   ```
3. **Meet your server.** Open `server.py`. It has one tool, `say_hello`.
4. **Test it.** `uv run mcp dev server.py`, open the link it prints, click Connect, then Tools, List Tools, and run `say_hello`.
5. **Connect to Claude.** `uv run mcp install server.py --with "mcp[cli]<2"`, fully quit and reopen Claude, start a new chat, and ask: "Use the say_hello tool to greet me."
   (Why the `--with` part? This template uses the MCP Python SDK version 1. Without it, Claude starts your server with the newest SDK, version 2, which renamed `FastMCP`, and your server would fail to load.)
6. **Give it data.** Add the data tools from the slides (or `git checkout step-6`). Ask Claude what datasets it has.
7. **Choose 2 datasets.** Decide which two you want your superpower to use, and why.
8. **Build your superpower.** Write your own tool. See `step-8` for an example (`find_in_notes`).
9. **Show it off.** 60-second demos!

## Datasets (all fake)

| File | What's inside |
| --- | --- |
| `meetings.json` | 20 team meetings with dates, attendees and topics |
| `notes.json` | Messy notes from those meetings (`meeting_id` links to `meetings.json`) |
| `tasks.json` | A Trello-style board: cards, owners, status |
| `septa_delays.json` | Made-up transit delays by line and day |
| `cheesesteaks.json` | Made-up spots with prices, ratings and hot takes |
| `wawa_vs_sheetz.json` | The great debate, scored by category |

All names, numbers and events are invented. Nothing here is real data.

## Checkpoint branches

Lost? Jump to the finished code for a step:

```
git checkout step-6
```

Branches `step-1` to `step-5` match the starting template, `step-6` and `step-7` add the data tools, and `step-8` adds an example custom tool. Use `git checkout main` to get back to the starting point. Heads up: switching branches replaces your local changes to `server.py`, so commit or copy your work first.

## If `mcp install` doesn't work

In Claude, open Settings, then Developer, then Edit Config, and add this (use your own full folder path; on Windows use double backslashes):

```json
{
  "mcpServers": {
    "my-superpower": {
      "command": "uv",
      "args": ["--directory", "/full/path/to/this-folder", "run", "server.py"]
    }
  }
}
```

Save, fully quit Claude, and reopen it.

## Stuck? Ask Claude

This repo is built so Claude can help you. Open a new Claude chat, paste the prompt below, then tell Claude which step you're on and what you see.

```
I'm at an MCP workshop building my first MCP server in Python with the MCP SDK version 1 (FastMCP) and uv. My repo is https://github.com/YarScar/mcp-workshop-template and the steps are in its README. I'm a beginner. Please walk me through one small step at a time, ask me what I see on my screen, and explain any error in plain English. I'm on [Windows / Mac] and I'm on step [number].
```

## Stuck? Quick fixes

| Problem | Try this |
| --- | --- |
| Server missing in Claude | Fully quit Claude, reopen it, start a new chat |
| `uv` not found | Close and reopen your terminal, then run `uv --version` |
| Red error text | Read the last line, paste it into Claude and ask what it means |
| Claude ignores your tool | Make the docstring clearer, or name the tool in your prompt |
| Changed code, nothing changed | Restart Claude. It loads your server at startup |

## Keep it safe

Stick to the fake data today. Only connect data you're comfortable with Claude seeing, and read what a tool does before you approve it.
