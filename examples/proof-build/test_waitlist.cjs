"use strict";
// Proves the core logic shipped inside index.html, not a copy of it.
// Run: node examples/proof-build/test_waitlist.cjs
const assert = require("node:assert");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const html = fs.readFileSync(path.join(__dirname, "index.html"), "utf8");
const start = html.indexOf("// WAITLIST-LOGIC-START");
const end = html.indexOf("// WAITLIST-LOGIC-END");
assert.ok(start >= 0 && end > start, "logic markers present in index.html");
const sandbox = {};
vm.runInNewContext(html.slice(start, end), sandbox);
const { addEntry, offerOrder, offerSlot, answerOffer, priorityScore } = sandbox;

const day = 86400000;
const today = Date.UTC(2026, 11, 18);
const list = [];
assert.strictEqual(addEntry(list, { name: "A", contact: "a@example.ca", service: "hygiene", urgency: "routine", joinedAt: today - 6 * day }).ok, true);
assert.strictEqual(addEntry(list, { name: "B", contact: "b@example.ca", service: "hygiene", urgency: "urgent", joinedAt: today - 1 * day }).ok, true);
assert.strictEqual(addEntry(list, { name: "C", contact: "c@example.ca", service: "checkup", urgency: "soon", joinedAt: today - 3 * day }).ok, true);

// Duplicate contact for the same service is refused, case and spaces aside.
assert.strictEqual(addEntry(list, { name: "A again", contact: " A@example.ca ", service: "hygiene", urgency: "urgent", joinedAt: today }).ok, false);
// The same contact may wait for a different service.
assert.strictEqual(addEntry(list, { name: "A", contact: "a@example.ca", service: "repair", urgency: "routine", joinedAt: today }).ok, true);
// Missing name or contact is refused.
assert.strictEqual(addEntry(list, { name: "", contact: "x@example.ca", service: "hygiene", urgency: "routine", joinedAt: today }).ok, false);

// Urgency plus days waited sets the order: B (25+1) before C (10+3) before A (0+6).
assert.deepStrictEqual(offerOrder(list, today).slice(0, 3).map((e) => e.name), ["B", "C", "A"]);
assert.strictEqual(priorityScore(list[1], today), 26);

// A hygiene slot goes to the top hygiene match only.
const offer = offerSlot(list, "hygiene", today);
assert.strictEqual(offer.ok, true);
assert.strictEqual(offer.entry.name, "B");
// Declining returns the patient to waiting. Accepting books them.
assert.strictEqual(answerOffer(offer.entry, false).entry.status, "waiting");
const offer2 = offerSlot(list, "hygiene", today);
assert.strictEqual(answerOffer(offer2.entry, true).entry.status, "booked");
// No match means no offer, said plainly.
assert.strictEqual(offerSlot(list, "repair", today).ok, true);
assert.strictEqual(offerSlot([], "hygiene", today).ok, false);

console.log("proof-build waitlist: all checks passed");
