// Shared types. No imports, so this file copies anywhere.
export type Role = "system" | "user" | "assistant" | "tool";
export interface Message { role: Role; content: string; toolCallId?: string }
export interface ToolCall { id: string; name: string; input: Record<string, unknown> }
export interface ToolResult { toolCallId: string; ok: boolean; output: string }
export interface Usage { inputTokens: number; outputTokens: number; costMinor: number }
export interface ModelReply { text: string; toolCalls: ToolCall[]; usage: Usage }
export interface Session {
  id: string; userId: string; messages: Message[];
  spentMinor: number; createdAt: string; updatedAt: string;
}
export interface AuditRecord {
  at: string; sessionId: string; userId: string; tool: string;
  input: Record<string, unknown>; ok: boolean; note?: string;
}
export interface Confirmation {
  toolCallId: string; tool: string; summary: string; expiresAt: string;
}
