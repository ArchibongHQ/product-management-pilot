#!/usr/bin/env node
// Check that named environment variables are set. Values are never printed.
import process from "node:process";
const HELP = `Usage: node check-env.mjs [--require NAME]... [--json] [--help]

Default checks: MODEL_API_KEY, MODEL_NAME.
Exit codes: 0 all set, 1 some missing, 2 bad usage.`;
const args = process.argv.slice(2);
if (args.includes("--help") || args.includes("-h")) { console.log(HELP); process.exit(0); }
const required = [];
let json = false;
for (let i = 0; i < args.length; i++) {
  if (args[i] === "--json") json = true;
  else if (args[i] === "--require" && args[i + 1]) required.push(args[++i]);
  else { console.error(HELP); process.exit(2); }
}
const names = required.length ? required : ["MODEL_API_KEY", "MODEL_NAME"];
const bad = names.filter((n) => !/^[A-Z][A-Z0-9_]*$/.test(n));
if (bad.length) { console.error("Bad variable name: " + bad.join(", ")); process.exit(2); }
const missing = names.filter((n) => !process.env[n]);
if (json) console.log(JSON.stringify({ ok: missing.length === 0, checked: names, missing }, null, 2));
else if (missing.length) console.log("Missing: " + missing.join(", ") + ". Set them on the server only.");
else console.log("All set: " + names.join(", ") + ". Values not shown.");
process.exit(missing.length ? 1 : 0);
