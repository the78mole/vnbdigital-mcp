# ⚠️ This project has moved to vnbdigital-client

[![PyPI](https://img.shields.io/pypi/v/vnbdigital-mcp)](https://pypi.org/project/vnbdigital-mcp/) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://pypi.org/project/vnbdigital-mcp/) [![Publish](https://github.com/the78mole/vnbdigital-mcp/actions/workflows/publish.yml/badge.svg)](https://github.com/the78mole/vnbdigital-mcp/actions/workflows/publish.yml)
[![GitHub issues](https://img.shields.io/github/issues/the78mole/vnbdigital-mcp)](https://github.com/the78mole/vnbdigital-mcp/issues) [![License: MIT](https://img.shields.io/badge/license-MIT-blue)](https://github.com/the78mole/vnbdigital-mcp/blob/main/LICENSE) [![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv) [![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

> ## 👉 The vnbdigital MCP server now lives in [**vnbdigital-client**](https://github.com/the78mole/vnbdigital-client) as the optional extra `mcp`.
>
> **New installation:**
>
> ```bash
> uvx --from "vnbdigital-client[mcp]" vnbdigital-mcp
> ```
>
> - PyPI: <https://pypi.org/project/vnbdigital-client/>
> - Documentation: <https://github.com/the78mole/vnbdigital-client/blob/main/docs/mcp.md>
> - Issues: <https://github.com/the78mole/vnbdigital-client/issues>
>
> This repository is archived and receives no further updates.

## What this package still does

`vnbdigital-mcp` is now only a thin compatibility shim: it depends on
`vnbdigital-client[mcp]` and starts the same server, so existing setups with
`uvx vnbdigital-mcp` keep working. `from vnbdigital_mcp.server import mcp` still
returns the server object from `vnbdigital_client.mcp_server.server`.

The server in vnbdigital-client has the same tools as before, plus
`get_operator_area` and `get_postcode_area` for service areas as GeoJSON.

## Switching your configuration

Replace `vnbdigital-mcp` with `--from "vnbdigital-client[mcp]" vnbdigital-mcp`, for example:

```json
{
  "mcpServers": {
    "vnbdigital": {
      "command": "uvx",
      "args": ["--from", "vnbdigital-client[mcp]@latest", "vnbdigital-mcp"]
    }
  }
}
```

If your MCP host does not see `uvx` on its `PATH` (common for desktop apps), use the
absolute path (e.g. `~/.local/bin/uvx`) as `command`, or start it through a login shell:
`"command": "bash", "args": ["-lc", "uvx --from 'vnbdigital-client[mcp]@latest' vnbdigital-mcp"]`.

## License

MIT
