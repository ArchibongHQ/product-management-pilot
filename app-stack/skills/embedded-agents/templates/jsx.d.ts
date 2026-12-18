// Minimal JSX types so templates typecheck with no installs.
// Delete this file when your app provides its own JSX types.
declare namespace JSX {
  interface Element { type: unknown; props: Record<string, unknown> }
  interface IntrinsicElements { [tag: string]: Record<string, unknown> }
}
