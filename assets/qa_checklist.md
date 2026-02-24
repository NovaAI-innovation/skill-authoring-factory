# Skill QA Checklist (Definition of Done)

## Metadata
- [ ] Directory name matches frontmatter `name`
- [ ] name is lowercase/hyphen only, <=64 chars
- [ ] description is specific, includes activation keywords, <=1024 chars

## Instruction quality
- [ ] “When to use” is explicit
- [ ] Inputs required are listed
- [ ] Steps are numbered and executable
- [ ] Tool usage is precise (what tool, params, when)
- [ ] Safety/confirmation rules included for risky actions
- [ ] 2+ realistic examples included
- [ ] Edge cases included
- [ ] Output contract is explicit and consistent

## Progressive disclosure
- [ ] SKILL.md is not bloated; deep detail moved to references/
- [ ] references files are focused and not deeply chained

## Integration readiness
- [ ] OpenClaw placement guidance included (workspace vs managed)
- [ ] Tool allow/deny guidance included if needed
- [ ] Env/secrets guidance included if needed

## Testing
- [ ] 5 activation prompts + expected behavior
- [ ] 5 non-activation prompts + expected behavior
