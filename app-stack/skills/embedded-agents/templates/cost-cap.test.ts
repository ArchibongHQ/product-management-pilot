import { CostCap } from "./cost-cap";
function assert(cond: boolean, label: string): void {
  if (!cond) throw new Error("failed: " + label);
}
export function testCostCap(): void {
  const cap = new CostCap(100, 1000);
  cap.check(90, 0, 10);
  let threw = false;
  try { cap.check(95, 0, 10); } catch { threw = true; }
  assert(threw, "session cap blocks overspend");
  assert(cap.remaining(30) === 70, "remaining is exact");
}
