# OpenClaw Tools Policy Snippets (examples)

## Start from a profile and refine allow/deny
{
  "tools": {
    "profile": "coding",
    "allow": ["group:fs", "group:web"],
    "deny": ["exec"]
  }
}

## Allow plugin tools (if optional tools are used)
{
  "tools": {
    "allow": ["group:plugins"]
  }
}
