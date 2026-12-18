import type { Confirmation } from "./types";
// One pending action, in words a non-technical user can check.
export function ToolCallView(props: { item: Confirmation }): JSX.Element {
  return (
    <article>
      <h3>{props.item.tool}</h3>
      <p>{props.item.summary}</p>
      <p>Confirmation expires at {props.item.expiresAt}</p>
    </article>
  );
}
