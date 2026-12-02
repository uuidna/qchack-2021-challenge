"""Minimal MCP Streamable HTTP client for https://qpu.uuidna.com/api/mcp."""

from __future__ import annotations

import json
import os
import ssl
import urllib.error
import urllib.request
from typing import Any

DEFAULT_ENDPOINT = "https://qpu.uuidna.com/api/mcp"
USER_AGENT = "uuidna-qpu-adapter/1.0"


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


def call_tool(name: str, arguments: dict[str, Any] | None = None, *, endpoint: str | None = None, timeout: float = 30.0) -> dict[str, Any]:
    """Call an MCP tool on qpu.uuidna.com and return structuredContent with _meta."""
    url = endpoint or os.environ.get("QPU_MCP_URL", DEFAULT_ENDPOINT)
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": name, "arguments": arguments or {}},
    }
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
        raise RuntimeError(f"MCP HTTP {exc.code} calling {name}: {detail}") from exc

    envelope = _parse_mcp_payload(raw)
    if "error" in envelope:
        raise RuntimeError(f"MCP JSON-RPC error calling {name}: {envelope['error']}")
    result = envelope.get("result", {})
    if result.get("isError"):
        raise RuntimeError(f"MCP tool error calling {name}: {result.get('content')}")
    return {
        "structuredContent": result.get("structuredContent", {}),
        "meta": result.get("_meta", {}),
    }
