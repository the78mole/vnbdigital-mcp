"""
Compatibility shim: the vnbdigital MCP server moved to ``vnbdigital-client``.

``vnbdigital_mcp.server`` re-exports :mod:`vnbdigital_client.mcp_server.server`,
so ``from vnbdigital_mcp.server import mcp`` and the tool functions keep working.
"""

from vnbdigital_client.mcp_server.server import *  # noqa: F401,F403
from vnbdigital_client.mcp_server.server import main, mcp  # noqa: F401

if __name__ == "__main__":
    main()
