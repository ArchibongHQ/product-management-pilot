import type { ToolRegistry } from "./tool-registry";
// Generic examples. Replace with your product actions.
// Read-only tools run at once. Irreversible tools ask first.
export function registerExampleTools(reg: ToolRegistry): void {
  reg.register({
    name: "look_up_order", description: "Find one order by its reference.",
    irreversible: false,
    summarize: (i) => "Look up order " + String(i.reference ?? ""),
    run: async (i) => "Order " + String(i.reference ?? "") + " is being prepared.",
  });
  reg.register({
    name: "cancel_booking", description: "Cancel one booking. This cannot be undone.",
    irreversible: true,
    summarize: (i) => "Cancel booking " + String(i.reference ?? "") + ". This cannot be undone.",
    run: async (i) => "Booking " + String(i.reference ?? "") + " cancelled.",
  });
}
