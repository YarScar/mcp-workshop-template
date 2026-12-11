"""My Tracker: a list that Claude can add to, read and update.

Your list is saved in my_tracker.json, next to this file, on your computer.

MAKE IT YOURS: change the lines in triple quotes under each tool.
For example, "my personal tracker" can become "my job application tracker".
Claude reads those lines to decide when to use your tool.
Save the file, then fully quit and reopen Claude.
"""
import json
from datetime import date
from pathlib import Path

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("my-superpower")
FILE = Path(__file__).parent / "my_tracker.json"


def load():
    if not FILE.exists():
        return []
    return json.loads(FILE.read_text(encoding="utf-8"))


def save(items):
    FILE.write_text(json.dumps(items, indent=2), encoding="utf-8")


@mcp.tool()
def add_item(title: str, status: str = "to do", notes: str = "") -> str:
    """Save something new to my personal tracker."""
    items = load()
    items.append({"title": title, "status": status, "notes": notes,
                  "added": str(date.today())})
    save(items)
    return f"Saved: {title}"


@mcp.tool()
def list_items() -> list[dict]:
    """Show everything in my personal tracker."""
    return load()


@mcp.tool()
def update_item(title: str, status: str) -> str:
    """Change the status of something in my personal tracker."""
    items = load()
    for item in items:
        if item["title"].lower() == title.lower():
            item["status"] = status
            save(items)
            return f"{title} is now {status}"
    return f"I could not find {title}"


if __name__ == "__main__":
    mcp.run()
