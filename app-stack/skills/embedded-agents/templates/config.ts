// Plain config. Read secrets in your server code, not here.
export interface AgentConfig {
  maxSteps: number; maxCostMinorPerSession: number;
  maxCostMinorPerDay: number; confirmationTtlSeconds: number;
  modelLabel: string;
}
export const defaultConfig: AgentConfig = {
  maxSteps: 8,
  maxCostMinorPerSession: 500,
  maxCostMinorPerDay: 5000,
  confirmationTtlSeconds: 300,
  modelLabel: "your-model-name",
};
export function mergeConfig(part: Partial<AgentConfig>): AgentConfig {
  const cfg = { ...defaultConfig, ...part };
  if (cfg.maxSteps < 1 || cfg.maxSteps > 50) throw new Error("maxSteps must be 1 to 50");
  if (cfg.maxCostMinorPerSession < 0) throw new Error("cost cap cannot be negative");
  return cfg;
}
