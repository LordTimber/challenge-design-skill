# Installation

The skill follows the [Agent Skills standard](https://agentskills.io/specification). It needs no
API key, no MCP server and no other skill.

## Claude Code plugin

Inside a Claude Code session:

```
/plugin marketplace add LordTimber/challenge-design-skill
/plugin install challenge-design@challenge-design
```

Installed this way, the skill is listed as `challenge-design:challenge-design`.

## Plain skill

Clone the repository and copy the skill folder.

```bash
git clone https://github.com/LordTimber/challenge-design-skill
cd challenge-design-skill
```

Claude Code, for all projects (PowerShell):

```powershell
New-Item -ItemType Directory -Force "$HOME/.claude/skills" | Out-Null
Copy-Item -Recurse -Force skills/challenge-design "$HOME/.claude/skills/"
```

Claude Code, for all projects (macOS/Linux):

```bash
mkdir -p ~/.claude/skills
cp -r skills/challenge-design ~/.claude/skills/
```

Running the commands again overwrites an existing copy.

For a single project: copy the folder to `<project>/.claude/skills/challenge-design` and check it
in.

Copy only `skills/challenge-design/`. The `SKILL.md` files under `evals/skill-versions/` are
frozen snapshots for the evaluation, not skills to install.

## Other agents (untested)

Other agents that read Agent Skills use their own skill directory (often `~/.agents/skills/`).
The effect there is **untested**.

**OpenAI Codex:** Codex reads the same skill format. According to its documentation
([skills](https://learn.chatgpt.com/docs/build-skills),
[subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents); checked 2026-12-01)
it scans `~/.agents/skills` for all projects and `.agents/skills` inside a repository, and it
starts a subagent when a skill asks for one. The documentation does not say whether that
subagent starts without the conversation. Check this before you rely on the review being
independent: a reviewer that inherits the conversation also inherits the opinions the brief
keeps out. The subagent uses the parent's model and reasoning effort unless you set them. The
effect with non-Claude models has not been measured.

## Model

No specific model is required. A strong model is recommended for the reviewer: in the
evaluation, a small model followed the report format but missed more problems with the skill
than without it (see [limitations.md](limitations.md)).
