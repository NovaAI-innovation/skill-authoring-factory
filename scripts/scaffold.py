#!/usr/bin/env python3
"""Scaffold a new Agent Skill directory (Agent Skills format).

Usage:
  python scaffold.py <skill-name> "<description>" [--out <dir>]

Creates:
  <out>/<skill-name>/SKILL.md
  <out>/<skill-name>/references/REFERENCE.md
  <out>/<skill-name>/assets/
  <out>/<skill-name>/scripts/

Notes:
- The directory name must match the `name` in frontmatter.
- Keeps SKILL.md short and moves deep detail into references.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import textwrap
import re

NAME_RE = re.compile(r"^(?!-)(?!.*--)[a-z0-9-]{1,64}(?<!-)$")

SKILL_TEMPLATE = """---
name: {name}
description: {description}
license: Proprietary (internal use)
compatibility: Designed for OpenClaw-style tool-based agents.
metadata:
  author: your-org
  version: "0.1"
---

# {title}

## When to use this skill
Use this skill when...

## Inputs you need
- Required:
- Optional:

## Step-by-step workflow
1.
2.
3.

## Tools and safety
- Tool:
  - When to use:
  - Safety notes:
  - Confirmation rules:

## Examples
### Example
Input:
Output:

## Edge cases / failure handling
- If X happens, do Y.

## Output contract
Return:
- ...
"""

REF_TEMPLATE = """# Reference

Add deep technical detail here:
- decision trees
- API notes
- long examples
- policies / standards
"""

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("name")
    p.add_argument("description")
    p.add_argument("--out", default=".")
    args = p.parse_args()

    name = args.name.strip()
    desc = args.description.strip()
    if not NAME_RE.match(name):
        raise SystemExit(f"Invalid skill name: {name}. Use lowercase letters/numbers/hyphens, 1-64 chars, no leading/trailing hyphen, no --.")

    out = Path(args.out).expanduser().resolve()
    root = out / name
    (root / "references").mkdir(parents=True, exist_ok=True)
    (root / "assets").mkdir(parents=True, exist_ok=True)
    (root / "scripts").mkdir(parents=True, exist_ok=True)

    title = name.replace('-', ' ').title()
    (root / "SKILL.md").write_text(SKILL_TEMPLATE.format(name=name, description=desc, title=title), encoding="utf-8")
    (root / "references" / "REFERENCE.md").write_text(REF_TEMPLATE, encoding="utf-8")

    print(f"Created skill skeleton at: {root}")

if __name__ == "__main__":
    main()
