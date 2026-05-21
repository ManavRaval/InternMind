from mcp.server.fastmcp import FastMCP

from server.tools.read_tools import read_all_logs
from server.tools.write_tools import create_log

# Create MCP server
mcp = FastMCP("InternMind")

@mcp.tool()
def read_all_logs_tool():
    """
    Fetch all internship logs.
    """
    return read_all_logs()


@mcp.tool()
def create_log_tool(
    date: str,
    project_name: str,
    detailed_description: str,
    tools_used: str,
    department: str
):
    """
    Create a new internship log entry.
    """
    return create_log(
        date=date,
        project_name=project_name,
        detailed_description=detailed_description,
        tools_used=tools_used,
        department=department,
    )


if __name__ == "__main__":
    mcp.run(transport="stdio")