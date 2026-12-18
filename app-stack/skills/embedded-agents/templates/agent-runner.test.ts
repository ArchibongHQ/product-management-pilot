import { mergeConfig } from "./config";
import { FakeProvider } from "./provider";
import { ToolRegistry } from "./tool-registry";
import { MemorySessionStore, newSession } from "./session-store";
import { MemoryAuditSink } from "./audit-log";
import { runAgent } from "./agent-runner";
import { registerExampleTools } from "./example-tools";
// Plain assert tests. Run with your test runner, or adapt the asserts.
function assert(cond: boolean, label: string): void {
  if (!cond) throw new Error("failed: " + label);
}
export async function testConfirmationGate(): Promise<void> {
  const reg = new ToolRegistry(); registerExampleTools(reg);
  const provider = new FakeProvider([{
    text: "", usage: { inputTokens: 1, outputTokens: 1, costMinor: 1 },
    toolCalls: [{ id: "c1", name: "cancel_booking", input: { reference: "A123" } }],
  }]);
  const out = await runAgent(mergeConfig({}), provider, reg,
    new MemorySessionStore(), new MemoryAuditSink(),
    { session: newSession("s1", "u1"), userText: "Cancel A123", system: "Help.", daySpentMinor: 0 });
  assert(out.pending.length === 1, "irreversible tool waits for confirmation");
}
export async function testPlainReply(): Promise<void> {
  const reg = new ToolRegistry();
  const provider = new FakeProvider([{
    text: "Hello.", toolCalls: [], usage: { inputTokens: 1, outputTokens: 1, costMinor: 1 },
  }]);
  const out = await runAgent(mergeConfig({}), provider, reg,
    new MemorySessionStore(), new MemoryAuditSink(),
    { session: newSession("s2", "u1"), userText: "Hi", system: "Help.", daySpentMinor: 0 });
  assert(out.reply === "Hello.", "plain reply passes through");
}
