import { errCostCap } from "./errors";
// Money is counted in minor units, for example cents or kobo.
// The currency is yours. The cap logic does not care.
export class CostCap {
  constructor(private perSession: number, private perDay: number) {}
  check(sessionSpent: number, daySpent: number, nextCost: number): void {
    if (sessionSpent + nextCost > this.perSession) throw errCostCap();
    if (daySpent + nextCost > this.perDay) throw errCostCap();
  }
  remaining(sessionSpent: number): number {
    return Math.max(0, this.perSession - sessionSpent);
  }
}
