#!/usr/bin/env node
// Validate a tool list file offline. No dependencies, no network.
import { readFileSync } from "node:fs";
const HELP = `Usage: node validate-tools.mjs --file FILE [--json] [--help]

File shape: a JSON array, or an object with a tools array.
Each tool needs a snake_case name, a plain description, and an inputSchema
object with type object. Exit codes: 0 valid, 1 invalid, 2 bad usage.`;
const args = process.argv.slice(2);
if (args.includes("--help") || args.includes("-h")) { console.log(HELP); process.exit(0); }
let file = ""; let json = false;
for (let i = 0; i < args.length; i++) {
  if (args[i] === "--file" && args[i + 1]) file = args[++i];
  else if (args[i] === "--json") json = true;
  else { console.error(HELP); process.exit(2); }
}
if (!file) { console.error(HELP); process.exit(2); }
let data;
try { data = JSON.parse(readFileSync(file, "utf8")); }
catch (e) { console.error("Cannot read " + file + ": " + e.message); process.exit(1); }
const tools = Array.isArray(data) ? data : data.tools;
const problems = [];
if (!Array.isArray(tools)) problems.push("no tools array found");
else {
  const seen = new Set();
  tools.forEach((t, i) => {
    const at = "tool " + i + (t && t.name ? " (" + t.name + ")" : "");
    if (!t || typeof t !== "object") { problems.push(at + ": not an object"); return; }
    if (!/^[a-z][a-z0-9_]*$/.test(t.name || "")) problems.push(at + ": name must be snake_case");
    if (seen.has(t.name)) problems.push(at + ": duplicate name");
    seen.add(t.name);
    if (!t.description || String(t.description).length < 10)
      problems.push(at + ": description is missing or too short");
    const schema = t.inputSchema || t.input_schema;
    if (!schema || schema.type !== "object")
      problems.push(at + ": inputSchema with type object is required");
    if (schema && schema.properties && typeof schema.properties !== "object")
      problems.push(at + ": inputSchema.properties must be an object");
  });
}
const ok = problems.length === 0;
if (json) console.log(JSON.stringify({ ok, count: Array.isArray(tools) ? tools.length : 0, problems }, null, 2));
else if (ok) console.log("Valid: " + tools.length + " tools.");
else problems.forEach((p) => console.log("Problem: " + p));
process.exit(ok ? 0 : 1);
