# Agent Skills Spec Reminders

A skill is a directory containing at minimum a SKILL.md file.
Optional directories include scripts/, references/, and assets/.

## Frontmatter fields
Required:
- name
- description

Optional:
- license
- compatibility
- metadata
- allowed-tools (experimental)

## Progressive disclosure
- Keep SKILL.md concise and operational.
- Move deep detail into references/ and load on demand.

## File references
Use relative links from the skill root:
- references/REFERENCE.md
- scripts/tool.py
