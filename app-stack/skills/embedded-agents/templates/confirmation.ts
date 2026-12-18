import type { Confirmation, ToolCall } from "./types";
import type { ToolDef } from "./tool-registry";
// A confirmation covers one exact call and then expires.
export function makeConfirmation(call: ToolCall, def: ToolDef, ttlSeconds: number): Confirmation {
  return {
    toolCallId: call.id, tool: call.name,
    summary: def.summarize(call.input),
    expiresAt: new Date(Date.now() + ttlSeconds * 1000).toISOString(),
  };
}
export function confirmationValid(c: Confirmation, call: ToolCall): boolean {
  return c.toolCallId === call.id && c.tool === call.name && Date.parse(c.expiresAt) > Date.now();
}
