#!/usr/bin/env node
// Probe one MCP server over HTTP. Network needs an explicit flag.
const HELP = `Usage: node probe-mcp.mjs --url URL --allow-network [--timeout-ms N] [--json] [--help]

Sends one JSON-RPC initialize request. Prints status and server name if given.
Exit codes: 0 answered, 1 probe failed, 2 bad usage or network not allowed.`;
const args = process.argv.slice(2);
if (args.includes("--help") || args.includes("-h")) { console.log(HELP); process.exit(0); }
let url = ""; let allow = false; let json = false; let timeout = 8000;
for (let i = 0; i < args.length; i++) {
  if (args[i] === "--url" && args[i + 1]) url = args[++i];
  else if (args[i] === "--allow-network") allow = true;
  else if (args[i] === "--json") json = true;
  else if (args[i] === "--timeout-ms" && args[i + 1]) timeout = Number(args[++i]);
  else { console.error(HELP); process.exit(2); }
}
if (!url || !/^https?:\/\//.test(url) || !(timeout > 0)) { console.error(HELP); process.exit(2); }
if (!allow) { console.error("Network is off. Add --allow-network to probe " + url); process.exit(2); }
try {
  const res = await fetch(url, {
    method: "POST",
    headers: { "content-type": "application/json", accept: "application/json" },
    body: JSON.stringify({ jsonrpc: "2.0", id: 1, method: "initialize",
      params: { protocolVersion: "2025-03-26", capabilities: {},
        clientInfo: { name: "probe-mcp", version: "1.0.0" } } }),
    signal: AbortSignal.timeout(timeout),
  });
  const text = await res.text();
  let server = null;
  try { server = JSON.parse(text)?.result?.serverInfo?.name ?? null; } catch {}
  const out = { url, status: res.status, server };
  console.log(json ? JSON.stringify(out, null, 2)
    : "Status " + res.status + (server ? ", server " + server : ", no server name in reply"));
  process.exit(res.ok ? 0 : 1);
} catch (e) {
  console.error("Probe failed: " + (e.message || e));
  process.exit(1);
}
