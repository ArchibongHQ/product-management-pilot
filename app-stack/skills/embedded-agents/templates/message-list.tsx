import type { Message } from "./types";
// Plain list. Tool messages stay short and never show raw payloads.
export function MessageList(props: { messages: Message[] }): JSX.Element {
  return (
    <ol aria-live="polite">
      {props.messages.filter((m) => m.role !== "system").map((m, i) => (
        <li key={String(i)}>
          <strong>{m.role === "user" ? "You" : "Assistant"}</strong>
          <p>{m.content}</p>
        </li>
      ))}
    </ol>
  );
}
