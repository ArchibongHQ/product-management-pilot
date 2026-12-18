import { ToolRegistry } from "./tool-registry";
import { redactRecord } from "./redact";
function assert(cond: boolean, label: string): void {
  if (!cond) throw new Error("failed: " + label);
}
export function testRegistryGuards(): void {
  const reg = new ToolRegistry();
  reg.register({
    name: "ping", description: "Ping.", irreversible: false,
    summarize: () => "Ping", run: async () => "pong",
  });
  let threw = false;
  try {
    reg.register({ name: "ping", description: "Again.", irreversible: false,
      summarize: () => "Ping", run: async () => "pong" });
  } catch { threw = true; }
  assert(threw, "duplicate tool rejected");
  const clean = redactRecord({ apiKey: "secret-value", note: "ok" });
  assert(clean.apiKey === "[redacted]" && clean.note === "ok", "secrets redacted");
}
