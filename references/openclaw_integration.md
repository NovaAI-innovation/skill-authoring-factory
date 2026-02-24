# OpenClaw Integration Notes (Conceptual)

This reference helps you decide when to use tools vs skills vs hooks vs cron vs plugins,
and how to package skill sets so agents behave consistently.

## Decision guide

### Skill vs Tool
- Write a **skill** when you need repeatable instructions, standards, templates, and context.
- Write a **tool** when the agent needs a callable capability (typed function) that performs actions.

### Hook vs Cron
- Use **hooks** to react to gateway/agent lifecycle or command/message events.
- Use **cron jobs** to schedule execution (“every morning”, “in 20 minutes”, “weekly report”).

### Plugin
Use a **plugin** when you need:
- new custom tools registered in the gateway runtime
- a new messaging channel / integration
- custom RPC/CLI, long-running background capability, or deeper system integration

## Skill set design patterns

### 1) Core + Extensions
- A core skill defines the workflow and output contract.
- Extensions provide variants (e.g., “data-analysis-summary” vs “data-analysis-forecasting”).

### 2) Two-layer references
- SKILL.md contains operational steps.
- references/ contain deep background and “why”.

### 3) Guardrails-first
- Require confirmation for destructive actions.
- Provide “dry run” instructions.
- Standardize outputs for downstream automation.

## Templates included with this factory
- SKILL template
- QA checklist
- test cases template
- OpenClaw config snippets (skills + tools)
- cron job template
- hook template
- plugin tool stub
