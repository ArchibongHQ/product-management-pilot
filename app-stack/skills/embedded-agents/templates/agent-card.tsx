import type { Message } from "./types";
// Client card. Restyle with your design system. Keep labels plain.
export interface AgentCardProps {
  title: string; messages: Message[]; busy: boolean;
  onSend: (text: string) => void;
}
export function AgentCard(props: AgentCardProps): JSX.Element {
  return (
    <section aria-label={props.title}>
      <h2>{props.title}</h2>
      <ol>
        {props.messages.map((m, i) => (
          <li key={String(i)} data-role={m.role}>{m.content}</li>
        ))}
      </ol>
      <form onSubmit={(e: { preventDefault: () => void }) => e.preventDefault()}>
        <label>
          Message
          <input name="message" disabled={props.busy} />
        </label>
        <button type="submit" disabled={props.busy}>
          {props.busy ? "Working" : "Send"}
        </button>
      </form>
    </section>
  );
}
