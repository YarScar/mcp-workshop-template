# Give Claude a Superpower

Build **My Tracker**: a small MCP server that lets Claude keep a list for you. Job applications, assignments, books, anything. It stays on your computer and you can keep using it after today.

## What you need

1. **Claude desktop app**, signed in: https://claude.com/download
2. **VS Code** (or any plain-text editor): https://code.visualstudio.com
3. **uv**: paste one line into your terminal, then close and reopen the terminal.

Windows (PowerShell):

```
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Mac:

```
curl -LsSf https://astral.sh/uv/install.sh | sh
```

4. **This project:** click the green **Code** button, then **Download ZIP**, then unzip it. You do not need Git or a GitHub account.

## Steps

**1. Open the folder.** In VS Code choose **File → Open Folder** and pick `mcp-workshop-template-main` (the one with `server.py` inside).

**2. Install the pieces.** Choose **Terminal → New Terminal** and run:

```
uv sync
```

**3. Connect it to Claude.**

```
uv run mcp install server.py --with "mcp[cli]<2"
```

**4. Restart Claude.** Fully quit it (system tray → Quit on Windows, Cmd+Q on Mac), reopen, and start a new chat.

**5. Use it.** Click **Allow** when Claude asks.

- `Add to my tracker: finish my resume`
- `What is on my tracker?`
- `Mark finish my resume as done`

**6. Make it yours.** In `server.py`, change the lines in triple quotes to say what you track, for example "my job application tracker". Save, then restart Claude.

**Finished early?** Ask Claude: `Here is my server.py. Help me add a due date to each item.`

Keep the folder where it is. If you move it, run step 3 again.

## Stuck?

| Problem | Try this |
| --- | --- |
| `uv` not found | Close the terminal and open a new one. |
| Server missing in Claude | Fully quit Claude, reopen, start a new chat. |
| Still missing | Connect by hand (below). |
| Changed code, nothing changed | Save the file, then fully restart Claude. |
| Red error text | Paste the last few lines into Claude and ask what they mean. |

### Connect by hand

In Claude, open **Settings → Developer → Edit Config** and add this, using your folder's full path:

```json
{
  "mcpServers": {
    "my-superpower": {
      "command": "uv",
      "args": ["--directory", "/full/path/to/mcp-workshop-template-main", "run", "server.py"]
    }
  }
}
```

On Windows, use double backslashes in the path. If the file already lists other servers, add `my-superpower` inside the existing `mcpServers` section.

Some Windows installs read this file from a different folder: `%LOCALAPPDATA%\Packages\Claude_...\LocalCache\Roaming\Claude\`.

## Stay safe

Track your own everyday things. Do not save passwords, ID or card numbers, health details, or anything about clients, students or your workplace. The list is stored on your computer, but Claude reads it when you ask about it.
