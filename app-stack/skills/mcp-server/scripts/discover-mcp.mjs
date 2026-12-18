#!/usr/bin/env node
// List MCP servers named in local config files. Offline by default.
// Network runs only with --probe and an explicit http or https URL in config.
import { readFileSync } from "node:fs";
const HELP = `Usage: node discover-mcp.mjs --config FILE [--config FILE] [--probe] [--json] [--help]

Reads JSON config with an mcpServers object. Prints server names and kinds.
Secrets in config are never printed. Exit codes: 0 ok, 1 read or probe failed, 2 bad usage.`;
const args = process.argv.slice(2);
if (args.includes("--help") || args.includes("-h")) { console.log(HELP); process.exit(0); }
const files = []; let probe = false; let json = false;
for (let i = 0; i < args.length; i++) {
  if (args[i] === "--config" && args[i + 1]) files.push(args[++i]);
  else if (args[i] === "--probe") probe = true;
  else if (args[i] === "--json") json = true;
  else { console.error(HELP); process.exit(2); }
}
if (!files.length) { console.error(HELP); process.exit(2); }
const servers = [];
for (const file of files) {
  let data;
  try { data = JSON.parse(readFileSync(file, "utf8")); }
  catch (e) { console.error("Cannot read " + file + ": " + e.message); process.exit(1); }
  const map = data.mcpServers || data.servers || {};
  for (const [name, cfg] of Object.entries(map)) {
    const kind = cfg && cfg.url ? "remote" : "local-command";
    servers.push({ name, kind, url: kind === "remote" ? String(cfg.url) : null, file });
  }
}
let probeResults = [];
if (probe) {
  for (const s of servers.filter((x) => x.kind === "remote")) {
    try {
      const res = await fetch(s.url, { method: "GET", signal: AbortSignal.timeout(5000) });
      probeResults.push({ name: s.name, status: res.status });
    } catch (e) { probeResults.push({ name: s.name, error: String(e.message || e) }); }
  }
}
const shown = servers.map(({ name, kind, file }) => ({ name, kind, file }));
if (json) console.log(JSON.stringify({ servers: shown, probe: probeResults }, null, 2));
else {
  if (!shown.length) console.log("No MCP servers found in the given config.");
  shown.forEach((s) => console.log(s.name + " (" + s.kind + ") in " + s.file));
  probeResults.forEach((p) => console.log("probe " + p.name + ": " + (p.status ?? p.error)));
  if (!probe) console.log("Offline. Add --probe to contact remote servers.");
}
process.exit(probeResults.some((p) => p.error) ? 1 : 0);
