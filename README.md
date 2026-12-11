# Japan Gov Subsidies, e-Gov Law API v2 & 2027 Labor Compliance MCP Server

[![MCP Endpoint Live](https://img.shields.io/badge/MCP-Streamable%20HTTP%20Live-10b981)](https://fortune-linebot-rrwjs5trvq-an.a.run.app/en/jp-api)
[![OpenAPI 3.1](https://img.shields.io/badge/OpenAPI-3.1.0-3b82f6)](https://fortune-linebot-rrwjs5trvq-an.a.run.app/api/v1/jp/openapi.json)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![yatagarasu-lab/streamcraft-jp-gov-mcp MCP server](https://glama.ai/mcp/servers/yatagarasu-lab/streamcraft-jp-gov-mcp/badges/score.svg)](https://glama.ai/mcp/servers/yatagarasu-lab/streamcraft-jp-gov-mcp)
[![Japan Gov & e-Gov Law MCP connector](https://glama.ai/mcp/connectors/io.github.yatagarasu-lab/streamcraft-jp-gov-mcp/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.yatagarasu-lab/streamcraft-jp-gov-mcp)

A hosted **Streamable HTTP Model Context Protocol (MCP)** server and REST API giving AI agents (Claude, ChatGPT, Cursor, Codex, custom agents) deterministic, primary-source access to:

1. **Japanese Government Subsidies & Public Tenders (`search_japan_subsidies`)** — Daily-updated Digital Agency **jGrants** & SMEA **KKJ** public dataset (320+ active opportunities) with keyword, industry category, prefecture/ministry, budget limit, and deadline filters.
2. **Digital Agency e-Gov Law API v2 Title Search (`search_japan_laws_egov`)** — Live structured lookup across official Japanese statutes, cabinet orders, and ministerial ordinances (law ID, promulgation date, latest amendment enforcement date, official e-Gov link).
3. **Digital Agency e-Gov Law API v2 Full-Text Clause Search (`search_japan_law_clauses_egov`)** — Live keyword search across statutory provisions with HTML-stripped excerpts.
4. **Japan Jan 1, 2027 Freelance / Solo Contractor Work Injury Report Checker (`check_jp_freelance_injury_report_2027`)** — Deterministic eligibility check under Japan's amended Industrial Safety and Health Act + 13-item electronic filing checklist.
5. **Japan Oct 1, 2027 Social Insurance 36+ Employees Expansion Simulator (`simulate_jp_shakai_hoken_36_2027`)** — Multi-worker cost simulator covering all **47 Japanese prefectures** (2026 Kyokai Kenpo approx. rates + age 40-64 nursing-care add-on), with the JPY 88,000/month wage floor removal (Oct 2026) already reflected, 3-scenario management comparison (including Career Up Grant offset), and Japanese employee notice draft.
6. **Japan Apr 1, 2027 Ikusei-Shuro (育成就労制度) Transfer & Readiness Checker (`check_jp_ikusei_shuro_2027`)** — Deterministic check of voluntary transfer eligibility (1-year / 2-year sector restrictions, basic skill test, Japanese A1/A2 level, unavoidable circumstances) + 10-item employer & supervising-org readiness checklist.

> **Open Beta (`$0` / No API Key Required)** — Connect immediately via Streamable HTTP MCP or OpenAPI 3.1.

---

## Quick Connect (10 Seconds)

### Claude Desktop / Cursor / Claude Code (`mcp.json`)
```json
{
  "mcpServers": {
    "japan-gov-compliance": {
      "type": "http",
      "url": "https://fortune-linebot-rrwjs5trvq-an.a.run.app/mcp"
    }
  }
}
```

### Discovery & OpenAPI 3.1 Endpoints
- **MCP Endpoint**: `POST https://fortune-linebot-rrwjs5trvq-an.a.run.app/mcp`
- **MCP Discovery**: `GET https://fortune-linebot-rrwjs5trvq-an.a.run.app/.well-known/mcp.json`
- **A2A Agent Card**: `GET https://fortune-linebot-rrwjs5trvq-an.a.run.app/.well-known/agent-card.json`
- **OpenAPI 3.1 Spec (ChatGPT Actions)**: `GET https://fortune-linebot-rrwjs5trvq-an.a.run.app/api/v1/jp/openapi.json`
- **Interactive Web & WebMCP Workbench**: [English](https://fortune-linebot-rrwjs5trvq-an.a.run.app/en/jp-api) · [日本語](https://fortune-linebot-rrwjs5trvq-an.a.run.app/jp-api)

### Test with `curl`
```bash
curl -sS -X POST "https://fortune-linebot-rrwjs5trvq-an.a.run.app/mcp" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'
```

### Test Live e-Gov Law Search via MCP
```bash
curl -sS -X POST "https://fortune-linebot-rrwjs5trvq-an.a.run.app/mcp" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"search_japan_laws_egov","arguments":{"q":"労働安全衛生法","limit":3}}}'
```

---

## Available MCP Tools

| Tool Name | Primary Source | Description |
|---|---|---|
| `search_japan_subsidies` | Digital Agency jGrants & SMEA KKJ | Filter 320+ active Japanese public subsidies/tenders by keyword, category, prefecture, max JPY limit, and remaining days. |
| `search_japan_laws_egov` | Digital Agency e-Gov Law API v2 | Live lookup of Japanese statutes and latest amendment enforcement dates. |
| `search_japan_law_clauses_egov` | Digital Agency e-Gov Law API v2 | Live full-text keyword search across official statutory clauses. |
| `check_jp_freelance_injury_report_2027` | MHLW (Effective 2027-01-01) | Check reporting duty for solo contractors / freelancers working at the same site as employees + 13-item checklist. |
| `simulate_jp_shakai_hoken_36_2027` | Japan Pension Service (Effective 2027-10-01) | Multi-worker 47-prefecture employer welfare cost simulator & 3-scenario comparison. |
| `check_jp_ikusei_shuro_2027` | Immigration Services Agency (Effective 2027-04-01) | Check Apr 2027 Ikusei-Shuro transfer eligibility (1-2 yr sector restriction & Japanese level) + 10-item readiness checklist. |

---


## Rate Limits & Commercial Pro API Key (Instant Automated Issuance)

- **Free Tier**: 25 live MCP/REST tool calls per day per IP (Discovery endpoints `initialize`, `tools/list`, `/.well-known/*`, and `/openapi.json` are always unlimited).
- **Commercial Unlimited Pro API Key (`¥4,980 JPY / year` · ~$32 USD)**: [Purchase via Stripe](https://buy.stripe.com/5kQ14oeWreZIf4t6Kpf7i07) — your signed `sc_pro_...` API key is automatically issued immediately on `/thanks`. Pass it via `Authorization: Bearer <key>` or `X-API-Key: <key>`.
- **Glama Live Inspector & Score**: [Browse tools & test online on Glama](https://glama.ai/mcp/connectors/io.github.yatagarasu-lab/streamcraft-jp-gov-mcp)

## Need 100% Offline Payroll Privacy (0 Bytes Sent to Cloud)?

For Japanese SMBs and HR teams who cannot paste real employee names/wages into cloud LLMs, a standalone **100% Offline Single-HTML Pro Workbench** (unlimited CSV bulk import, A4 management meeting printouts, 0 network requests) is available on the [Workbench Portal](https://fortune-linebot-rrwjs5trvq-an.a.run.app/jp-api) with dedicated Japanese 2027 compliance desks: [Jan 2027 Freelance Injury](https://fortune-linebot-rrwjs5trvq-an.a.run.app/freelance-saigai-2027) · [Apr 2027 Ikusei-Shuro](https://fortune-linebot-rrwjs5trvq-an.a.run.app/ikusei-shuro-2027) · [Oct 2027 Social Insurance 36+](https://fortune-linebot-rrwjs5trvq-an.a.run.app/shakai-hoken-2027-36).

## Disclaimer
All legal and social-insurance calculations are informational decision-support tools. Final filings and statutory determinations should always be verified with competent Japanese labor offices, pension offices, or licensed professionals (Sharoushi / Gyoseishoshi).

## License
MIT License — see [LICENSE](LICENSE).
