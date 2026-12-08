# Day 03 — Portfolio Artifacts

## Required Artifacts

- [ ] Multi-agent system diagram (agents, tools, orchestrator, data flow)
- [ ] Agent classification logic (intent routing rules)
- [ ] Tool definitions with input/output schemas
- [ ] Working multi-agent sample app

## Suggested Additional Artifacts

- [ ] ADR: "Multi-agent vs single-agent orchestration"
- [ ] Agent evaluation: 10+ test queries with expected agent routing
- [ ] Tool security: Which tools require human approval?
- [ ] Context budget: Token allocation per agent turn

## Review Checklist

- [ ] Each agent has a clear domain and system prompt
- [ ] Tools are explicitly registered with agents
- [ ] Orchestrator handles single and multi-agent flows
- [ ] Agent execution is bounded (max steps, timeout)
