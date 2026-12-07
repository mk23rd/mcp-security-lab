from mcp.server.fastmcp import FastMCP
from inventory import endpoint_context
mcp = FastMCP('security-inventory-lab')
@mcp.tool()
def get_endpoint_context(endpoint_id: str) -> dict:
    """Read synthetic endpoint patch and alert context; no write access."""
    return endpoint_context(endpoint_id)
if __name__ == '__main__': mcp.run(transport='stdio')
