import type { ToolCall, ToolResult } from "./types";
export interface ToolDef {
  name: string; description: string;
  irreversible: boolean;
  // Plain summary shown to the user before an irreversible call runs.
  summarize: (input: Record<string, unknown>) => string;
  run: (input: Record<string, unknown>, ctx: { userId: string }) => Promise<string>;
}
export class ToolRegistry {
  private tools = new Map<string, ToolDef>();
  register(def: ToolDef): void {
    if (!/^[a-z][a-z0-9_]*$/.test(def.name)) throw new Error("tool name must be snake_case: " + def.name);
    if (this.tools.has(def.name)) throw new Error("duplicate tool: " + def.name);
    this.tools.set(def.name, def);
  }
  get(name: string): ToolDef | undefined { return this.tools.get(name); }
  names(): string[] { return [...this.tools.keys()]; }
  async run(call: ToolCall, userId: string): Promise<ToolResult> {
    const def = this.tools.get(call.name);
    if (!def) return { toolCallId: call.id, ok: false, output: "Unknown tool: " + call.name };
    try {
      const output = await def.run(call.input, { userId });
      return { toolCallId: call.id, ok: true, output };
    } catch {
      // Do not leak internal error text to the model or the client.
      return { toolCallId: call.id, ok: false, output: "That tool failed. Try a different approach." };
    }
  }
}
