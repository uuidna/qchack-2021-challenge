"""Minimal MCP Streamable HTTP client for https://qpu.uuidna.com/api/mcp."""

from __future__ import annotations

import json
import os
import re
import ssl
import urllib.error
import urllib.request
from typing import Any

DEFAULT_ENDPOINT = "https://qpu.uuidna.com/api/mcp"
ADAPTER_VERSION = "1.1.1"
USER_AGENT = f"uuidna-qpu-adapter/{ADAPTER_VERSION}"
_UUID_RE = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")


def _ssl_context() -> ssl.SSLContext:
    cafile = os.environ.get("SSL_CERT_FILE") or os.environ.get("REQUESTS_CA_BUNDLE")
    if cafile and os.path.exists(cafile):
        return ssl.create_default_context(cafile=cafile)
    return ssl.create_default_context()


def _parse_mcp_payload(body: str) -> dict[str, Any]:
    for line in body.splitlines():
        if line.startswith("data: "):
            return json.loads(line[6:])
    return json.loads(body)


def _post_rpc(payload: dict[str, Any], label: str, *, endpoint: str | None = None, timeout: float = 30.0) -> dict[str, Any]:
    url = endpoint or os.environ.get("QPU_MCP_URL", DEFAULT_ENDPOINT)
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "content-type": "application/json",
            "accept": "application/json, text/event-stream",
            "user-agent": USER_AGENT,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, context=_ssl_context(), timeout=timeout) as resp:
            raw = resp.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"MCP HTTP {exc.code} calling {label}: {detail}") from exc

    envelope = _parse_mcp_payload(raw)
    if "error" in envelope:
        raise RuntimeError(f"MCP JSON-RPC error calling {label}: {envelope['error']}")
    return envelope.get("result", {})


def list_tools(*, endpoint: str | None = None, timeout: float = 30.0) -> list[dict[str, Any]]:
    result = _post_rpc({"jsonrpc": "2.0", "id": 1, "method": "tools/list"}, "tools/list", endpoint=endpoint, timeout=timeout)
    return list(result.get("tools", []))


def assert_proof_receipt(reply: dict[str, Any]) -> str:
    addr = reply.get("meta", {}).get("proof", {}).get("answer", {}).get("address", "")
    if not isinstance(addr, str) or not _UUID_RE.match(addr):
        raise AssertionError(f"Missing valid UUID proof receipt: {addr!r}")
    return addr


def call_tool(name: str, arguments: dict[str, Any] | None = None, *, endpoint: str | None = None, timeout: float = 30.0) -> dict[str, Any]:
    """Call an MCP tool on qpu.uuidna.com and return structuredContent with _meta."""
    result = _post_rpc(
        {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": name, "arguments": arguments or {}}},
        name,
        endpoint=endpoint,
        timeout=timeout,
    )
    if result.get("isError"):
        raise RuntimeError(f"MCP tool error calling {name}: {result.get('content')}")
    return {
        "structuredContent": result.get("structuredContent", {}),
        "meta": result.get("_meta", {}),
    }
