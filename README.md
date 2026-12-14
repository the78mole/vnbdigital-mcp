# vnbdigital-mcp

[![PyPI](https://img.shields.io/pypi/v/vnbdigital-mcp)](https://pypi.org/project/vnbdigital-mcp/) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://pypi.org/project/vnbdigital-mcp/) [![Publish](https://github.com/the78mole/vnbdigital-mcp/actions/workflows/publish.yml/badge.svg)](https://github.com/the78mole/vnbdigital-mcp/actions/workflows/publish.yml)
[![GitHub issues](https://img.shields.io/github/issues/the78mole/vnbdigital-mcp)](https://github.com/the78mole/vnbdigital-mcp/issues) [![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE) [![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv) [![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

MCP server for the [vnbdigital.de](https://www.vnbdigital.de) database of German
distribution grid operators (Verteilnetzbetreiber, VNB) and the BDEW code register.

> **The server has moved into [vnbdigital-client](https://github.com/the78mole/vnbdigital-client).**
> It is now the optional extra `mcp` there, with the same `vnbdigital-mcp` command,
> the same tools and two new ones for service areas as GeoJSON
> (`get_operator_area`, `get_postcode_area`). Documentation:
> [docs/mcp.md](https://github.com/the78mole/vnbdigital-client/blob/main/docs/mcp.md).
>
> This package is now a thin shim that depends on `vnbdigital-client[mcp]`, so
> existing setups with `uvx vnbdigital-mcp` keep working. New setups can use
> `uvx --from "vnbdigital-client[mcp]" vnbdigital-mcp` directly.

## Usage

```json
{
  "servers": {
    "vnbdigital": {
      "command": "bash",
      "args": ["-l", "-c", "uvx vnbdigital-mcp"]
    }
  }
}
```

`from vnbdigital_mcp.server import mcp` still works and returns the server object
from `vnbdigital_client.mcp_server.server`.

Issues and pull requests for the server go to
[vnbdigital-client](https://github.com/the78mole/vnbdigital-client/issues).

## License

MIT
