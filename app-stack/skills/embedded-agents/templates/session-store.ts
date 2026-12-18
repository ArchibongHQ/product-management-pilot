import type { Session } from "./types";
// Replace with your database. Sessions belong to one user only.
export interface SessionStore {
  get(id: string, userId: string): Promise<Session | null>;
  put(session: Session): Promise<void>;
  daySpentMinor(userId: string, dayIso: string): Promise<number>;
}
export class MemorySessionStore implements SessionStore {
  private map = new Map<string, Session>();
  async get(id: string, userId: string): Promise<Session | null> {
    const s = this.map.get(id);
    return s && s.userId === userId ? s : null;
  }
  async put(session: Session): Promise<void> { this.map.set(session.id, session); }
  async daySpentMinor(userId: string, dayIso: string): Promise<number> {
    let total = 0;
    for (const s of this.map.values()) {
      if (s.userId === userId && s.updatedAt.startsWith(dayIso)) total += s.spentMinor;
    }
    return total;
  }
}
export function newSession(id: string, userId: string): Session {
  const now = new Date().toISOString();
  return { id, userId, messages: [], spentMinor: 0, createdAt: now, updatedAt: now };
}
