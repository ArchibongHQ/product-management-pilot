// Minimal React shim for standalone typechecking. Delete in a real app.
declare module "react" {
  export function useState<T>(init: T): [T, (v: T) => void];
  export function useCallback<T>(fn: T, deps: unknown[]): T;
}
