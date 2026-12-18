import { useCallback, useState } from "react";
import type { Confirmation, Message } from "./types";
// Client hook. It talks to your route only. No keys in the browser.
export interface AgentState {
  messages: Message[]; pending: Confirmation[]; busy: boolean; error: string;
}
export function useAgent(endpoint: string) {
  const [state, setState] = useState<AgentState>({
    messages: [], pending: [], busy: false, error: "",
  });
  const send = useCallback(async (text: string, confirmed: Confirmation[] = []) => {
    setState({ ...state, busy: true, error: "" });
    try {
      const res = await fetch(endpoint, {
        method: "POST", headers: { "content-type": "application/json" },
        body: JSON.stringify({ message: text, confirmed }),
      });
      const data = (await res.json()) as { reply?: string; pending?: Confirmation[]; error?: string };
      if (!res.ok) throw new Error(data.error ?? "Request failed");
      setState({
        messages: [...state.messages,
          { role: "user", content: text },
          { role: "assistant", content: data.reply ?? "" }],
        pending: data.pending ?? [], busy: false, error: "",
      });
    } catch (e) {
      setState({ ...state, busy: false, error: e instanceof Error ? e.message : "Request failed" });
    }
  }, [endpoint, state]);
  return { state, send };
}
