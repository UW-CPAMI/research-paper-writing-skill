# Claude (claude.ai, desktop and mobile apps, Claude Code)

*Checked on 2026-12-20 against the documentation linked below. Menus change;
if a step does not match, follow the linked page.*

The skill is in the Agent Skills format (`SKILL.md` plus reference files), so
Claude loads it directly.

## claude.ai and the Claude apps

**Requirements.** Skills are available on the Free, Pro, Max, Ultra, Team, and
Enterprise plans, and need code execution to be turned on.

1. **Turn on code execution.** Individual plans: **Settings > Capabilities**,
   turn on **Code execution and file creation**. Team and Enterprise: an owner
   turns on **Cloud code execution and file creation** and **Skills** under
   **Organization settings > Plugins & skills**.
2. **Get the ZIP.** Download `research-paper-writing.zip` from the
   [latest release](https://github.com/UW-CPAMI/research-paper-writing-skill/releases/latest),
   or build it with `python3 tools/build.py`. Its root is the
   `research-paper-writing/` folder, as Claude requires.
3. **Upload.** Go to **Customize > Skills**, click **+**, then
   **Upload a skill**, and select the ZIP. (The help page also describes
   **Plugins** in the sidebar, or claude.ai/plugins, then **Add > Upload
   plugin**.)
4. **Use it.** Start a chat and attach your paper (`.tex`, `.bib`, or PDF), or
   paste a section. Ask, for example: "Review this conference paper for
   NeurIPS, double-blind." Claude loads the skill when the request matches its
   description; it can also run the linter in its code environment.

**Without skills** (or to share setup with a team in a Project): create a
Project, paste [`prompts/system-prompt-full.md`](../prompts/system-prompt-full.md)
(the text inside the block) into the project instructions, and add the files
in `skill/research-paper-writing/references/` as project knowledge.

## Claude Code

Claude Code reads skills from folders; no ZIP is needed.

The quickest way is the plugin, installed with two commands in Claude Code:

```text
/plugin marketplace add UW-CPAMI/research-paper-writing-skill
/plugin install research-paper-writing@uw-cpami
```

It appears in `/skills` as `research-paper-writing:research-paper-writing`.
To install the folder yourself instead (use one way, not both):

```bash
git clone https://github.com/UW-CPAMI/research-paper-writing-skill.git

# For all your projects:
mkdir -p ~/.claude/skills
cp -r research-paper-writing-skill/skill/research-paper-writing ~/.claude/skills/

# Or for one paper project (commit it so co-authors get it too):
mkdir -p .claude/skills
cp -r research-paper-writing-skill/skill/research-paper-writing .claude/skills/
```

A symbolic link instead of `cp -r` keeps the skill updated with `git pull`.

- Run `/skills` to confirm that `research-paper-writing` is listed.
- Invoke it with `/research-paper-writing`, or ask in plain words ("audit
  main.tex for a journal submission"); Claude Code loads it when the request
  matches.
- If a newly added skill does not appear, run `/reload-skills`.
- Skills turned on in claude.ai sync to Claude Code version 2.1.273 or later
  and appear under "claude.ai sync" in `/skills`.

Claude Code can read your whole LaTeX project, run
`scripts/lint_paper.py`, and compile the PDF, which makes it the most complete
way to use the skill (rule AI.5).

## Documentation

- Using skills in Claude: https://support.claude.com/en/articles/12512180-using-skills-in-claude
- Creating custom skills (ZIP structure): https://support.claude.com/en/articles/12512198-how-to-create-custom-skills
- Claude Code skills: https://code.claude.com/docs/en/skills
- Agent Skills overview (API): https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Agent Skills specification: https://agentskills.io/specification
