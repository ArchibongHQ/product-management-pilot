// Errors with a safe client message and a private detail for logs.
export class AgentError extends Error {
  code: string; status: number;
  constructor(code: string, message: string, status = 400) {
    super(message); this.code = code; this.status = status;
  }
}
export const errBadInput = () => new AgentError("bad_input", "Check the message and try again.");
export const errUnauthorized = () => new AgentError("unauthorized", "Sign in to continue.", 401);
export const errCostCap = () => new AgentError("cost_cap", "This session reached its spending cap.", 429);
export const errNeedsConfirmation = () =>
  new AgentError("needs_confirmation", "This action needs your confirmation first.", 409);
export function safeErrorBody(e: unknown): { error: string; code: string } {
  if (e instanceof AgentError) return { error: e.message, code: e.code };
  return { error: "Something went wrong. Try again.", code: "internal" };
}
