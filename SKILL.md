---
name: skill-authoring-factory
description: Design and build extensible, reference-rich Agent Skills for OpenClaw-compatible agents. Use this skill whenever the request involves creating, editing, fixing, reviewing, or standardizing any tool, hook, cron job, or plugin (including skill work tied to those components).
license: Proprietary (internal use)
compatibility: Designed for OpenClaw-style tool-based agents and Agent Skills-compatible skill loaders.
metadata:
  author: your-org
  version: "1.0"
---

# Skill Authoring Factory

## When to use this skill

Use this skill when you need to **reliably create or evolve skills** that:
- are easy for agents to discover and activate (strong metadata + keywords)
- use **progressive disclosure** (short SKILL.md, deep references on demand)
- include robust internal references, templates, scripts, and checklists
- integrate into **OpenClaw agents** via tools policies, workspace conventions, hooks, cron jobs, and plugins
- are versionable, testable, auditable, and reusable across multiple agents/products

## Output expectations

When activated, produce **a complete skill package** (a directory) containing:
- `SKILL.md` (instructions + frontmatter)
- optional `references/` docs (deep detail)
- optional `assets/` (templates, schemas, checklists)
- optional `scripts/` (helper tooling, scaffolding, validators, report generators)

If requested, also produce:
- OpenClaw `openclaw.json` snippets for enabling tools / skills
- optional hook/cron definitions or plugin tool stubs (as separate deliverables)

---

# Phase 0 — Intake (requirements + constraints)

1. **Restate the ask** in one sentence.
2. Gather constraints (ask only if truly necessary; otherwise assume defaults):
   - target agent(s): name(s) / roles
   - environment: sandboxed or host, internet allowed or not, OS
   - tool budget: minimal/coding/full profiles; any forbidden tools
   - output format: skill only, or skill + hook/cron/plugin

3. Define acceptance criteria:
   - “A good output looks like …”
   - include at least: inputs/outputs, examples, edge cases, failure modes

Use `assets/skill_brief_template.md` to capture the brief quickly.

---

# Phase 1 — Conceptual design (skill architecture)

## 1.1 Choose the skill boundary
A good skill is **one capability** or **one workflow**. If it’s too broad:
- split into a “core skill” + “support skills”
- move deep detail to `references/`

## 1.2 Decide what belongs where (progressive disclosure)
- **SKILL.md**: activation rules, step-by-step workflow, guardrails, minimal examples
- **references/**: long explanations, “how it works”, APIs, decision trees, policies
- **assets/**: templates, schemas, checklists, prompts, config snippets, rubrics
- **scripts/**: automation helpers that reduce error and increase consistency

Keep SKILL.md concise and operational.

## 1.3 Define activation signals (metadata keywords)
Design the `description` so the agent matches tasks reliably:
- include keywords users will say
- include “use when …” phrasing
- mention required inputs explicitly

## 1.4 Tool strategy (OpenClaw integration)
Decide which tools the skill may require:
- browsing / fetching
- code execution
- filesystem read/write
- messaging / notifications
- scheduled tasks (cron) or event reactions (hooks)

If tool access is sensitive, design the skill to:
- require confirmation before high-impact actions
- support “dry run” mode
- log actions / produce an audit summary

## 1.5 Automation strategy: hook vs cron vs plugin
Use:
- **Hook** when reacting to events (commands, message receipt, session lifecycle)
- **Cron** for scheduled reminders/reports
- **Plugin** when you need new runtime capabilities (custom tools/channels/RPC)

Use `references/openclaw_integration.md` for decision guidance and templates.

---

# Phase 2 — Implementation (author the skill package)

## 2.1 Create directory + validate naming
- directory name MUST match `name` (lowercase, numbers, hyphens)
- avoid overly generic names

Use `scripts/scaffold.py` to generate a new skill skeleton:
- `python scripts/scaffold.py <skill-name> "<one-line description>"`

## 2.2 Write SKILL.md (recommended structure)
Use `assets/SKILL_TEMPLATE.md`:

1. When to use this skill
2. Inputs you need (files, URLs, creds, constraints)
3. Step-by-step workflow (numbered)
4. Tools to use (by name), when, and safety notes
5. Examples (2–3)
6. Edge cases / failure handling
7. Output format contract (what you will return)

## 2.3 Add references (deep detail)
If SKILL.md exceeds ~500 lines, move deep material to `references/`:
- `references/REFERENCE.md` (technical/operational reference)
- `references/EXAMPLES.md` (expanded examples)
- `references/DECISIONS.md` (decision trees and rubrics)

Use short, focused reference files.

## 2.4 Add assets (templates + rubrics)
Add:
- a checklist for “definition of done”
- prompt snippets for internal sub-tasks
- schemas for structured outputs (JSON/YAML)

## 2.5 Add scripts (optional but recommended)
Scripts should:
- be self-contained
- print clear error messages
- have deterministic outputs
- avoid destructive actions unless explicitly requested

---

# Phase 3 — OpenClaw integration (deploy + enable)

## 3.1 Install location and precedence
For OpenClaw, place skills in:
- agent workspace: `<workspace>/skills/<skill-name>/...` (highest precedence)
- managed/global skills dir: `~/.openclaw/skills/...`
- extra directories: via skills loader config

## 3.2 Enable/disable and env vars
Use OpenClaw skills config patterns:
- enable/disable per skill
- inject env vars safely (don’t bake secrets into prompts)
- ensure sandbox env is set in docker config if using sandbox

Use `assets/openclaw_skills_config_snippets.md`.

## 3.3 Tool policy alignment
If the skill requires tools:
- ensure the agent’s tool profile/allowlist includes them
- deny sensitive tools for less trusted models/providers

Use `assets/openclaw_tools_policy_snippets.md`.

## 3.4 Optional automation deliverables
If the skill recommends automation:
- provide a cron job definition (and “main vs isolated” rationale)
- provide a hook skeleton that triggers the skill’s workflow
- provide a plugin tool stub if new capabilities are needed

Templates are in:
- `assets/cron_job_template.json`
- `assets/hook_template/`
- `assets/plugin_tool_stub.ts`

---

# Phase 4 — Quality gates (make it consistent and repeatable)

## 4.1 Skill QA checklist
Use `assets/qa_checklist.md` and ensure:
- description has strong activation keywords
- workflow is step-by-step and executable
- examples are realistic
- edge cases included
- outputs are structured and predictable
- references and assets are not overly deep/nested

## 4.2 Validation
Validate the skill structure and frontmatter with a validator in your environment
(e.g., skills-ref validate) if available.

## 4.3 Regression testing
Create 5 “activation prompts” and 5 “non-activation prompts”:
- confirm correct triggering
- confirm no accidental triggering
- confirm outputs match contract

Use `assets/test_cases_template.md`.

---

# Deliverable format (what to return)

When producing a new skill, return:
1. Directory tree
2. `SKILL.md`
3. Any reference files
4. Any scripts/assets
5. Integration notes for OpenClaw (where to place it, what to enable, tool policy)

If asked, also return:
- a zip bundle of the skill directory
- OpenClaw config snippets
- hook/cron/plugin artifacts
