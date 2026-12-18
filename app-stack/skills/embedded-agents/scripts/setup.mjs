#!/usr/bin/env node
// Setup helper for embedded agents. Offline by default. No dependencies.
// Node 18 or later, because it lives inside the user Node app.
import { existsSync, writeFileSync } from "node:fs";
const HELP = `Usage: node setup.mjs [--write] [--json] [--help]

Checks the Node version and prints the setup steps.
With --write, creates .env.example if it does not exist. Never overwrites.
Exit codes: 0 ok, 1 check failed, 2 bad usage.`;
const args = process.argv.slice(2);
if (args.includes("--help") || args.includes("-h")) { console.log(HELP); process.exit(0); }
const known = new Set(["--write", "--json"]);
if (args.some((a) => !known.has(a))) { console.error(HELP); process.exit(2); }
const major = Number(process.versions.node.split(".")[0]);
const steps = [
  "Copy the templates into your app.",
  "Implement the model provider adapter. Keep the key server side.",
  "Replace the in-memory session store and audit log with your database.",
  "Register tools. Mark irreversible tools so they ask first.",
  "Set the cost cap, then run check-env.mjs.",
];
let wrote = false;
if (args.includes("--write") && !existsSync(".env.example")) {
  writeFileSync(".env.example",
    "# Server only. Never commit a real key.\nMODEL_API_KEY=\nMODEL_NAME=\n");
  wrote = true;
}
const ok = major >= 18;
if (args.includes("--json")) {
  console.log(JSON.stringify({ ok, node: process.versions.node, wroteEnvExample: wrote, steps }, null, 2));
} else {
  console.log("Node " + process.versions.node + (ok ? " ok" : " is too old. Use Node 18 or later."));
  steps.forEach((s, i) => console.log((i + 1) + ". " + s));
  if (wrote) console.log("Wrote .env.example. Fill it in on the server only.");
}
process.exit(ok ? 0 : 1);
