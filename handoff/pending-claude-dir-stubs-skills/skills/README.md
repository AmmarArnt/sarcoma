# Project-Scoped Skills — moved

**This file is a pointer. The skills documentation now lives in `skill-mandates/README.md`.**

Every skill in this directory is a **loader stub**: `.claude/skills/<name>/SKILL.md` carries only the
frontmatter Claude Code needs to register the skill, plus an instruction to read
**`skill-mandates/<name>.md`**, which holds the skill's actual content.

- **Editing a skill?** Edit `skill-mandates/<name>.md`. It is a normal tracked repo file and an
  unattended run can rewrite it with no permission prompt.
- **The catalog, the token math, the chaining order and the maintenance rules** → `skill-mandates/README.md`.
- **Why the split exists** → **ADR-0036** (the agent version) and **ADR-0041** (this one). No settings
  grant and no permission mode lets an agent write inside `.claude/`, so nothing that changes may live here.

Do not add skill content to this directory. Anything written here cannot be corrected by a night.
