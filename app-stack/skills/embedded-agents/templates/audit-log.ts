import type { AuditRecord } from "./types";
import { redactRecord } from "./redact";
// Replace the sink with your database. Keep the redaction step.
export interface AuditSink { write(rec: AuditRecord): Promise<void> }
export class MemoryAuditSink implements AuditSink {
  records: AuditRecord[] = [];
  async write(rec: AuditRecord): Promise<void> { this.records.push(redactRecord(rec)); }
}
export async function audit(sink: AuditSink, rec: Omit<AuditRecord, "at">): Promise<void> {
  await sink.write({ ...rec, at: new Date().toISOString() });
}
