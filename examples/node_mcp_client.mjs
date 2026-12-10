// Zero-dependency Node 18+ client example for StreamCraft Japan Gov & Law MCP
const MCP_URL = "https://fortune-linebot-rrwjs5trvq-an.a.run.app/mcp";

async function callMcp(method, params, id = 1) {
  const res = await fetch(MCP_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ jsonrpc: "2.0", id, method, params }),
  });
  return res.json();
}

const list = await callMcp("tools/list", {}, 1);
console.log("Tools:", list.result.tools.map((t) => t.name));
const subs = await callMcp("tools/call", { name: "search_japan_subsidies", arguments: { q: "DX", limit: 3 } }, 2);
console.log(JSON.stringify(subs.result.structuredContent, null, 2));
