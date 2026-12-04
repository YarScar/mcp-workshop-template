# MCP Workshop: Give Claude a Superpower

In about two hours you will build your own **MCP server**: a small program that gives the Claude app a new ability, like searching your notes or reading a dataset. No coding experience is needed. Every step below says exactly what to do and what you should see.

**Stuck at any point?** Jump to [Get help from Claude](#get-help-from-claude) or the [troubleshooting table](#stuck-try-this-first).

## Contents

1. [Words you'll see](#words-youll-see)
2. [Before you start](#before-you-start)
3. [Step 1: Open a terminal](#step-1-open-a-terminal)
4. [Step 2: Get the starter project](#step-2-get-the-starter-project)
5. [Step 3: Look at your server](#step-3-look-at-your-server)
6. [Step 4: Test it](#step-4-test-it)
7. [Step 5: Connect it to Claude](#step-5-connect-it-to-claude)
8. [Step 6: Give it data](#step-6-give-it-data)
9. [Step 7: Choose 2 datasets](#step-7-choose-2-datasets)
10. [Step 8: Build your superpower](#step-8-build-your-superpower)
11. [Step 9: Show it off](#step-9-show-it-off)
12. [Checkpoint branches](#checkpoint-branches)
13. [Stuck? Try this first](#stuck-try-this-first)
14. [Get help from Claude](#get-help-from-claude)
15. [AI safety: what not to do](#ai-safety-what-not-to-do)

## Words you'll see

| Word | Plain-English meaning |
| --- | --- |
| **MCP** | Model Context Protocol. A standard "plug" that lets Claude use your tools and data. |
| **MCP server** | A small program you run that offers tools to Claude. You build one today. |
| **Tool** | One thing Claude can ask your server to do, like "list the files" or "search the notes." |
| **Terminal** | A window where you type commands instead of clicking. |
| **Command** | A line you type in the terminal, then press Enter. |
| **Repo** | Short for repository: a folder of project files stored on GitHub. |
| **Clone** | Copy a repo from GitHub onto your computer. |
| **uv** | A tool that installs Python and the project's pieces for you. |

## Before you start

You need these installed. If you skipped any, do it now. It takes about 15 minutes.

| Tool | What it's for | Where to get it |
| --- | --- | --- |
| **Claude desktop app** (signed in) | The AI app we connect to | claude.com/download |
| **GitHub account** (free) | Where the starter files live | github.com |
| **Git** | Copies the starter files to your computer | git-scm.com |
| **Node.js** (choose the "LTS" version) | Runs the test page in Step 4 | nodejs.org |
| **uv** | Sets up Python and everything else | Commands below |
| **Visual Studio Code** (optional, recommended) | A friendly editor for `server.py` | code.visualstudio.com |

**Install uv.** Open a terminal (see Step 1 if you don't know how), paste the line for your computer, and press Enter.

Windows (PowerShell):

```
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Mac or Linux:

```
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Check that everything worked.** Close your terminal, open a new one, and run these three commands one at a time:

```
git --version
node --version
uv --version
```

You should see a version number after each, like `git version 2.45.0`. If one says "not found" or "not recognized", close and reopen the terminal and try again. If it still fails, see [troubleshooting](#stuck-try-this-first).

**No laptop, or can't install anything?** Pair up with a neighbor and build together. You can also open this repo in a GitHub Codespace (a coding environment in your browser) to build and test. A Codespace cannot connect to the Claude desktop app, so pair up with someone for Step 5.

## Step 1: Open a terminal

- **Windows:** press the Windows key, type `PowerShell`, press Enter.
- **Mac:** press Cmd and Space, type `Terminal`, press Enter.

You'll see a window with a blinking cursor. That's where you paste commands. After you paste a command, press **Enter** and wait for it to finish (you'll see a new prompt line) before pasting the next one.

## Step 2: Get the starter project

Paste these three commands, one at a time:

```
git clone https://github.com/YarScar/mcp-workshop-template
```

This copies the project into a new folder called `mcp-workshop-template`, inside the folder your terminal is currently in.

```
cd mcp-workshop-template
```

`cd` means "change directory." You are now "inside" the project folder.

```
uv sync
```

This installs everything the project needs. It may take a minute.

**You should see:** `uv sync` finishes with no red error text. Warnings are fine.

**Open the folder in an editor.** If you installed Visual Studio Code, run `code .` (the dot matters). Otherwise open the `mcp-workshop-template` folder in your file explorer and open `server.py` with Notepad (Windows) or any plain-text editor.

## Step 3: Look at your server

Open `server.py`. It's short:

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("my-superpower")


@mcp.tool()
def say_hello(name: str) -> str:
    """Say hello to someone."""
    return f"Hello {name}!"


if __name__ == "__main__":
    mcp.run()
```

What each part does:

- `FastMCP("my-superpower")` creates your server and gives it a name.
- `@mcp.tool()` turns the function underneath into a tool Claude can call.
- `def say_hello(name: str) -> str:` is the tool itself. It takes a name and returns a greeting.
- The line in triple quotes is the **docstring**. Claude reads it to decide when to use your tool, so write it clearly.

Nothing to type yet. Just read it.

## Step 4: Test it

Before involving Claude, try your tool in a test page called the MCP Inspector. In your terminal (still inside the project folder):

```
uv run mcp dev server.py
```

Your web browser should open with the Inspector. If it doesn't, copy the link starting with `http://` that the terminal printed and paste it into your browser.

1. Click **Connect**.
2. Open the **Tools** tab and click **List Tools**.
3. Click **say_hello**, type your name in the box, and click **Run Tool**.

**You should see:** `Hello` followed by your name in the result.

When you're done, go back to the terminal and press **Ctrl+C** to stop it.

**If `uv run mcp dev` fails** (some work and school laptops block it), use this instead:

```
npx @modelcontextprotocol/inspector uv run server.py
```

## Step 5: Connect it to Claude

There are two ways. Try Option A first. If it doesn't work, use Option B.

### Option A: one command

```
uv run mcp install server.py --with "mcp[cli]<2"
```

The `--with` part keeps Claude on the same version of the MCP toolkit this project uses. Without it, Claude could start your server with a newer version that has renamed things, and your server would fail to load.

### Option B: edit Claude's settings by hand

1. In the Claude desktop app, open **Settings**, then **Developer**, then click **Edit Config**. A file called `claude_desktop_config.json` appears. Open it in a text editor.
2. Paste in the block below. Replace the folder path with the full path to *your* `mcp-workshop-template` folder. To find it, run `pwd` (Mac) or `Get-Location` (Windows) in your terminal while inside the folder.

```json
{
  "mcpServers": {
    "my-superpower": {
      "command": "uv",
      "args": ["--directory", "/full/path/to/mcp-workshop-template", "run", "server.py"]
    }
  }
}
```

On Windows, write the path with double backslashes, like `C:\\Users\\yourname\\mcp-workshop-template`.

If the file already contains other servers, add `"my-superpower": { ... }` inside the existing `mcpServers` section instead of replacing everything.

### Then, either way

1. **Fully quit** the Claude app. Closing the window is not enough: on Windows, right-click the Claude icon in the system tray and choose Quit; on Mac, press Cmd+Q.
2. Open Claude again and start a **new chat**.
3. Type: `Use the say_hello tool to greet me.`
4. Claude will ask permission to use your tool. Read it and click **Allow**.

**You should see:** Claude calls `say_hello` and replies with a greeting. You can also check that `my-superpower` appears in the tools menu near the chat box (the exact look depends on your version of the app).

You just gave Claude its first superpower.

## Step 6: Give it data

The `data/` folder has six made-up datasets. Everything in them is invented.

| File | What's inside |
| --- | --- |
| `meetings.json` | 20 team meetings with dates, attendees and topics |
| `notes.json` | Messy notes from those meetings (`meeting_id` links to `meetings.json`) |
| `tasks.json` | A Trello-style board: cards, owners, status |
| `septa_delays.json` | Made-up transit delays by line and day |
| `cheesesteaks.json` | Made-up spots with prices, ratings and hot takes |
| `wawa_vs_sheetz.json` | The great debate, scored by category |

Now teach your server to read them. In `server.py`:

1. Add this line at the very top, above `from mcp.server.fastmcp import FastMCP`:

```python
from pathlib import Path
```

2. Add this line just below `mcp = FastMCP("my-superpower")`:

```python
DATA = Path(__file__).parent / "data"
```

3. Paste these two tools below `say_hello` and above the `if __name__` line:

```python
@mcp.tool()
def list_datasets() -> list[str]:
    """List the dataset files Claude can read."""
    return [p.name for p in DATA.glob("*.json")]


@mcp.tool()
def read_dataset(name: str) -> str:
    """Read one dataset file by name."""
    return (DATA / Path(name).name).read_text(encoding="utf-8")
```

4. Save the file, then **fully quit and reopen Claude** (Claude loads your server only when it starts).
5. In a new chat, ask: `What datasets do you have? Summarize the meetings.`

**You should see:** Claude lists the six files, then reads `meetings.json` and summarizes it.

`Path(name).name` keeps Claude inside the `data` folder so it can't read other files on your computer.

Want to skip typing? Run `git checkout -f step-6` to load the finished code. This replaces your current `server.py`.

## Step 7: Choose 2 datasets

You only get two. With a partner, decide which two datasets your superpower will use, and be ready to say why. Ask yourselves:

- What question do I want Claude to be able to answer?
- Which data actually holds the answer?
- Do I need data that says *what* happened, or data that explains *why*?

Example: meetings plus notes makes a "What did we decide?" superpower.

## Step 8: Build your superpower

**Plan first.** Fill this in with your partner before writing code:

| Fill in | Example |
| --- | --- |
| Server name | Meeting Detective |
| Superpower in one sentence | Finds decisions hidden in meeting notes |
| Your 2 datasets | `meetings.json` and `notes.json` |
| Tool name | `find_in_notes(keyword)` |
| A question to ask Claude | "What did we decide about the budget?" |

**Then build.** Here is an example tool that searches the notes for a keyword. Add `import json` at the very top of `server.py`, and paste this tool above the `if __name__` line:

```python
@mcp.tool()
def find_in_notes(keyword: str) -> list[str]:
    """Find notes that mention a keyword.
    Use this when asked what was said or
    decided about a topic."""
    notes = json.loads((DATA / "notes.json").read_text(encoding="utf-8"))
    return [n["text"] for n in notes
            if keyword.lower() in n["text"].lower()]
```

Then save, fully quit and reopen Claude, and ask: `What did we decide about the budget?`

Now make it yours. Change the name, point it at your own two datasets, and write your own question. Tips:

1. Name tools like verbs: `find_`, `list_`, `count_`.
2. Write the docstring like you're briefing a new teammate. Claude decides when to use your tool from it.
3. Return small, clean results, not whole files.
4. Restart Claude after every change.

Open a data file to see its field names (like `text`, `rating`, `owner`) so your code uses the right ones. Or just ask Claude: `Here's my server.py and a data file. Help me write a tool that does X.`

**Bonus rounds:** add a second tool that combines your two datasets, add a reusable prompt with `@mcp.prompt()`, or give your server a personality through its name and docstrings.

For a finished example, run `git checkout -f step-8`.

## Step 9: Show it off

Give a 60-second demo: say your server's name and superpower, type your question to Claude, show the answer, and tell us one choice you made and why.

## Checkpoint branches

Lost? Load the finished code for a step:

```
git checkout -f step-6
```

| Branch | What it has |
| --- | --- |
| `main` and `step-1` to `step-5` | The starting server with `say_hello` |
| `step-6` and `step-7` | Adds `list_datasets` and `read_dataset` |
| `step-8` | Adds an example `find_in_notes` tool |

The `-f` replaces any changes you made to `server.py`. To get back to the start, run `git checkout -f main`. After switching, restart Claude so it loads the new code.

## Stuck? Try this first

| Problem | Try this |
| --- | --- |
| Server missing in Claude | Fully quit Claude (system tray on Windows, Cmd+Q on Mac), reopen it, start a **new chat**. |
| `uv` (or `git`, `node`) not found | Close the terminal, open a new one, try again. On Windows, if it still fails, restart your computer. |
| `uv run mcp dev` is blocked or fails | Use `npx @modelcontextprotocol/inspector uv run server.py` instead. |
| Red error text | Read the last few lines. Paste them into Claude and ask what they mean. |
| `No module named mcp.server.fastmcp` | You have the newest toolkit. Run `uv sync` inside the project folder, and use the `--with "mcp[cli]<2"` install command. |
| Claude ignores your tool | Make the docstring clearer, or name the tool in your prompt, like "Use the find_in_notes tool." |
| Changed code, nothing changed | Fully quit and reopen Claude. It only loads your server at startup. |
| Edit Config file looks different | Add your server inside the existing `mcpServers` section. Don't delete other entries. |
| Windows says scripts are blocked | Use the `powershell -ExecutionPolicy ByPass ...` line exactly as written for the uv install. |

Still stuck? Raise your hand, put up your sticky note, or jump to a [checkpoint](#checkpoint-branches).

## Get help from Claude

This repo is built so Claude can coach you. Open a **new Claude chat**, paste the prompt below, fill in the two brackets, and tell Claude what you see on your screen. Paste any error message too.

```
I'm at an MCP workshop building my first MCP server in Python (MCP SDK version 1, FastMCP, uv). My repo is https://github.com/YarScar/mcp-workshop-template and the steps are in its README. I'm a beginner. Please walk me through one small step at a time, ask me what I see on my screen, and explain any error in plain English. I'm on [Windows / Mac] and I'm on step [number].
```

Never paste passwords, API keys or real personal information into the chat.

## AI safety: what not to do

Today we use fake data only. If you try this on real data later, read this first.

**Never paste into an AI chat, or connect to an MCP server:**

- Passwords, API keys or tokens
- Social Security numbers, ID numbers, bank or card numbers
- Names, contact details or case notes about clients, participants or students
- Health, immigration, legal or HR records
- Donor, financial or confidential files your organization hasn't approved for AI use

**Be careful when connecting tools:**

- Start with **read-only** tools. Don't give a server the power to delete, send or edit until you trust it.
- Only run MCP servers from sources you trust. A server runs code on your computer, so read what it does.
- Connect **one folder or dataset**, not your whole email, drive or database.
- Read a tool's name and description before you click **Allow**. Don't approve everything on autopilot.
- Text inside a file can contain instructions too. If data tells Claude to do something odd, stop and ask a person.

**Before using real data:**

1. Read your organization's AI use policy, and ask the data owner if you're unsure.
2. Remove identifying details: names, emails, phone numbers, IDs.
3. Start small: one sample file, read-only.
4. Check Claude's output before you share it or act on it. You are responsible for it.
