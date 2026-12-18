import type { Confirmation } from "./types";
// Show this before an irreversible tool runs. Name the exact action.
export interface ConfirmationDialogProps {
  pending: Confirmation[];
  onConfirm: (c: Confirmation) => void;
  onCancel: () => void;
}
export function ConfirmationDialog(props: ConfirmationDialogProps): JSX.Element {
  if (props.pending.length === 0) return <div hidden={true} />;
  return (
    <div role="alertdialog" aria-modal="true" aria-label="Confirm action">
      <h2>Confirm before I continue</h2>
      <ul>
        {props.pending.map((c) => (
          <li key={c.toolCallId}>
            <p>{c.summary}</p>
            <button type="button" onClick={() => props.onConfirm(c)}>Confirm</button>
          </li>
        ))}
      </ul>
      <button type="button" onClick={props.onCancel}>Cancel</button>
    </div>
  );
}
