# Other agents and tools

*Checked on 2026-12-20 against the documentation linked below.*

The skill follows the open [Agent Skills](https://agentskills.io/specification)
format, so any tool that reads `SKILL.md` folders can use it. Copy (or link)
`skill/research-paper-writing/` into the folder the tool reads.

## GitHub Copilot

Copilot reads skills in the Copilot cloud agent, Copilot code review, Copilot
CLI, the GitHub Copilot app, and agent mode in VS Code (and, depending on
version, Visual Studio and JetBrains IDEs).

| Scope | Folder |
|---|---|
| One repository | `.github/skills/`, `.claude/skills/`, or `.agents/skills/` |
| Personal | `~/.copilot/skills/` or `~/.agents/skills/` |

```bash
mkdir -p .github/skills
cp -r /path/to/research-paper-writing-skill/skill/research-paper-writing .github/skills/
```

For cloud sessions, GitHub notes that personal skills must be in your dotfiles
repository under `.copilot/skills`.

## OpenAI Codex, Antigravity, Gemini CLI

See [`chatgpt.md`](chatgpt.md#codex-cli-and-ide-extension) (Codex:
`~/.agents/skills/`) and [`gemini.md`](gemini.md#antigravity-ide-and-cli)
(Antigravity and Gemini CLI). `~/.agents/skills/` is read by Codex,
Antigravity, Gemini CLI, and Copilot, so one copy there serves all four.

## Tools that read AGENTS.md but not skills

Many coding agents read an `AGENTS.md` file in the project (agents.md lists,
among others, Codex, Jules, Aider, goose, opencode, Zed, Warp, VS Code, Devin,
Junie, Amp, Cursor, RooCode, Kilo Code, Windsurf, and Augment Code). For
these, add to your paper project's `AGENTS.md`:

```markdown
## Paper writing
When reviewing, editing, or drafting the paper, follow
`tools/research-paper-writing/SKILL.md` and the files it points to in
`tools/research-paper-writing/references/`. Run
`python3 tools/research-paper-writing/scripts/lint_paper.py main.tex`
before reporting.
```

and copy the skill folder to `tools/research-paper-writing/` in that project
(any path works if `AGENTS.md` names it).

**Cursor.** Cursor's skills documentation could not be checked on
2026-12-20 (its links redirected to another domain). Use the `AGENTS.md`
route above, which agents.md lists Cursor as supporting.

## Chat assistants without skills or files

Paste [`prompts/system-prompt-compact.md`](../prompts/system-prompt-compact.md)
as the first message, or into the tool's custom-instructions field if it has
one, and send the paper section by section. See [`manual.md`](manual.md) for
working without any AI tool.

## Documentation

- Agent Skills specification: https://agentskills.io/specification
- GitHub Copilot agent skills: https://docs.github.com/en/copilot/concepts/agents/about-agent-skills
- Adding skills to Copilot: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills
- AGENTS.md: https://agents.md/
