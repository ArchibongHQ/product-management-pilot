import type { AgentConfig } from "./config";
import type { ModelProvider } from "./provider";
import type { SessionStore } from "./session-store";
import type { AuditSink } from "./audit-log";
import { audit } from "./audit-log";
import { CostCap } from "./cost-cap";
import { confirmationValid, makeConfirmation } from "./confirmation";
import type { ToolRegistry } from "./tool-registry";
import type { Confirmation, Session } from "./types";

export interface RunInput {
  session: Session; userText: string; system: string;
  confirmed?: Confirmation[]; daySpentMinor: number;
}
export interface RunOutput {
  reply: string; session: Session; pending: Confirmation[];
}
// One run: ask the model, run safe tools, stop for confirmation on the rest.
export async function runAgent(
  cfg: AgentConfig, provider: ModelProvider, tools: ToolRegistry,
  store: SessionStore, sink: AuditSink, input: RunInput,
): Promise<RunOutput> {
  const cap = new CostCap(cfg.maxCostMinorPerSession, cfg.maxCostMinorPerDay);
  const session = input.session;
  session.messages.push({ role: "user", content: input.userText });
  const confirmed = new Map((input.confirmed ?? []).map((c) => [c.toolCallId, c]));
  for (let step = 0; step < cfg.maxSteps; step++) {
    const reply = await provider.complete({
      model: cfg.modelLabel, system: input.system,
      messages: session.messages, toolNames: tools.names(),
    });
    cap.check(session.spentMinor, input.daySpentMinor, reply.usage.costMinor);
    session.spentMinor += reply.usage.costMinor;
    if (reply.toolCalls.length === 0) {
      session.messages.push({ role: "assistant", content: reply.text });
      session.updatedAt = new Date().toISOString();
      await store.put(session);
      return { reply: reply.text, session, pending: [] };
    }
    const pending: Confirmation[] = [];
    for (const call of reply.toolCalls) {
      const def = tools.get(call.name);
      if (!def) continue;
      const ok = confirmed.get(call.id);
      if (def.irreversible && !(ok && confirmationValid(ok, call))) {
        pending.push(makeConfirmation(call, def, cfg.confirmationTtlSeconds));
        continue;
      }
      const result = await tools.run(call, session.userId);
      await audit(sink, {
        sessionId: session.id, userId: session.userId, tool: call.name,
        input: call.input, ok: result.ok,
      });
      session.messages.push({ role: "tool", content: result.output, toolCallId: call.id });
    }
    if (pending.length > 0) {
      session.updatedAt = new Date().toISOString();
      await store.put(session);
      return { reply: "Please confirm before I continue.", session, pending };
    }
  }
  session.updatedAt = new Date().toISOString();
  await store.put(session);
  return { reply: "I stopped after the step limit. Ask me to continue.", session, pending: [] };
}
