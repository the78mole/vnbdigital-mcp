"""Tests for the vnbdigital-mcp compatibility shim.

The server and its tool tests live in vnbdigital-client; here we only check
that the old entry point and import path still reach it.
"""

from unittest.mock import patch

import pytest
from vnbdigital_client.mcp_server import server as upstream

import vnbdigital_mcp.server as shim


@pytest.fixture
def anyio_backend():
    return "asyncio"


def test_main_prints_notice_and_starts_client_server(capsys):
    with patch("vnbdigital_mcp.server._client_main") as client_main:
        shim.main()
    client_main.assert_called_once_with()
    captured = capsys.readouterr()
    assert "vnbdigital-client[mcp]" in captured.err
    assert captured.out == ""  # stdout is the MCP stdio channel


def test_client_main_is_the_upstream_entry_point():
    assert shim._client_main is upstream.main


def test_server_instance_is_shared():
    assert shim.mcp is upstream.mcp


def test_tool_functions_are_reexported():
    assert shim.get_operator is upstream.get_operator
    assert shim.get_operator_area is upstream.get_operator_area


@pytest.mark.anyio
async def test_tools_are_registered():
    names = {t.name for t in await shim.mcp.list_tools()}
    assert {"get_operator", "get_operator_area", "bdew_lookup_by_market_code"} <= names
