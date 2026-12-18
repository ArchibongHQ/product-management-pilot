import type { Message, ModelReply } from "./types";
// Implement this with any model provider. Keep the key server side.
export interface ModelProvider {
  complete(input: {
    model: string; system: string; messages: Message[];
    toolNames: string[]; signal?: AbortSignal;
  }): Promise<ModelReply>;
}
// A fake provider for tests and local demos. No network, no key.
export class FakeProvider implements ModelProvider {
  private queue: ModelReply[];
  constructor(replies: ModelReply[]) { this.queue = [...replies]; }
  async complete(): Promise<ModelReply> {
    const next = this.queue.shift();
    if (!next) return { text: "Done.", toolCalls: [], usage: { inputTokens: 0, outputTokens: 0, costMinor: 0 } };
    return next;
  }
}
