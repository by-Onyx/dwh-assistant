"""Expose the first lab's DWH tools over MCP stdio."""
from mcp.server.fastmcp import FastMCP

from .practicum.tools import dispatch

server = FastMCP("dwh-practicum")


@server.tool()
def catalog(table: str) -> dict:
    """Return one teaching table or the entire catalog (all)."""
    return dispatch("catalog", {"table": table})


@server.tool()
def rules(topic: str) -> dict:
    """Read DWH guidance, e.g. requirements, modeling, inventory, quality or etl."""
    return dispatch("rules", {"topic": topic})


@server.tool()
def check_design(design: dict) -> dict:
    """Check a design with grain, facts and dimensions."""
    return dispatch("check_design", {"design": design})


if __name__ == "__main__":
    server.run(transport="stdio")
