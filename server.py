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


if __name__ == "__main__":
    mcp.run()
