# ChatGPT (and Codex)

*Checked on 2026-12-20 against the documentation linked below. Menus change;
if a step does not match, follow the linked page.*

**Note on custom GPTs.** OpenAI is retiring custom GPTs on all ChatGPT plans
(standard retirement date: December 11, 2026), and new GPT creation is not
available on personal plans. Use a Project or a skill instead, as described
here.

## Option A: a ChatGPT Project (all plans with Projects)

1. Create a Project in the sidebar.
2. Open the project, select **•••**, then **Project settings**, and paste the
   text inside the block in
   [`prompts/system-prompt-full.md`](../prompts/system-prompt-full.md) into
   **Instructions**. Project instructions apply only inside that project.
3. Add the files in `skill/research-paper-writing/references/` as project
   files. File limits per project: Free 5; Go and Plus 25; Pro, Business,
   Enterprise, and Edu 40; at most 10 files per upload. On Free, upload
   `writing-rules.md`, `figures-tables.md`, `paper-structures.md`,
   `venue-notes.md`, and `audit-checklist.md`.
4. Start a chat in the project, attach your paper, and ask for a review, or
   use the prompts in [`prompts/drafting-prompts.md`](../prompts/drafting-prompts.md).

## Option B: upload the skill (Business, Enterprise, Healthcare, Edu)

Skills are available to eligible ChatGPT Business, Enterprise, Healthcare, and
Edu users, depending on workspace settings.

1. Download `research-paper-writing.zip` from the
   [latest release](https://github.com/UW-CPAMI/research-paper-writing-skill/releases/latest).
2. In the sidebar, open **Plugins > Plugin Directory**, select the **Skills**
   tab, then **Add > Upload from your computer**.
3. Uploaded skills are scanned and may show "Needs Review" or "Blocked" until
   checked. Workspace admins control whether uploads are allowed.

The help page does not state which upload formats are accepted. If the ZIP is
refused, try uploading the folder or `SKILL.md`, or use Option A.

## Codex (CLI and IDE extension)

Codex reads skills from folders:

```bash
git clone https://github.com/UW-CPAMI/research-paper-writing-skill.git
mkdir -p ~/.agents/skills
cp -r research-paper-writing-skill/skill/research-paper-writing ~/.agents/skills/
# or, for one repository: .agents/skills/research-paper-writing
```

Codex also reads `/etc/codex/skills` (admin). Select a skill with `/skills` or
`$research-paper-writing`, or let Codex pick it when the task matches. If an
update does not appear, restart Codex.

## Documentation

- Skills in ChatGPT: https://help.openai.com/en/articles/20001066
- Plugins in ChatGPT (replacing custom GPTs): https://help.openai.com/en/articles/20001256
- Projects in ChatGPT: https://help.openai.com/en/articles/10169521-projects-in-chatgpt
- Build skills (ChatGPT and Codex): https://learn.chatgpt.com/docs/build-skills
