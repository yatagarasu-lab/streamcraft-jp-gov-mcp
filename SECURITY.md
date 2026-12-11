# Security Policy

## Scope & Data Handling
- `streamcraft-jp-gov-mcp` queries strictly public Japanese government APIs (Digital Agency J-Grants, e-Gov Law API v2) and performs stateless deterministic calculations for Japan 2027 statutory thresholds.
- Zero personal data, employee names, or confidential company records are stored or logged by the remote endpoint or the stdio proxy.
- The Docker image runs as a non-root user (`mcpuser`) with zero third-party Python dependencies.

## Reporting a Vulnerability
Please open a GitHub Security Advisory or private report via the repository security tab.
