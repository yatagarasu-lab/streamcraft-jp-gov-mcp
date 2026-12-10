#!/usr/bin/env python3
"""Zero-dependency Python client example for StreamCraft Japan Gov & Law MCP."""
import json
import urllib.request

MCP_URL = "https://fortune-linebot-rrwjs5trvq-an.a.run.app/mcp"

def call_mcp(method: str, params: dict, req_id: int = 1) -> dict:
    payload = json.dumps({"jsonrpc": "2.0", "id": req_id, "method": method, "params": params}).encode("utf-8")
    req = urllib.request.Request(MCP_URL, data=payload, headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))

if __name__ == "__main__":
    tools = call_mcp("tools/list", {}, 1)
    print("Tools:", [t["name"] for t in tools["result"]["tools"]])
    law = call_mcp("tools/call", {"name": "search_japan_laws_egov", "arguments": {"q": "労働安全衛生法", "limit": 2}}, 2)
    print(json.dumps(law["result"]["structuredContent"], ensure_ascii=False, indent=2))
