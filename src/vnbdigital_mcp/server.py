"""
Compatibility shim: the vnbdigital MCP server moved to ``vnbdigital-client``.

``vnbdigital_mcp.server`` re-exports :mod:`vnbdigital_client.mcp_server.server`,
so ``from vnbdigital_mcp.server import mcp`` and the tool functions keep working.
"""

import sys

from vnbdigital_client.mcp_server.server import *  # noqa: F401,F403
from vnbdigital_client.mcp_server.server import main as _client_main
from vnbdigital_client.mcp_server.server import mcp  # noqa: F401

MOVED_NOTICE = (
    "vnbdigital-mcp has moved to vnbdigital-client. "
    'Use: uvx --from "vnbdigital-client[mcp]" vnbdigital-mcp '
    "(https://github.com/the78mole/vnbdigital-client/blob/main/docs/mcp.md)"
)


def main() -> None:
    """Print a hint about the new package to stderr, then start the server."""
    print(MOVED_NOTICE, file=sys.stderr)
    _client_main()


if __name__ == "__main__":
    main()
