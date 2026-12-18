"use strict";
// Owner page test. CommonJS on purpose: plain require, no package setup.
// Run: node tools/test_owner_page.cjs
const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert");
const pagePath = path.join(__dirname, "..", "owner-page.html");
const html = fs.readFileSync(pagePath, "utf8");
let passed = 0;
function check(label, fn) { fn(); passed++; console.log("ok - " + label); }
check("single file, no external assets", () => {
  assert.ok(!/<script[^>]+src=/i.test(html), "external script found");
  assert.ok(!/<link[^>]+href=/i.test(html), "external stylesheet found");
  assert.ok(!/https?:\/\//i.test(html), "network URL found");
});
check("board sections present", () => {
  for (const word of ["Done", "Running", "Pending", "Blockers", "Decisions waiting"]) {
    assert.ok(html.includes(word), "missing section: " + word);
  }
});
check("embedded JSON parses with all lists", () => {
  const m = html.match(/<script type="application\/json" id="board-data">([\s\S]*?)<\/script>/);
  assert.ok(m, "board-data block missing");
  const data = JSON.parse(m[1]);
  for (const key of ["done", "running", "pending", "blocked", "decisions"]) {
    assert.ok(Array.isArray(data[key]), key + " must be an array");
    for (const item of data[key]) {
      assert.ok(typeof item.text === "string" && item.text.length > 0, key + " item needs text");
      assert.ok(typeof item.owner === "string" && item.owner.length > 0, key + " item needs owner");
    }
  }
});
check("motion pause and reduced motion", () => {
  assert.ok(html.includes("prefers-reduced-motion"), "reduced motion rule missing");
  assert.ok(html.includes("pause-btn"), "pause control missing");
  assert.ok(html.includes("aria-pressed"), "pause state not exposed");
});
check("both themes and phone layout", () => {
  assert.ok(html.includes("prefers-color-scheme:dark"), "dark theme missing");
  assert.ok(html.includes('name="viewport"'), "viewport missing");
  assert.ok(html.includes("minmax(min(100%"), "narrow screen grid guard missing");
});
check("safe rendering, no innerHTML with data", () => {
  assert.ok(!html.includes("innerHTML"), "innerHTML found");
  assert.ok(html.includes("textContent"), "textContent rendering missing");
});
check("accessible shell", () => {
  assert.ok(html.includes('<html lang="en">'), "lang missing");
  assert.ok((html.match(/<h1/g) || []).length === 1, "exactly one h1");
  assert.ok(html.includes("aria-live"), "live region missing");
  assert.ok(html.includes(":focus-visible"), "visible focus missing");
});
console.log(passed + " checks passed");
