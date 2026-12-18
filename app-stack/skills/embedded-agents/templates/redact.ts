// Redact secrets before anything is logged or shown.
const KEY_WORDS = ["key", "token", "secret", "password", "authorization", "cookie"];
export function redactValue(value: unknown): unknown {
  if (typeof value === "string") {
    return value.replace(/\b(sk|pk|api)[-_][A-Za-z0-9_-]{8,}\b/g, "[redacted]");
  }
  if (Array.isArray(value)) return value.map(redactValue);
  if (value && typeof value === "object") {
    const out: Record<string, unknown> = {};
    for (const [k, v] of Object.entries(value as Record<string, unknown>)) {
      out[k] = KEY_WORDS.some((w) => k.toLowerCase().includes(w)) ? "[redacted]" : redactValue(v);
    }
    return out;
  }
  return value;
}
export function redactRecord<T extends Record<string, unknown>>(rec: T): T {
  return redactValue(rec) as T;
}
