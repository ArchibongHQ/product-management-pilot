import { mergeConfig, type AgentConfig } from "./config";
import { errBadInput, errUnauthorized, safeErrorBody, AgentError } from "./errors";
import { runAgent } from "./agent-runner";
import type { ModelProvider } from "./provider";
import type { SessionStore } from "./session-store";
import { newSession } from "./session-store";
import type { AuditSink } from "./audit-log";
import type { ToolRegistry } from "./tool-registry";
import type { Confirmation } from "./types";

// Wire this to your framework route. Auth is yours: pass the signed-in user id.
// The provider key never reaches this file from the client. It lives in
// your server environment and inside your provider adapter.
export interface RouteDeps {
  provider: ModelProvider; tools: ToolRegistry; store: SessionStore;
  sink: AuditSink; config?: Partial<AgentConfig>; system: string;
  userIdFromRequest: (req: Request) => Promise<string | null>;
}
export function makeAgentHandler(deps: RouteDeps) {
  const cfg = mergeConfig(deps.config ?? {});
  return async function POST(req: Request): Promise<Response> {
    try {
      const userId = await deps.userIdFromRequest(req);
      if (!userId) throw errUnauthorized();
      const body = (await req.json()) as {
        sessionId?: string; message?: string; confirmed?: Confirmation[];
      };
      if (!body.message || body.message.length > 4000) throw errBadInput();
      const sessionId = body.sessionId ?? crypto.randomUUID();
      const session = (await deps.store.get(sessionId, userId)) ?? newSession(sessionId, userId);
      const day = new Date().toISOString().slice(0, 10);
      const daySpentMinor = await deps.store.daySpentMinor(userId, day);
      const out = await runAgent(cfg, deps.provider, deps.tools, deps.store, deps.sink, {
        session, userText: body.message, system: deps.system,
        confirmed: body.confirmed, daySpentMinor,
      });
      return Response.json({ reply: out.reply, sessionId, pending: out.pending });
    } catch (e) {
      const status = e instanceof AgentError ? e.status : 500;
      return Response.json(safeErrorBody(e), { status });
    }
  };
}
