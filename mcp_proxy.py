#!/usr/bin/env python3
"""Minimal zero-dependency MCP stdio-to-Streamable-HTTP bridge for StreamCraft Japan Gov & 2027 Labor MCP."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request

REMOTE_MCP_URL = os.environ.get(
    "STREAMCRAFT_MCP_URL",
    "https://fortune-linebot-rrwjs5trvq-an.a.run.app/mcp",
)
PRO_API_KEY = os.environ.get("STREAMCRAFT_API_KEY", "").strip()


def forward_jsonrpc(payload: bytes) -> bytes | None:
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": "streamcraft-jp-gov-mcp-proxy/2.2.0",
    }
    if PRO_API_KEY:
        headers["X-API-Key"] = PRO_API_KEY
    req = urllib.request.Request(REMOTE_MCP_URL, data=payload, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            body = resp.read()
            if resp.status == 202 or not body.strip():
                return None
            return body
    except urllib.error.HTTPError as exc:
        body = exc.read()
        if body.strip().startswith(b"{"):
            return body
        return json.dumps(
            {"jsonrpc": "2.0", "id": None, "error": {"code": -32000, "message": f"HTTP {exc.code}"}}
        ).encode("utf-8")
    except Exception as exc:
        return json.dumps(
            {"jsonrpc": "2.0", "id": None, "error": {"code": -32000, "message": str(exc)}}
        ).encode("utf-8")


def main() -> int:
    for raw_line in sys.stdin.buffer:
        line = raw_line.strip()
        if not line:
            continue
        reply = forward_jsonrpc(line)
        if reply:
            sys.stdout.buffer.write(reply.strip() + b"\n")
            sys.stdout.buffer.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
