import json
from pathlib import Path

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("my-superpower")

DATA = Path(__file__).parent / "data"


@mcp.tool()
def say_hello(name: str) -> str:
    """Say hello to someone."""
    return f"Hello {name}!"


@mcp.tool()
def list_datasets() -> list[str]:
    """List the dataset files Claude can read."""
    return [p.name for p in DATA.glob("*.json")]


@mcp.tool()
def read_dataset(name: str) -> str:
    """Read one dataset file by name."""
    return (DATA / Path(name).name).read_text(encoding="utf-8")


@mcp.tool()
def find_in_notes(keyword: str) -> list[str]:
    """Find notes that mention a keyword.
    Use this when asked what was said or
    decided about a topic."""
    notes = json.loads((DATA / "notes.json").read_text(encoding="utf-8"))
    return [n["text"] for n in notes
            if keyword.lower() in n["text"].lower()]


if __name__ == "__main__":
    mcp.run()
